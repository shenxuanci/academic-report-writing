"""Run isolated Codex comparisons. Never point output at a published directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import shutil
import subprocess

def guide(folder):
    files = [folder / "SKILL.md", *sorted((folder / "references").glob("*.md"))]
    if len(files) < 2:
        raise ValueError(f"No references in {folder}")
    return "\n".join(p.name + "\n" + p.read_text("utf-8-sig") for p in files)

def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2), "utf-8")

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "candidate", "out"):
        cli.add_argument(name, type=Path)
    cli.add_argument("--model", required=True)
    cli.add_argument("--import-dir", type=Path, help="Reuse existing baseline01.txt, candidate01.txt, etc.")
    args = cli.parse_args()
    cases = json.loads(Path(__file__).with_name("cases.json").read_text("utf-8-sig"))
    guides = {k: guide(getattr(args,k)) for k in ("baseline", "candidate")}
    dest = args.out.resolve()
    if any(dest.is_relative_to(getattr(args,k).resolve()) for k in guides):
        cli.error("Output must be outside both skills")
    cmd = shutil.which("codex.cmd" if os.name == "nt" else "codex")
    if not args.import_dir and not cmd:
        cli.error("Install Codex CLI or use --import-dir")
    dest.mkdir(parents=True, exist_ok=False)
    info = {"model": args.model, "imported": bool(args.import_dir),
            "sha256": {k: hashlib.sha256(v.encode()).hexdigest() for k,v in guides.items()},
            "runs": {}}
    pairs, key = [], {}
    for i, case in enumerate(cases,1):
        entry = {"id": i, "task": case}
        order = list(guides)
        secrets.SystemRandom().shuffle(order)
        key[i] = dict(zip("AB",order))
        for label, version in key[i].items():
            filename = f"{version}{i:02}.txt"
            target = dest / filename
            if args.import_dir:
                shutil.copyfile(args.import_dir / filename, target)
                status = "imported"
            else:
                prompt = ("中文写作行为测试。以下为完整技能和已加载参考资料。只依据它们处理末尾任务，禁止调用工具、读取文件或执行命令。直接返回面向用户的结果。\n"
                          + guides[version] + "\n用户任务\n" + case)
                with target.with_suffix(".log").open("wb") as log:
                    status = subprocess.run([cmd,"exec","-m",args.model,"--ignore-user-config",
                        "--ephemeral","--skip-git-repo-check","--sandbox","read-only",
                        "-c",'model_reasoning_effort="low"',"-o",str(target),"-"],
                        input=prompt.encode(),cwd=dest,stdout=log,stderr=log,timeout=300).returncode
            info["runs"][filename] = status
            save(dest/"metadata.json",info)
            if status not in (0,"imported") or not target.is_file() or not target.read_text("utf-8-sig").strip():
                raise RuntimeError(f"Missing or failed output: {filename}")
            entry[label] = target.read_text("utf-8-sig").strip()
        pairs.append(entry)
    save(dest/"pairs.json", pairs)
    save(dest/"key.json", key)

if __name__ == "__main__":
    main()
