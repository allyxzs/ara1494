import json
import os
import re
import sys
import threading
import unittest
import urllib.request
from http.server import HTTPServer

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from missions_board.core import (STATUSES, alerts_for, analyze, board_columns,
                                 chart_svg, demo_missions, next_launches)
from missions_board.server import Handler
from missions_board.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

I18N_KEYS = ["title", "subtitle", "board", "boardhint", "total", "avgconf",
             "nextlaunch", "alertcount", "alerts", "detail", "confidence",
             "launchlabel", "targetlabel", "agencylabel", "notelabel",
             "dayslabel", "nonote", "allclear", "trytitle", "tryhint",
             "analyze", "okmsg", "errmsg", "limits", "concept", "funded",
             "building", "testing", "ready", "overdue", "lowconf",
             "missingnote", "soonlow", "searchph", "upcoming"]


class TestBoard(unittest.TestCase):
    def test_demo_columns_and_counts(self):
        s = analyze(demo_missions())
        self.assertEqual(s["total"], 10)
        self.assertEqual(s["by_status"], {st: 2 for st in STATUSES})
        self.assertEqual([st for st, _ in board_columns(demo_missions())], STATUSES)
        self.assertEqual(s["columns"]["ready"][0]["name"], "Harbor Station Module")
        self.assertEqual(s["ready_share_pct"], 20.0)

    def test_confidence_and_next_launches(self):
        s = analyze(demo_missions())
        self.assertEqual(s["avg_confidence"], 66.0)
        self.assertEqual(s["avg_confidence_by_status"]["ready"], 90.0)
        self.assertEqual(s["next_launch"]["name"], "Harbor Station Module")
        self.assertEqual(s["next_launch"]["days_until"], 33)
        nxt = next_launches(demo_missions(), limit=3)
        self.assertEqual([m["name"] for m in nxt],
                         ["Harbor Station Module", "Aurora Relay", "Polar Beacon"])
        self.assertTrue(all(m["days_until"] >= 0 for m in s["next_launches"]))

    def test_honest_alerts(self):
        s = analyze(demo_missions())
        kinds = {(a["name"], a["kind"]) for a in s["alerts"]}
        self.assertEqual(s["alert_count"], 5)
        self.assertIn(("Solstice Sail", "overdue"), kinds)
        self.assertIn(("Solstice Sail", "low_confidence"), kinds)
        self.assertIn(("Tidewater Orbiter", "low_confidence"), kinds)
        self.assertIn(("Quiet Comet Rendezvous", "missing_note"), kinds)
        self.assertEqual([m["name"] for m in s["overdue"]], ["Solstice Sail"])

    def test_soon_low_confidence_alert(self):
        soon = [{"name": "Rush Job", "target": "Moon", "agency": "X",
                 "status": "testing", "launch": "2027-02-01",
                 "confidence": 55, "note": "Honestly shaky."}]
        self.assertEqual([a["kind"] for a in alerts_for(soon)],
                         ["soon_low_confidence"])

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze([])
        base = demo_missions()[0]
        for bad in [dict(base, status="launched"),
                    dict(base, launch="20/01/2027"),
                    dict(base, confidence=140),
                    dict(base, name=""),
                    ]:
            with self.assertRaises(ValueError):
                analyze([bad])
        with self.assertRaises(ValueError):
            analyze([base, dict(base)])  # duplicate name

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_missions()), chart_svg(demo_missions()))
        self.assertIn("Future missions by status", chart_svg(demo_missions()))
        self.assertIn("#818cf8", chart_svg(demo_missions()))

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1494-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       '||"en"', "documentElement.lang"]:
            self.assertIn(needle, PAGE)
        # every i18n key exists exactly once per language (en/pt/es),
        # counted only inside the I18N dictionary block
        block = PAGE.split("const I18N={", 1)[1].split("let lang=", 1)[0]
        for key in I18N_KEYS:
            self.assertEqual(
                len(re.findall(r'(?<![A-Za-z_])' + key + r':"', block)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "14940"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/missions.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        s = analyze(data["missions"], data["reference_date"])
        self.assertEqual(s["total"], 10)
        self.assertEqual(s["avg_confidence"], 66.0)

    def test_http_api(self):
        server = HTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r),
                                 {"ok": True, "agente": "ara1494", "porta": 14940})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["total"], 10)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/board",
                data=json.dumps({"missions": demo_missions()}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as r:
                body = json.load(r)
            self.assertEqual(body["alert_count"], 5)
            self.assertEqual(body["by_status"]["ready"], 2)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
