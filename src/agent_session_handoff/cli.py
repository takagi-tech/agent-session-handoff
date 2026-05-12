#!/usr/bin/env python3
"""agent-session-handoff のCLI。"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_git(args: list[str]) -> str:
    if not shutil.which("git"):
        return "git: not found"
    inside = subprocess.run(
        ["git", "rev-parse", "--is-inside-work-tree"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    if inside.returncode != 0:
        return ""
    result = subprocess.run(
        ["git", *args],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    return result.stdout.strip()


def cmd_init(_: argparse.Namespace) -> int:
    target = Path("HANDOFF.md")
    if target.exists():
        print("HANDOFF.md は既に存在します")
        return 0
    template = Path(__file__).parent / "templates" / "HANDOFF.md"
    target.write_text(template.read_text(encoding="utf-8"), encoding="utf-8")
    print("HANDOFF.md を作成しました")
    return 0


def cmd_status(_: argparse.Namespace) -> int:
    handoff = Path("HANDOFF.md")
    print(f"HANDOFF.md: {'あり' if handoff.exists() else 'なし'}")
    print()
    print("Git status:")
    status = run_git(["status", "--short"])
    print(status if status else "(変更なし、またはGitリポジトリではありません)")
    print()
    print("Git branch:")
    branch = run_git(["branch", "--show-current"])
    print(branch if branch else "(不明)")
    return 0


def cmd_check(_: argparse.Namespace) -> int:
    patterns = [
        "sk-",
        "API_KEY=",
        "TOKEN=",
        "SECRET=",
        "PASSWORD=",
        "192.168.",
        "10.0.",
    ]
    problems: list[str] = []
    for path in Path(".").rglob("*"):
        if not path.is_file():
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if any(part in {".git", ".venv", "venv", "__pycache__", "site-packages", "node_modules"} for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern in patterns:
            if pattern in text:
                problems.append(f"{path}: contains {pattern}")
                break
    if problems:
        print("確認が必要な可能性があります:")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("明らかな秘密情報パターンは見つかりませんでした")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="session-handoff")
    sub = parser.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init", help="テンプレートからHANDOFF.mdを作成する")
    init.set_defaults(func=cmd_init)

    status = sub.add_parser("status", help="HANDOFF.mdとGit状態を表示する")
    status.set_defaults(func=cmd_status)

    check = sub.add_parser("check", help="公開前の簡易安全チェックを実行する")
    check.set_defaults(func=cmd_check)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
