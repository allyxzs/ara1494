"""Core of ARA 1494 Future Missions Board.

A local, honest board of future missions: missions grouped by status into
kanban columns, counts, next launches, mean confidence and honest alerts
for overdue dates, low confidence and missing status notes.
Standard library only, deterministic, offline.
"""
from collections import Counter
from datetime import date
from xml.sax.saxutils import escape

STATUSES = ["concept", "funded", "building", "testing", "ready"]
REFERENCE_DATE = "2026-12-18"
LOW_CONFIDENCE = 50
SOON_DAYS = 180
SOON_CONFIDENCE = 60


def _parse_date(value, field="launch"):
    try:
        return date.fromisoformat(str(value))
    except (TypeError, ValueError):
        raise ValueError(f"bad {field} date: {value!r} (expected YYYY-MM-DD)")


def validate(missions):
    if not missions or not isinstance(missions, list):
        raise ValueError("no missions")
    seen = set()
    for m in missions:
        if not isinstance(m, dict) or not str(m.get("name", "")).strip():
            raise ValueError("mission without name")
        name = str(m["name"]).strip()
        if name in seen:
            raise ValueError(f"duplicate mission: {name}")
        seen.add(name)
        if m.get("status") not in STATUSES:
            raise ValueError(f"unknown status for {name}: {m.get('status')}")
        _parse_date(m.get("launch"))
        try:
            conf = float(m["confidence"])
        except (KeyError, TypeError, ValueError):
            raise ValueError(f"bad confidence for {name}: {m.get('confidence')!r}")
        if not 0 <= conf <= 100:
            raise ValueError(f"confidence out of range 0-100 for {name}: {conf}")


def _enrich(mission, ref):
    launch = _parse_date(mission["launch"])
    note = str(mission.get("note", "") or "").strip()
    return {
        "name": str(mission["name"]).strip(),
        "target": str(mission.get("target", "") or "").strip(),
        "agency": str(mission.get("agency", "") or "").strip(),
        "status": mission["status"],
        "launch": launch.isoformat(),
        "days_until": (launch - ref).days,
        "confidence": float(mission["confidence"]),
        "note": note,
        "has_note": bool(note),
    }


def alerts_for(missions, reference_date=REFERENCE_DATE):
    """Honest alerts: overdue, low confidence, missing note, soon-but-shaky."""
    validate(missions)
    ref = _parse_date(reference_date, "reference_date")
    alerts = []
    for m in (_enrich(x, ref) for x in missions):
        if m["days_until"] < 0:
            alerts.append({"name": m["name"], "kind": "overdue",
                           "detail": f"launch {m['launch']} is {-m['days_until']} days before {ref.isoformat()} and status is still {m['status']}"})
        if m["confidence"] < LOW_CONFIDENCE:
            alerts.append({"name": m["name"], "kind": "low_confidence",
                           "detail": f"confidence {m['confidence']:.0f}% is below {LOW_CONFIDENCE}%"})
        if not m["has_note"]:
            alerts.append({"name": m["name"], "kind": "missing_note",
                           "detail": "no honest status note recorded"})
        if 0 <= m["days_until"] <= SOON_DAYS and m["confidence"] < SOON_CONFIDENCE:
            alerts.append({"name": m["name"], "kind": "soon_low_confidence",
                           "detail": f"launches in {m['days_until']} days with only {m['confidence']:.0f}% confidence"})
    order = {"overdue": 0, "soon_low_confidence": 1, "low_confidence": 2, "missing_note": 3}
    return sorted(alerts, key=lambda a: (order[a["kind"]], a["name"]))


def analyze(missions, reference_date=REFERENCE_DATE):
    validate(missions)
    ref = _parse_date(reference_date, "reference_date")
    enriched = sorted((_enrich(m, ref) for m in missions),
                      key=lambda m: (m["launch"], m["name"]))
    counts = Counter(m["status"] for m in enriched)
    columns = {s: [m for m in enriched if m["status"] == s] for s in STATUSES}
    by_status = {s: counts.get(s, 0) for s in STATUSES}
    avg_by_status = {}
    for s in STATUSES:
        vals = [m["confidence"] for m in columns[s]]
        avg_by_status[s] = round(sum(vals) / len(vals), 1) if vals else None
    upcoming = [m for m in enriched if m["days_until"] >= 0]
    overdue = [m for m in enriched if m["days_until"] < 0]
    alerts = alerts_for(missions, reference_date)
    return {
        "agent": "ara1494",
        "reference_date": ref.isoformat(),
        "total": len(enriched),
        "statuses": list(STATUSES),
        "by_status": by_status,
        "columns": columns,
        "missions": enriched,
        "avg_confidence": round(sum(m["confidence"] for m in enriched) / len(enriched), 1),
        "avg_confidence_by_status": avg_by_status,
        "ready_share_pct": round(100.0 * by_status["ready"] / len(enriched), 1),
        "next_launches": upcoming[:5],
        "next_launch": upcoming[0] if upcoming else None,
        "overdue": overdue,
        "alerts": alerts,
        "alert_count": len(alerts),
        "targets": sorted({m["target"] for m in enriched if m["target"]}),
    }


