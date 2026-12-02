import unittest

from worker.scene_plan import ScenePlanError, validate_scene_plan


def valid_plan():
    return {
        "schema_version": 1,
        "title": "How ancient observatories tracked the sky",
        "duration_seconds": 60,
        "languages": ["bn", "hi"],
        "scenes": [
            {
                "start_seconds": 0,
                "end_seconds": 30,
                "visual_description": "An illustrated observatory beneath a star-filled night sky.",
                "narration": {
                    "bn": "প্রাচীন পর্যবেক্ষণাগার আকাশের গতিপথ বুঝতে সাহায্য করত।",
                    "hi": "प्राचीन वेधशालाएँ आकाश की गति समझने में मदद करती थीं।",
                },
                "on_screen_text": {"bn": "প্রাচীন জ্যোতির্বিজ্ঞান", "hi": "प्राचीन खगोल विज्ञान"},
            },
            {
                "start_seconds": 30,
                "end_seconds": 60,
                "visual_description": "A simple animated diagram traces the movement of a bright star.",
                "narration": {
                    "bn": "নিয়মিত পর্যবেক্ষণ থেকে তারা সময় ও ঋতু চিনত।",
                    "hi": "नियमित निरीक्षण से वे समय और ऋतुओं को पहचानते थे।",
                },
                "on_screen_text": {"bn": "আকাশ পর্যবেক্ষণ", "hi": "आकाश का निरीक्षण"},
            },
        ],
    }


class ScenePlanTests(unittest.TestCase):
    def test_accepts_complete_bilingual_timeline(self):
        result = validate_scene_plan(valid_plan())
        self.assertTrue(result["validation"]["timeline_complete"])
        self.assertEqual(result["execution"]["state"], "not_started")
        self.assertEqual(result["scenes"][1]["start_seconds"], 30)

    def test_rejects_gap_or_overlap(self):
        plan = valid_plan()
        plan["scenes"][1]["start_seconds"] = 31
        with self.assertRaisesRegex(ScenePlanError, "must start at 30s"):
            validate_scene_plan(plan)

    def test_rejects_incomplete_language_variant(self):
        plan = valid_plan()
        del plan["scenes"][0]["narration"]["hi"]
        with self.assertRaisesRegex(ScenePlanError, "missing language variants"):
            validate_scene_plan(plan)

    def test_rejects_timeline_shorter_than_requested_duration(self):
        plan = valid_plan()
        plan["scenes"][1]["end_seconds"] = 59
        with self.assertRaisesRegex(ScenePlanError, "expected 60s"):
            validate_scene_plan(plan)

    def test_rejects_unknown_language(self):
        plan = valid_plan()
        plan["languages"] = ["bn", "xx"]
        with self.assertRaisesRegex(ScenePlanError, "unsupported language"):
            validate_scene_plan(plan)

    def test_rejects_boolean_timestamps(self):
        plan = valid_plan()
        plan["scenes"][0]["start_seconds"] = False
        with self.assertRaisesRegex(ScenePlanError, "must be integers"):
            validate_scene_plan(plan)


if __name__ == "__main__":
    unittest.main()
