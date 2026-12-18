import json, sys
from pathlib import Path
from .core import analyze_agencies, chart_svg, demo
from .server import serve
def _print(result):
    print(result["summaryText"])
    for a in result["agencies"]:
        print(f"  {a['name']:<12} {a['country']:<8} since {a['founded']}  age {a['age']:>2}y  score {a['score']:>3}/100  {a['tier']}")
def main(argv=None):
    args = [a for a in (argv if argv is not None else sys.argv[1:]) if not a.startswith("--lang")]
    as_json = "--json" in args; args = [a for a in args if a != "--json"]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1486 1.0.0")
        elif cmd == "demo":
            if as_json:
                print(json.dumps(demo(), ensure_ascii=False, indent=2))
            else:
                print("ARA 1486 Space Agencies Atlas — demo (fixed illustrative set, 2026)")
                _print(demo())
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            Path(out).write_text(chart_svg(), encoding="utf-8"); print(out)
        elif cmd == "atlas":
            if len(args) < 2:
                print("usage: ara1486 atlas <agencies.json> [--json]", file=sys.stderr); return 2
            result = analyze_agencies(json.loads(Path(args[1]).read_text(encoding="utf-8")))
            print(json.dumps(result, ensure_ascii=False, indent=2)) if as_json else _print(result)
        elif cmd == "serve":
            serve()
        else:
            print(f"unknown command: {cmd}", file=sys.stderr); return 2
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 1
    return 0
