"""Pack anonymous comparisons from two local run folders. No network calls."""
import argparse
import json
import secrets
from pathlib import Path

def read(file):
    return file.read_text(encoding="utf-8-sig").strip()

def load(file):
    return json.loads(read(file))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("old", "new", "out"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    out = args.out
    versions = {"old":args.old, "new":args.new}
    if any(out.resolve().is_relative_to(d.resolve()) for d in versions.values()):
        parser.error("Choose a separate output folder")
    out.mkdir(parents=True, exist_ok=False)
    papers = out / "papers"
    papers.mkdir()
    key = {}
    for kind, count in [("short",30),("edits",6),("reports",3)]:
        tasks = load(args.old / (kind + ".json"))
        if len(tasks)!=count or tasks!=load(args.new / (kind + ".json")):
            raise ValueError(kind + ": missing or different inputs")
        answers = {}
        for ver, folder in versions.items():
            items = ([read(folder/f"r{i}.md") for i in range(1,4)]
                     if kind=="reports" else load(folder/(kind+"-out.json")))
            if len(items)!=count:
                raise ValueError(kind + ": missing answers")
            for item in items:
                parts = item if kind=="edits" else [item]
                if not isinstance(parts,list) or len(parts)!=(2 if kind=="edits" else 1) or not all(isinstance(x,str) and x.strip() for x in parts):
                    raise ValueError(kind + ": invalid answer")
            answers[ver] = items
        rows=[]
        for i, task in enumerate(tasks):
            order=list(versions)
            secrets.SystemRandom().shuffle(order)
            key[f"{kind}{i+1}"]=order
            rows.append(dict(id=i+1, task=task, A=answers[order[0]][i], B=answers[order[1]][i]))
        (papers/(kind+".json")).write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf8")
    (out/"private-key.json").write_text(json.dumps(key,indent=2),encoding="utf8")

if __name__ == "__main__":
    main()
