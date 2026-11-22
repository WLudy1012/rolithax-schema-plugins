import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import urllib.parse

root = Path(__file__).resolve().parents[1]
limits = {"plugin.json": 16384, "ui.xml": 65536, "rules.yaml": 65536}
readme = (root / "README.md").read_bytes()
assert len(readme) <= 262144, "README exceeds 256 KiB"
readme = readme.decode("utf-8")


def unique(pairs):
    result = {}
    for key, value in pairs:
        assert key not in result, "Duplicate JSON key"
        result[key] = value
    return result


def relative(value):
    assert isinstance(value, str) and value, "Missing source path"
    assert not any(c in value for c in '\\:%?#<>|*"'), "Unsafe source path"
    assert not any(ord(c) < 32 for c in value), "Control character in path"
    path = PurePosixPath(value)
    assert not path.is_absolute() and all(part and not part.endswith((".", " ")) for part in value.split("/")), "Path traversal"
    target = root.joinpath(*path.parts)
    assert target.resolve().is_relative_to(root), "Path escapes repository"
    assert not target.is_symlink(), "Symbolic link in source"
    return target


def verify_file(path, entry, limit):
    data = path.read_bytes()
    assert len(data) <= limit, f"File exceeds limit: {path}"
    assert type(entry["size"]) is int and entry["size"] == len(data), f"Incorrect size: {path}"
    assert entry["sha256"] == hashlib.sha256(data).hexdigest(), f"Incorrect SHA-256: {path}"
    return data


def verify_https(value):
    url = urllib.parse.urlsplit(value)
    assert url.scheme == "https" and url.hostname and not url.username and not url.password and not url.fragment, "Invalid HTTPS URL"


def verify_metadata(entry):
    assert entry["name"] and entry["description"] and entry["authors"] and all(entry["authors"]), "Incomplete V2 metadata"
    verify_https(entry["homepage"])
    icon = entry["icon"]
    signatures = {"image/png": b"\x89PNG\r\n\x1a\n", "image/jpeg": b"\xff\xd8\xff", "image/webp": b"RIFF"}
    assert icon["mediaType"] in signatures, "Icon is not a supported image"
    assert verify_file(relative(icon["path"]), icon, 8 * 1024 * 1024).startswith(signatures[icon["mediaType"]]), "Icon media type differs from catalogue"


def verify_catalog(fence, version):
    blocks = re.findall(rf"(?ms)^```{fence}[ \t]*\n(.*?)^```[ \t]*$", readme)
    assert len(blocks) == 1, f"Expected one {fence} fence"
    document = json.loads(blocks[0], object_pairs_hook=unique)
    assert document["schemaVersion"] == version and document["id"] and document["name"], "Invalid repository metadata"
    assert isinstance(document["plugins"], list) and len(document["plugins"]) <= 256, "Invalid plugin list"
    if version == 2:
        verify_metadata(document)
    seen = set()
    for plugin in document["plugins"]:
        assert re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)+", plugin["id"]), "Invalid plugin id"
        assert re.fullmatch(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)", plugin["version"]), "Invalid version"
        assert plugin["id"] not in seen and plugin["name"] and plugin["description"], "Duplicate or incomplete plugin"
        seen.add(plugin["id"])
        sdk_version = 2
        if version == 2:
            verify_metadata(plugin)
            sdk_version = plugin["sdkVersion"]
            assert sdk_version in (1, 2, 3) and plugin["license"], "Missing plugin SDK or license"
        source = plugin["source"]
        if source["type"] != "files":
            assert source["type"] == "package" and plugin["engine"] in ("lua", "yaml"), "Invalid source type"
            verify_https(source["url"])
            assert re.fullmatch(r"[0-9a-f]{64}", source["sha256"]), "Invalid package digest"
            assert type(source["size"]) is int and 0 < source["size"] <= (134217728 if sdk_version == 3 else 524288), "Invalid ZIP size"
            continue
        assert plugin["engine"] == "yaml", "Lua requires prebuilt ZIP"
        manifest_path = relative(source["path"] + "/plugin.json")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"), object_pairs_hook=unique)
        assert all(manifest[key] == plugin[key] for key in ("id", "version", "engine")), "Manifest differs from catalogue"
        assert manifest["sdkVersion"] == sdk_version, "SDK version differs from catalogue"
        expected_files = dict(limits)
        if sdk_version == 3:
            assert all(manifest[key] == plugin[key] for key in ("name", "description", "authors", "license", "homepage")), "Plugin metadata differs from catalogue"
            for asset in manifest["assets"]:
                if "path" in asset:
                    expected_files[asset["path"]] = (64 if asset["mediaType"] == "video/mp4" else 8) * 1024 * 1024
                    entry = next((item for item in source["files"] if item["path"] == asset["path"]), None)
                    assert entry and all(asset[key] == entry[key] for key in ("size", "sha256")), "Asset differs from catalogue"
            icon = next(asset for asset in manifest["assets"] if asset["id"] == manifest["icon"])
            assert all(icon[key] == plugin["icon"][key] for key in ("size", "sha256", "mediaType")), "Plugin icon differs from catalogue"
        assert len(source["files"]) == len(expected_files) and {entry["path"] for entry in source["files"]} == set(expected_files), "Invalid file set"
        for entry in source["files"]:
            path = relative(source["path"] + "/" + entry["path"])
            verify_file(path, entry, expected_files[entry["path"]])
        print(f"OK v{version} {plugin['id']}")
    return seen


legacy = verify_catalog("rolithax-schema-repository", 1)
modern = verify_catalog("rolithax-schema-repository-v2", 2)
assert legacy.issubset(modern), "V2 catalogue must retain legacy official plugins"
print(f"Verified metadata and local SHA-256 for {len(modern)} plugins")
