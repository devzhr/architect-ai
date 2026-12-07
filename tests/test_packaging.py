"""Packaging checks: manifests parse, versions agree, SKILL.md frontmatter stays Agent-Skills-clean."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/architect-ai/SKILL.md"


def frontmatter():
    m = re.match(r"^---\n(.*?)\n---\n", SKILL.read_text(encoding="utf-8"), re.S)
    assert m, "SKILL.md needs YAML frontmatter"
    return m.group(1)


def test_manifests_parse_and_versions_match():
    claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    codex = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
    json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
    skill_version = re.search(r"^\s+version:\s*(\S+)", frontmatter(), re.M).group(1)
    assert claude["version"] == codex["version"] == skill_version


def test_frontmatter_uses_only_agent_skills_keys():
    allowed = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
    keys = set(re.findall(r"^([a-z-]+):", frontmatter(), re.M))
    assert keys <= allowed, keys - allowed
    name = re.search(r"^name:\s*(\S+)", frontmatter(), re.M).group(1)
    assert name == "architect-ai" == SKILL.parent.name
    desc = re.search(r"^description:\s*(.+)$", frontmatter(), re.M).group(1)
    assert len(desc) <= 1024


def test_no_employer_branding_leaks():
    # public repo: keep it vendor/employer neutral
    for f in ROOT.rglob("*"):
        if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".json", ".sh", ".yml", ".py"} and f.name != "test_packaging.py":
            assert "capgemini" not in f.read_text(encoding="utf-8").lower(), f
