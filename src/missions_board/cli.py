import argparse
import json
import sys
from .core import STATUSES, analyze, chart_svg, demo_missions
from .server import serve

TEXT = {
    "en": {"title": "ARA 1494 — Future Missions Board (demo, reference 2026-12-18)",
           "concept": "Concept", "funded": "Funded", "building": "Building",
           "testing": "Testing", "ready": "Ready",
           "summary": "{total} missions · mean confidence {avg:.0f}% · ready {ready:.0f}% · next launch {nxt} · {alerts} honest alerts",
           "alerts": "Honest alerts:"},
    "pt": {"title": "ARA 1494 — Quadro de Missões Futuras (demo, referência 2026-12-18)",
           "concept": "Conceito", "funded": "Financiada", "building": "Construindo",
           "testing": "Testando", "ready": "Pronta",
           "summary": "{total} missões · confiança média {avg:.0f}% · prontas {ready:.0f}% · próximo lançamento {nxt} · {alerts} alertas honestos",
           "alerts": "Alertas honestos:"},
    "es": {"title": "ARA 1494 — Tablero de Misiones Futuras (demo, referencia 2026-12-18)",
           "concept": "Concepto", "funded": "Financiada", "building": "Construyendo",
           "testing": "Probando", "ready": "Lista",
           "summary": "{total} misiones · confianza media {avg:.0f}% · listas {ready:.0f}% · próximo lanzamiento {nxt} · {alerts} alertas honestas",
           "alerts": "Alertas honestas:"},
}


def show(summary, lang="en"):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"])
    for status in STATUSES:
        column = summary["columns"][status]
        print(f"[{t[status]}] ({len(column)})")
        for m in column:
            print(f"  - {m['name']:<26} {m['launch']}  {m['confidence']:>3.0f}%  {m['target']}")
    nxt = summary["next_launch"]["launch"] if summary["next_launch"] else "-"
    print(t["summary"].format(total=summary["total"], avg=summary["avg_confidence"],
                              ready=summary["ready_share_pct"], nxt=nxt,
                              alerts=summary["alert_count"]))
    if summary["alerts"]:
        print(t["alerts"])
        for a in summary["alerts"]:
            print(f"  ! {a['name']}: {a['kind']} — {a['detail']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1494 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1494")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "board", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_missions()), a.lang)
        return 0
    if a.cmd == "board":
        if not a.arg:
            print("usage: ara1494 board exemplo/missions.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["missions"], data.get("reference_date", "2026-12-18")), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_missions()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
