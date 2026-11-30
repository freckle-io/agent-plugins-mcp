"""Check the Cursor and Grok Build manifests in freckle-mcp/ against the
submission checklists in https://cursor.com/docs/reference/plugins and
https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md.

Neither marketplace publishes a validator, so this covers the checklist
items that can be checked from the files: names, relative paths that exist,
MCP config shape, skill frontmatter, and the marketplace entry.
"""

import json
from pathlib import Path, PurePosixPath
import re


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "freckle-mcp"
NAME = re.compile(r"[a-z0-9]([a-z0-9.-]*[a-z0-9])?")
SERVER_URL = "https://next-api.freckle.io/mcp/full"


def load(path, errors):
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        errors.append(f"{path.relative_to(ROOT)}: {error}")
        return {}
    if not isinstance(obj, dict):
        errors.append(f"{path.relative_to(ROOT)}: must be a JSON object")
        return {}
    return obj


def relative(base, value, label, errors):
    """Resolve a manifest path; it must be relative, without `..`, and exist."""
    if not isinstance(value, str) or not value:
        errors.append(f"{label}: expected a path string")
        return None
    pure = PurePosixPath(value)
    if pure.is_absolute() or ".." in pure.parts:
        errors.append(f"{label}: {value!r} must be relative without '..'")
        return None
    target = base / pure
    if not target.exists():
        errors.append(f"{label}: {value!r} does not exist")
        return None
    return target


def check_mcp(path, label, errors):
    servers = load(path, errors).get("mcpServers")
    if not isinstance(servers, dict) or list(servers) != ["freckle"]:
        errors.append(f"{label}: expected exactly one server named 'freckle'")
        return
    server = servers["freckle"]
    if server.get("url") != SERVER_URL:
        errors.append(f"{label}: server url must be {SERVER_URL}")
    if "command" in server or "headers" in server or "env" in server:
        errors.append(f"{label}: remote server must not ship a command, headers or env")
    if re.search(r"\$\{", json.dumps(server)):
        errors.append(f"{label}: ${{VAR}} placeholders need a declared variables schema")


def check_skills(path, label, errors):
    skills = sorted(p for p in path.iterdir() if p.is_dir())
    if not skills:
        errors.append(f"{label}: no skills found")
    for skill in skills:
        file = skill / "SKILL.md"
        text = file.read_text(encoding="utf-8") if file.is_file() else ""
        match = re.match(r"---\n(.*?)\n---\n", text, re.S)
        fields = dict(re.findall(r"^(name|description):\s*(.+)$", match.group(1), re.M)) if match else {}
        if fields.get("name") != skill.name or not fields.get("description"):
            errors.append(f"{label}: {skill.name}/SKILL.md needs frontmatter name '{skill.name}' and a description")


def check_manifest(folder, errors):
    label = f"freckle-mcp/{folder}/plugin.json"
    manifest = load(PLUGIN / folder / "plugin.json", errors)
    if not NAME.fullmatch(str(manifest.get("name", ""))):
        errors.append(f"{label}: name must be lowercase kebab-case")
    for field in ["description", "version", "homepage", "repository", "license"]:
        if not manifest.get(field):
            errors.append(f"{label}: missing {field}")
    if not isinstance(manifest.get("author"), dict) or not manifest["author"].get("name"):
        errors.append(f"{label}: author.name is required")
    logo = relative(PLUGIN, manifest.get("logo"), f"{label} logo", errors)
    if logo is not None and logo.suffix.lower() not in {".png", ".svg"}:
        errors.append(f"{label}: logo must be PNG or SVG")
    skills = relative(PLUGIN, manifest.get("skills"), f"{label} skills", errors)
    if skills is not None:
        check_skills(skills, label, errors)
    mcp = relative(PLUGIN, manifest.get("mcpServers"), f"{label} mcpServers", errors)
    if mcp is not None:
        check_mcp(mcp, label, errors)
    return manifest


def main():
    errors = []
    cursor = check_manifest(".cursor-plugin", errors)
    grok = check_manifest(".grok-plugin", errors)
    if cursor.get("name") != grok.get("name"):
        errors.append("Cursor and Grok manifests should use the same plugin name")

    market = load(ROOT / ".cursor-plugin" / "marketplace.json", errors)
    if not NAME.fullmatch(str(market.get("name", ""))) or not market.get("owner", {}).get("name"):
        errors.append(".cursor-plugin/marketplace.json: needs a kebab-case name and owner.name")
    entries = market.get("plugins", [])
    names = [entry.get("name") for entry in entries]
    if len(names) != len(set(names)):
        errors.append(".cursor-plugin/marketplace.json: plugin names must be unique")
    for entry in entries:
        source = relative(ROOT, entry.get("source"), f"marketplace entry {entry.get('name')}", errors)
        if source is not None:
            manifest = load(source / ".cursor-plugin" / "plugin.json", errors)
            if manifest.get("name") != entry.get("name"):
                errors.append(f"marketplace entry {entry.get('name')}: name differs from its plugin.json")

    if not (PLUGIN / "README.md").is_file():
        errors.append("freckle-mcp/README.md is required by both checklists")

    for error in errors:
        print("FAIL: " + error)
    print(f"Cursor and Grok manifests: {len(errors)} problems.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
