#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

python3 - <<'PY'
from pathlib import Path
import re
import sys

root = Path.cwd()
skill = root / "SKILL.md"
text = skill.read_text(encoding="utf-8")
match = re.match(r"^---\n(.*?)\n---", text, re.S)
if not match:
    print("SKILL.md: missing YAML frontmatter")
    sys.exit(1)

frontmatter = match.group(1)
fields = {}
for line in frontmatter.splitlines():
    if ":" in line:
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()

name = fields.get("name", "")
description = fields.get("description", "")
if not re.match(r"^[a-z0-9-]{1,64}$", name):
    print(f"SKILL.md: invalid skill name {name!r}")
    sys.exit(1)
if not description:
    print("SKILL.md: missing description")
    sys.exit(1)

required = [
    "references/error-catalog.zh-CN.md",
    "references/language-comparison.zh-CN.md",
    "references/self-review.zh-CN.md",
    "scripts/arkts_guard_check.py",
    "agents/openai.yaml",
]
missing = [path for path in required if not (root / path).exists()]
if missing:
    print("missing files:", ", ".join(missing))
    sys.exit(1)

print("arkts-ai-guard-zh validation passed")
PY

python3 scripts/arkts_guard_check.py examples/bad-to-good.ets >/dev/null

TMP_FILE="$(mktemp)"
trap 'rm -f "$TMP_FILE"' EXIT
python3 - "$TMP_FILE" <<'PY'
from pathlib import Path
import sys

Path(sys.argv[1]).write_text(
    "var value: any = 1\n"
    "let model = {}\n"
    "delete model.name\n"
    "let view = <Text>Hello</Text>\n",
    encoding="utf-8",
)
PY

if python3 scripts/arkts_guard_check.py "$TMP_FILE" >/dev/null 2>&1; then
    echo "arkts_guard_check.py: expected bad ArkTS sample to fail"
    exit 1
fi
