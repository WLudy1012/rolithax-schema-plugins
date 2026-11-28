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
for directory in sorted((root / "plugins").iterdir()):
    metadata = run("validate", directory)
    if (directory / "fixtures").is_dir():
        count += len(run("test", directory)["passed"])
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
print(f"Verified {count} fixtures, command injection rejection and unrelated chat")
