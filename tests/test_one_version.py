"""The version is written in several files. The plugin once started 0.1.1 while 0.1.5 was out."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "lakelogic-mcp"


def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_every_file_names_the_same_version():
    version = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)[1]
    server = _json(ROOT / "server.json")
    found = {
        "__init__.py": re.search(
            r'__version__ = "([^"]+)"', (ROOT / "src/lakelogic_mcp/__init__.py").read_text(encoding="utf-8")
        )[1],
        "server.json": server["version"],
        "server.json package": server["packages"][0]["version"],
        "plugin.json": _json(PLUGIN / ".claude-plugin" / "plugin.json")["version"],
        "the plugin's command": _json(PLUGIN / ".mcp.json")["mcpServers"]["lakelogic"]["args"][0].split("==")[1],
    }
    assert found == {name: version for name in found}
