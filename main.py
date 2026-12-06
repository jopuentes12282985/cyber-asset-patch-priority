"""Prioritize patch work using declared severity, exposure and criticality."""

def analyze(data):
    result=[]
    for x in data["assets"]:
        severity=float(x["severity"]); criticality=int(x["criticality"])
        if not 0<=severity<=10 or not 1<=criticality<=5: raise ValueError("invalid rating")
        score=severity*criticality*(2 if x["exposed"] else 1)
        result.append({"id":x["id"],"score":score})
    return sorted(result,key=lambda x:(-x["score"],x["id"]))

def main():
    import argparse
    import json
    import sys
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="JSON input file; omit to read stdin")
    args = parser.parse_args()
    try:
        data = json.loads(Path(args.input).read_text(encoding="utf-8")) if args.input else json.load(sys.stdin)
        print(json.dumps(analyze(data), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError, OverflowError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")

if __name__ == "__main__":
    main()

