import tempfile
import unittest
from pathlib import Path

from trudy_training.io import read_jsonl, write_jsonl
from trudy_training.schema import SCHEMA_VERSION


class JsonlReaderTest(unittest.TestCase):
    def example(self, request="hello"):
        return {
            "example_id": "test-1",
            "version": {"schema_version": SCHEMA_VERSION},
            "user_request": request,
            "task_category": "no_health_data_needed",
            "domains_involved": [],
            "expected_answer": "hello",
        }

    def test_unicode_separators_round_trip(self):
        example = self.example("first\u2028second\u2029third\u0085fourth")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.jsonl"
            write_jsonl(path, [example])
            self.assertEqual(read_jsonl(path), [example])

    def test_invalid_json_reports_physical_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.jsonl"
            path.write_text("\n{broken\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, r"^line 2:"):
                read_jsonl(path)

    def test_non_object_records_report_physical_line(self):
        for record in ("[]", "null", "42", '"text"'):
            with self.subTest(record=record), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "data.jsonl"
                path.write_text("\n" + record + "\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, r"^line 2: expected a JSON object"):
                    read_jsonl(path)

    def test_blank_lines_and_schema_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.jsonl"
            write_jsonl(path, [self.example()])
            path.write_text("\n" + path.read_text(encoding="utf-8") + "\n", encoding="utf-8")
            self.assertEqual(read_jsonl(path), [self.example()])
            with path.open("a", encoding="utf-8") as output:
                output.write("{}\n")
            with self.assertRaisesRegex(ValueError, r"^line 4: missing required fields"):
                read_jsonl(path)


if __name__ == "__main__":
    unittest.main()
