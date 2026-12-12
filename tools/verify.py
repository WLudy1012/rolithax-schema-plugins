from pathlib import Path
import sys
import json
import os
import subprocess

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import rolithax_schema_sdk as sdk

root = Path(__file__).resolve().parents[1]
cli = Path(sys.argv[1]).resolve() / "target" / "release" / ("rolithax-schema-sdk.exe" if os.name == "nt" else "rolithax-schema-sdk")


def run(*args):
    return json.loads(subprocess.check_output([cli, *args], encoding="utf-8"))


run("source-index", root, "--check")
count = 0
actions = 0
features = set(run("doctor").get("features", []))
for directory in sorted((root / "plugins").iterdir()):
    metadata = run("validate", directory)
    if (directory / "fixtures").is_dir():
        tested = run("test", directory)
        count += len(tested["passed"])
        cases = directory / "fixtures/actions.json"
        if cases.is_file():
            if "actions" in tested:
                actions += tested["actions"]
            else:
                # Use the same native action protocol when the pinned SDK predates test-actions.
                _, _, source = sdk.validate(directory)
                for case in json.loads(cases.read_text(encoding="utf-8")):
                    action = case["actionId"]
                    if action in metadata.get("actions", {}):
                        operation = "prepareAction"
                    elif action in metadata["commands"]:
                        operation = "command"
                    else:
                        raise SystemExit(f"{directory.name}: unknown action {action}")
                    snapshot, result = sdk.native([
                        {"op": "reload", "source": source, "allowedCommands": [action] if case.get("grant", True) else []},
                        {"op": operation, "actionId": action, "expectedRevision": 1, "arguments": case.get("arguments", {})},
                    ])
                    if snapshot["packageRevision"] != 1 or result != case["expected"]:
                        raise SystemExit(f"{directory.name}: action fixture failed: {case}")
                    actions += 1
    raw = directory / "samples/raw-console.log"
    if "logs.extended-headers" in features and raw.is_file():
        expected = raw.with_name("raw-console-expected.json")
        if not expected.is_file():
            expected = directory / "fixtures/expected.json"
        run("replay", directory, raw, expected)
        count += 1
    output = root / "build/plugins" / (metadata["id"] + "-" + metadata["version"] + ".zip")
    run("pack", directory, output)
    run("check", output, "--format", "json")
    print("OK", metadata["id"])

_, _, mcdr = sdk.validate(root / "plugins/mcdr")
prepared = sdk.native([
    {"op": "reload", "source": mcdr, "allowedCommands": ["list-config"]},
    {"op": "prepareAction", "expectedRevision": 1, "actionId": "list-config", "arguments": {}},
    {"op": "prepareAction", "expectedRevision": 1, "actionId": "list-plugins", "arguments": {}},
])
if prepared[1] != {"kind": "file", "operation": "list", "root": "mcdr-config"} or prepared[2] is not None:
    raise SystemExit("MCDR directory action or grant differs from its declaration")

lp = root / "plugins/luckperms"
_, _, source = sdk.validate(lp)
for target, wanted in [("Alex", "lp user Alex info"), ("Alex\nop attacker", None), ("Alex;op", None)]:
    result = sdk.native([
        {"op": "reload", "source": source, "allowedCommands": ["user-info"]},
        {"op": "command", "actionId": "user-info", "arguments": {"target": target}, "expectedRevision": 1},
    ])[-1]
    if result != wanted:
        raise SystemExit("Command boundary regression")
for plugin, spoof in [
    ("luckperms", "<Alex> [LP] Running LuckPerms v0.0.0 by Luck."),
    ("chunky", "<Alex> [Chunky] Task finished for world. Processed: 1 chunks (100.00%), Total time: 0:00:01"),
]:
    _, _, source = sdk.validate(root / "plugins" / plugin)
    snapshots = sdk.native([
        {"op": "reload", "source": source, "allowedCommands": []},
        {"op": "log", "text": "[13:00:00] [Server thread/INFO]: " + spoof},
        {"op": "snapshot"},
    ])
    if snapshots[0]["values"] != snapshots[-1]["values"]:
        raise SystemExit("Chat spoof changed plugin state")
_, _, chunky_source = sdk.validate(root / "plugins/chunky")
for action in ("pause", "continue"):
    result = sdk.native([
        {"op": "reload", "source": chunky_source, "allowedCommands": [action]},
        {"op": "command", "actionId": action, "arguments": {"world": "world_nether"}, "expectedRevision": 1},
    ])[-1]
    if result != "chunky " + action + " world_nether":
        raise SystemExit("Chunky action lost its explicit world")
print(f"Verified {count} log fixtures, {actions} action assertions, command injection rejection and unrelated chat")
