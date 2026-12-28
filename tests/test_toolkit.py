import csv
import json
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
TEMPLATES = os.path.join(ROOT, "templates")
EXAMPLES = os.path.join(ROOT, "examples")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_questions():
    return json.loads(read(os.path.join(DOCS, "questions.json")))


class QuickScanTests(unittest.TestCase):
    def setUp(self):
        self.data = load_questions()

    def test_structure(self):
        self.assertEqual(len(self.data["dimensions"]), 5)
        ids = []
        for dim in self.data["dimensions"]:
            self.assertEqual(len(dim["questions"]), 2, dim["id"])
            self.assertTrue(dim["name"]["en"])
            self.assertTrue(dim["name"]["it"])
            self.assertTrue(dim["action"]["en"])
            self.assertTrue(dim["action"]["it"])
            for q in dim["questions"]:
                self.assertTrue(q["id"])
                self.assertTrue(q["text"]["en"])
                self.assertTrue(q["text"]["it"])
                ids.append(q["id"])
        self.assertEqual(len(ids), 10)
        self.assertEqual(len(set(ids)), 10)
        self.assertEqual(sorted(q["value"] for q in self.data["scale"]), [0, 1, 2])
        self.assertEqual(self.data["bands"][0]["min"], 0)
        self.assertEqual(self.data["bands"][-1]["max"], 20)
        for left, right in zip(self.data["bands"], self.data["bands"][1:]):
            self.assertEqual(left["max"] + 1, right["min"])

    def test_js_bundle_matches_json(self):
        text = read(os.path.join(DOCS, "questions.js"))
        self.assertIn("window.AICO_SCAN_DATA", text)
        payload = text.split("window.AICO_SCAN_DATA", 1)[1]
        payload = payload.split("=", 1)[1].strip().rstrip(";")
        self.assertEqual(json.loads(payload), self.data)

    def test_ui_has_required_strings(self):
        for key in [
            "language", "answered", "results_title", "score", "total_of",
            "next_actions", "all_good", "reset", "print", "footer",
            "source_link", "repo_link", "advisor_link",
        ]:
            self.assertIn(key, self.data["ui"])
            self.assertTrue(self.data["ui"][key]["en"])
            self.assertTrue(self.data["ui"][key]["it"])

    def test_disclaimer(self):
        for lang in ("en", "it"):
            d = self.data["disclaimer"][lang].lower()
            self.assertIn("not" if lang == "en" else "non", d)
            self.assertIn("legal advice" if lang == "en" else "consulenza legale", d)
            self.assertIn("certification" if lang == "en" else "certificazione", d)


class PublicSurfaceTests(unittest.TestCase):
    def test_no_trackers_or_external_assets(self):
        index = read(os.path.join(DOCS, "index.html"))
        app = read(os.path.join(DOCS, "app.js"))
        css = read(os.path.join(DOCS, "styles.css"))
        self.assertNotRegex(index, r'<script[^>]+src=["\']https?://')
        self.assertNotRegex(index, r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']https?://')
        self.assertNotIn("http://", app)
        self.assertNotIn("https://", app)
        self.assertNotIn("@import", css)
        for token in ["googletagmanager", "google-analytics", "hotjar", "facebook.net", "fbq("]:
            self.assertNotIn(token, (index + app + css).lower())
        self.assertNotIn("fetch(", app)
        self.assertNotIn("XMLHttpRequest", app)
        self.assertNotIn("sendBeacon", app)

    def test_no_internal_paths_or_credentials(self):
        forbidden = [
            "Dropbox", "TAI-BOARD", "TAI-STATE", "tai-research", "max@swisspresence",
            "aico.facebook", "ig_page_", "C96X3oy", "oauth", "token",
        ]
        for root, _, files in os.walk(ROOT):
            for name in files:
                if name in {"LICENSE-CONTENT"} or os.path.splitext(name)[1].lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"}:
                    continue
                rel = os.path.relpath(os.path.join(root, name), ROOT)
                if rel.split(os.sep)[0] in {"tests", ".git", "__pycache__"}:
                    continue
                path = os.path.join(root, name)
                text = read(path)
                for word in forbidden:
                    self.assertNotIn(word, text, f"{word!r} found in {os.path.relpath(path, ROOT)}")

    def test_required_docs_exist(self):
        for path in [
            "README.md", "README.it.md", "CONTRIBUTING.md", "NOTICE.md",
            "SOURCES.md", "CHANGELOG.md", "LICENSE", "LICENSE-CONTENT",
            "docs/index.html", "docs/styles.css", "docs/app.js", "docs/questions.json",
            "docs/questions.js", "docs/sources.html", "docs/quick-scan.md",
            "docs/quick-scan.it.md", "templates/ai-agent-oversight-card.md",
            "templates/ai-agent-oversight-card.it.md", "templates/ai-use-case-inventory.csv",
            "templates/ai-use-case-inventory.json", "templates/ai-decision-log.csv",
            "templates/ai-decision-log.json", "templates/board-one-page-checklist.md",
            "templates/board-one-page-checklist.it.md", "examples/README.md",
        ]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, path)), path)

    def test_templates_have_required_fields(self):
        headings = read(os.path.join(TEMPLATES, "ai-agent-oversight-card.md"))
        for keyword in ["Business owner", "Technical owner", "Purpose", "Human approval", "Logging", "Stop and escalation", "Testing and review", "Change history"]:
            self.assertIn(keyword, headings)

        with open(os.path.join(TEMPLATES, "ai-use-case-inventory.csv"), newline="", encoding="utf-8") as f:
            header = next(csv.reader(f))
        for col in ["use_case_id", "business_owner", "technical_owner", "risk_level", "human_oversight", "next_review"]:
            self.assertIn(col, header)

        with open(os.path.join(TEMPLATES, "ai-decision-log.csv"), newline="", encoding="utf-8") as f:
            header = next(csv.reader(f))
        for col in ["decision_id", "date", "use_case_id", "decision", "decision_maker", "rationale", "evidence"]:
            self.assertIn(col, header)

        inv = json.loads(read(os.path.join(TEMPLATES, "ai-use-case-inventory.json")))
        self.assertIn("use_cases", inv)
        log = json.loads(read(os.path.join(TEMPLATES, "ai-decision-log.json")))
        self.assertIn("decisions", log)

    def test_examples_are_synthetic(self):
        for path in [
            "examples/synthetic-ai-use-case-inventory.csv",
            "examples/synthetic-ai-use-case-inventory.json",
            "examples/synthetic-ai-decision-log.csv",
            "examples/synthetic-ai-agent-oversight-card.md",
        ]:
            text = read(os.path.join(ROOT, path)).lower()
            self.assertIn("synthetic", text, path)


if __name__ == "__main__":
    unittest.main()
