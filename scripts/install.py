#!/usr/bin/env python3
"""Install the local skills and pinned official dependencies without overwriting."""
import argparse
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import tempfile


ROOT = Path(__file__).resolve().parents[1]
UPSTREAMS = {
    "get-offer": (
        "https://github.com/beautfulmt/GetOffer.git",
        "f1dbf109ff37ee178583fc450ec5c19c6432edf8",
        "skills/get-offer",
    ),
    "boss-crawler": (
        "https://github.com/zhansan379/boss-crawler-skill.git",
        "122e6f632c97ab48103ff0eeef8ce976f482f28e",
        ".",
    ),
}
LOCAL_SKILLS = ("internship-offer-workflow", "internship-project-strategist")


def default_destination():
    return Path(os.environ.get("CODEX_HOME") or str(Path.home() / ".codex")) / "skills"


def plan(destination):
    """Refuse any existing target, including broken symlinks, before network I/O."""
    destination = Path(destination).expanduser().absolute()
    targets = {name: destination / name for name in (*LOCAL_SKILLS, *UPSTREAMS)}
    existing = [str(p) for p in targets.values() if os.path.lexists(p)]
    if existing:
        raise ValueError("目标已存在，未覆盖；请备份旧目录或改用 --dest：\n" + "\n".join(existing))
    for name in LOCAL_SKILLS:
        if not (ROOT / "skills" / name / "SKILL.md").is_file():
            raise ValueError("本地技能缺失：" + name)
    return targets


def fetch_upstream(name, workspace):
    """Git retrieves the exact commit; never use locally installed private data."""
    url, commit, relative = UPSTREAMS[name]
    checkout = workspace / name
    commands = [
        ["git", "init", "--quiet", str(checkout)],
        ["git", "-C", str(checkout), "remote", "add", "origin", url],
        ["git", "-C", str(checkout), "fetch", "--quiet", "--depth=1", "origin", commit],
        ["git", "-C", str(checkout), "-c", "core.hooksPath=", "checkout", "--quiet", "--detach", "FETCH_HEAD"],
    ]
    for command in commands:
        subprocess.run(command, check=True, timeout=180, stdin=subprocess.DEVNULL)
    actual = subprocess.check_output(
        ["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True, timeout=15
    ).strip()
    if actual != commit:
        raise ValueError("上游版本不匹配：" + name)
    source = checkout / Path(*PurePosixPath(relative).parts)
    if not (source / "SKILL.md").is_file():
        raise ValueError("上游技能入口缺失：" + name)
    return source


def install(destination, dry_run=False):
    targets = plan(destination)
    for name, target in targets.items():
        origin = "本仓库" if name in LOCAL_SKILLS else UPSTREAMS[name][0]
        print(f"{name}: {origin} -> {target}")
    if dry_run:
        print("预览完成，未联网、未创建安装目录。")
        return targets
    if not shutil.which("git"):
        raise ValueError("请先安装 Git 并加入 PATH。")
    # Downloads and validation finish before any destination is modified.
    with tempfile.TemporaryDirectory(prefix="offer-skills-") as temporary:
        workspace = Path(temporary)
        sources = {name: ROOT / "skills" / name for name in LOCAL_SKILLS}
        for name in UPSTREAMS:
            print("正在获取固定上游版本：" + name, flush=True)
            sources[name] = fetch_upstream(name, workspace)
        plan(destination)  # Recheck after the downloads; do not overwrite a racing install.
        for name, target in targets.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(
                sources[name], target,
                ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc", ".venv"),
            )
            print("已安装：" + str(target), flush=True)
    print("安装完成。下一轮调用 $internship-offer-workflow。")
    print("BOSS 的 Python 依赖、Chrome、模型端点与登录需按上游说明配置；本脚本不执行投递。")
    return targets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=default_destination(), help="技能根目录")
    parser.add_argument("--dry-run", action="store_true", help="只预览，不联网或写文件")
    args = parser.parse_args()
    try:
        install(args.dest, args.dry_run)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print("安装未完成：" + str(exc))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
