"""Backfill missing public changelog entries on the default branch."""
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

LOG = Path("CHANGELOG.md")
# The last revision before this maintenance policy was introduced.
BASE = "0865cd836ea11f5a4b4f59ece295f545c635078e"
HEADING = "# 更新日志"
GROUPS = {
    "SKILL.md": "技能规则",
    "agents/": "技能配置",
    "references/": "参考规则",
    "scripts/": "工具脚本",
    "tests/": "回归测试",
    "examples/": "公开示例",
    "assets/": "展示素材",
    ".github/": "仓库自动化",
    "AGENTS.md": "维护规则",
    "requirements.txt": "运行依赖",
    "README": "使用文档",
    "使用说明.md": "使用文档",
}


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8")


def group(path):
    return next((label for prefix, label in GROUPS.items()
                 if path.startswith(prefix)), "仓库文件")


def main():
    current = LOG.read_text(encoding="utf-8") if LOG.exists() else HEADING + "\n"
    if current.splitlines()[:1] != [HEADING]:
        raise SystemExit("CHANGELOG.md 标题异常，请检查现有内容。")
    entries = []
    for sha in git("rev-list", "--first-parent", BASE + "..HEAD").splitlines():
        paths = git("diff", "--name-only", "-z", sha + "^1", sha).strip("\0").split("\0")
        changed = [path for path in paths if path and path != LOG.name]
        if not changed or f"<!-- changelog:{sha} -->" in current:
            continue
        if LOG.name in paths:
            patch = git("diff", "--unified=0", sha + "^1", sha, "--", LOG.name)
            if re.search(r"^\+(?!\+\+)(?=[^\n]*[^\s#])[^\n]+", patch, re.MULTILINE):
                continue
        stamp = datetime.fromisoformat(git("show", "-s", "--format=%cI", sha).strip())
        day = stamp.astimezone(timezone(timedelta(hours=8))).date()
        areas = "、".join(dict.fromkeys(group(path) for path in changed))
        entries.append(f"## {day} · {areas}更新\n\n本次更新涉及{areas}。"
                       f"[查看具体改动](https://github.com/sanshiliu-studio/create-amazon-listing-images/commit/{sha})\n"
                       f"<!-- changelog:{sha} -->\n")
    if entries:
        tail = current.partition("\n")[2].lstrip("\n")
        LOG.write_text(HEADING + "\n\n" + "\n".join(entries) + "\n" + tail, encoding="utf-8")


if __name__ == "__main__":
    main()
