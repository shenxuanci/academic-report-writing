"""Read-only audit of CLI JSONL traces. Do not publish raw logs."""
import argparse
import json
from pathlib import Path

def audit(folder, entry):
    expected=entry.read_text("utf-8-sig").strip()
    for index in range(1,21):
        case=folder/f"t{index:02}"
        result={"case":index,"expected":index<=10,"state":"missing","passes":False}
        for trace in sorted(case.glob("*.jsonl")):
            events=[json.loads(s) for s in trace.read_text("utf-8-sig").splitlines() if s.strip()]
            if not events or events[-1].get("type")!="turn.completed":
                continue
            commands=[e["item"] for e in events if e["type"]=="item.completed" and e["item"]["type"]=="command_execution"]
            views=[x for x in commands if "name: academic-report-writing" in x.get("aggregated_output","")]
            loaded=any(expected in x["aggregated_output"].replace("\r\n","\n") for x in views)
            response=case/"answer.txt"
            if not response.is_file() or not response.read_text("utf-8-sig").strip():
                continue
            result.update(state="loaded" if loaded else "different" if views else "skipped",
                          passes=loaded if index<=10 else not views,trace=trace.name)
            break
        yield result

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("entry",type=Path)
    args=parser.parse_args()
    print(json.dumps(list(audit(args.folder,args.entry)),ensure_ascii=False,indent=2))