def board_columns(missions, reference_date=REFERENCE_DATE):
    """Kanban columns in pipeline order: [(status, [missions...]), ...]."""
    summary = analyze(missions, reference_date)
    return [(s, summary["columns"][s]) for s in STATUSES]


def next_launches(missions, reference_date=REFERENCE_DATE, limit=5):
    return analyze(missions, reference_date)["next_launches"][:limit]


def demo_missions():
    """Fixed fictional demo board (reference date 2026-12-18)."""
    return [
        {"name": "Harbor Station Module", "target": "Low Earth orbit", "agency": "Harbor Program",
         "status": "ready", "launch": "2027-01-20", "confidence": 92,
         "note": "Flight unit accepted; waiting only on the launch slot."},
        {"name": "Aurora Relay", "target": "Lunar south pole", "agency": "Aurora Program",
         "status": "testing", "launch": "2027-03-15", "confidence": 78,
         "note": "Thermal-vacuum test slipped two weeks; retest is booked."},
        {"name": "Polar Beacon", "target": "Lunar north pole", "agency": "Aurora Program",
         "status": "ready", "launch": "2027-05-06", "confidence": 88,
         "note": "Beacon and lander mated; final software load pending."},
        {"name": "Verdant Greenhouse Demo", "target": "Low Earth orbit", "agency": "Verdant Lab",
         "status": "funded", "launch": "2027-08-12", "confidence": 83,
         "note": "Funding confirmed; hardware orders placed."},
        {"name": "Ember Probe", "target": "Mars", "agency": "Ember Team",
         "status": "building", "launch": "2028-11-02", "confidence": 64,
         "note": "Heat shield cast; avionics integration is the long pole."},
        {"name": "Dust Runner Rover", "target": "Mars", "agency": "Ember Team",
         "status": "building", "launch": "2028-11-20", "confidence": 55,
         "note": "Wheel actuators passed; sample tubes still in redesign."},
        {"name": "Northlight Telescope", "target": "Sun-Earth L2", "agency": "Northlight Consortium",
         "status": "funded", "launch": "2029-09-01", "confidence": 71,
         "note": "Mirror segments polished; sunshield review next quarter."},
        {"name": "Quiet Comet Rendezvous", "target": "Comet", "agency": "Quiet Team",
         "status": "concept", "launch": "2030-04-18", "confidence": 44, "note": ""},
        {"name": "Tidewater Orbiter", "target": "Europa", "agency": "Tidewater Group",
         "status": "concept", "launch": "2031-06-10", "confidence": 38,
         "note": "Concept study only; radiation shielding is unsolved."},
        {"name": "Solstice Sail", "target": "Solar orbit", "agency": "Solstice Project",
         "status": "testing", "launch": "2026-11-30", "confidence": 47,
         "note": "Sail deployment snagged in test; date already passed, needs a new slot."},
    ]


def chart_svg(missions, reference_date=REFERENCE_DATE):
    """Deterministic SVG: missions per status column + mean confidence."""
    s = analyze(missions, reference_date)
    max_count = max(s["by_status"].values()) or 1
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Future missions by status">',
           '<rect width="880" height="460" fill="#0b0d24"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#eef2ff">ARA 1494 — Future missions by status</text>',
           f'<text x="40" y="76" font-family="monospace" font-size="14" fill="#c7d2fe">{s["total"]} missions · mean confidence {s["avg_confidence"]:.0f}% · {s["alert_count"]} honest alerts · reference {s["reference_date"]}</text>']
    colors = {"concept": "#64748b", "funded": "#38bdf8", "building": "#818cf8",
              "testing": "#c084fc", "ready": "#34d399"}
    for i, status in enumerate(STATUSES):
        count = s["by_status"][status]
        avg = s["avg_confidence_by_status"][status]
        x = 70 + i * 160
        h = 40 + (count / max_count) * 220
        y = 390 - h
        out.append(f'<rect x="{x}" y="{y:.1f}" width="110" height="{h:.1f}" rx="14" fill="{colors[status]}" opacity="0.9"/>')
        out.append(f'<text x="{x + 55}" y="{y - 14:.1f}" text-anchor="middle" font-family="monospace" font-size="26" font-weight="700" fill="#ffffff">{count}</text>')
        out.append(f'<text x="{x + 55}" y="420" text-anchor="middle" font-family="monospace" font-size="15" fill="#c7d2fe">{escape(status)}</text>')
        if avg is not None:
            out.append(f'<text x="{x + 55}" y="442" text-anchor="middle" font-family="monospace" font-size="13" fill="#a5b4fc">avg {avg:.0f}%</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
