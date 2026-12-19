import argparse
import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"(^```rolithax-schema-repository-v2\n)(.*?)(^```$)", re.M | re.S)
TABLE = re.compile(r"(<!-- schema-panels:start -->\n)(.*?)(<!-- schema-panels:end -->)", re.S)


def metadata(path, relative):
    content = path.read_bytes()
    return {"path": relative, "sha256": hashlib.sha256(content).hexdigest(), "size": len(content)}


def plugin_entry(directory, manifest):
    prefix = directory.relative_to(ROOT).as_posix()
    files = ["plugin.json", "rules.yaml", "ui.xml"]
    assets = {asset["id"]: asset for asset in manifest["assets"]}
    files.extend(asset["path"] for asset in assets.values() if "path" in asset)
    for rel in files:
        if not (directory / rel).resolve().is_relative_to(directory.resolve()):
            raise ValueError(f"File outside plugin directory: {rel}")
    icon = assets[manifest["icon"]]
    entry = {key: manifest[key] for key in (
        "id", "version", "sdkVersion", "engine", "name", "description", "authors", "license", "homepage",
    )}
    entry["readme"] = prefix + "/README.md"
    if "compatibility" in manifest:
        entry["compatibility"] = manifest["compatibility"]
    entry["icon"] = {
        "path": prefix + "/" + icon["path"],
        **{key: icon[key] for key in ("mediaType", "sha256", "size")},
    }
    entry["source"] = {"type": "files", "path": prefix,
                       "files": [metadata(directory / rel, rel) for rel in sorted(files)]}
    return entry


def catalog(readme):
    match, = FENCE.finditer(readme)
    value = json.loads(match[2])
    old = {item["id"]: item for item in value["plugins"]}
    seen = set()
    added = []
    for directory in sorted((ROOT / "plugins").iterdir()):
        path = directory / "plugin.json"
        if not path.is_file():
            continue
        manifest = json.loads(path.read_text(encoding="utf-8"))
        identifier = manifest["id"]
        if identifier in seen:
            raise ValueError(f"Duplicate plugin ID: {identifier}")
        seen.add(identifier)
        if manifest["sdkVersion"] != 3 or manifest["engine"] != "yaml":
            continue
        entry = plugin_entry(directory, manifest)
        old[identifier] = entry
        if directory.name not in ("mcdr", "server-pulse"):
            added.append(entry)
    value["plugins"] = list(old.values())
    table = ["| 面板 | 功能 | 格式样本 |", "| --- | --- | --- |"]
    for entry in added:
        values = entry.get("compatibility", {}).get("versions", [])
        columns = [f"[{entry['name']}]({entry['readme']})", entry["description"], "、".join(values) or "见面板说明"]
        table.append("| " + " | ".join(column.replace("|", "\\|") for column in columns) + " |")
    result, count = TABLE.subn(lambda m: m[1] + "\n".join(table) + "\n" + m[3], readme)
    if count != 1:
        raise ValueError("Expected one generated panel table")
    return FENCE.sub(lambda m: m[1] + json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n" + m[3], result)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    path = ROOT / "README.md"
    readme = path.read_text(encoding="utf-8")
    updated = catalog(readme)
    if options.check:
        if readme != updated:
            raise SystemExit("README is stale. Run python tools/update_catalog.py")
    elif readme != updated:
        stage = path.with_suffix(".md.tmp")
        stage.write_text(updated, encoding="utf-8", newline="\n")
        stage.replace(path)


if __name__ == "__main__":
    main()
