import unittest

from agent_native_video_brief_lab import build_timeline, qa_timeline


class VideoBriefTests(unittest.TestCase):
    def test_timeline_duration_adds_scenes(self):
        timeline = build_timeline({"scenes": [{"duration_seconds": 2}, {"duration_seconds": 3}]})
        self.assertEqual(timeline["duration_seconds"], 5)

    def test_missing_license_is_warning(self):
        timeline = build_timeline({"scenes": [{"assets": [{"name": "x", "source": "fixture"}]}]})
        qa = qa_timeline(timeline)
        self.assertFalse(qa["passed"])
        self.assertIn("missing asset license", " ".join(qa["warnings"]))


if __name__ == "__main__":
    unittest.main()
