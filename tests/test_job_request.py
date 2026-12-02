import unittest

from worker.job_request import RequestError, build_request


class JobRequestTests(unittest.TestCase):
    def valid(self, **overrides):
        values = {
            "topic": "Hidden engineering behind ancient observatories",
            "languages": ["bn", "hi"],
            "video_format": "long",
            "duration_seconds": 180,
            "approval_confirmed": True,
        }
        values.update(overrides)
        return build_request(**values)

    def test_builds_dual_language_three_minute_request(self):
        request = self.valid()
        self.assertEqual(request["languages"], ["bn", "hi"])
        self.assertEqual(request["duration_seconds"], 180)
        self.assertEqual(request["aspect_ratio"], "16:9")
        self.assertEqual(request["execution"]["state"], "not_started")

    def test_requires_founder_approval(self):
        with self.assertRaisesRegex(RequestError, "founder approval"):
            self.valid(approval_confirmed=False)

    def test_rejects_unknown_language(self):
        with self.assertRaisesRegex(RequestError, "unsupported language"):
            self.valid(languages=["bn", "xx"])

    def test_rejects_invalid_duration(self):
        with self.assertRaisesRegex(RequestError, "between 180 and 600"):
            self.valid(duration_seconds=90)

    def test_rejects_empty_or_oversized_topic(self):
        with self.assertRaises(RequestError):
            self.valid(topic="   ")
        with self.assertRaises(RequestError):
            self.valid(topic="x" * 501)

    def test_short_uses_vertical_aspect_ratio(self):
        request = self.valid(video_format="short", duration_seconds=45, languages=["bn"])
        self.assertEqual(request["aspect_ratio"], "9:16")


if __name__ == "__main__":
    unittest.main()
