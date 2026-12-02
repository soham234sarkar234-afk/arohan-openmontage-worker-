import unittest

from worker.openmontage_adapter import scene_plan_to_props
from worker.scene_plan import ScenePlanError


def valid_plan():
    return {
        "schema_version": 1,
        "title": "আকাশের গল্প",
        "duration_seconds": 60,
        "languages": ["bn", "hi"],
        "scenes": [
            {
                "start_seconds": 0,
                "end_seconds": 30,
                "visual_description": "An illustrated night sky.",
                "narration": {"bn": "তারারা রাতের আকাশে জ্বলে।", "hi": "रात के आकाश में तारे चमकते हैं।"},
                "on_screen_text": {"bn": "তারার জগৎ", "hi": "तारों की दुनिया"},
            },
            {
                "start_seconds": 30,
                "end_seconds": 60,
                "visual_description": "A simple star map.",
                "narration": {"bn": "মানুষ বহুদিন ধরে তারা পর্যবেক্ষণ করেছে।", "hi": "मनुष्य लंबे समय से तारों का निरीक्षण करता आया है।"},
                "on_screen_text": {"bn": "আকাশ পর্যবেক্ষণ", "hi": "आकाश का निरीक्षण"},
            },
        ],
    }


class OpenMontageAdapterTests(unittest.TestCase):
    def test_uses_english_visual_text_and_keeps_bengali_voiceover_script(self):
        props = scene_plan_to_props(valid_plan(), "bn")
        self.assertEqual(len(props["cuts"]), 2)
        self.assertEqual(props["cuts"][0]["type"], "text_card")
        self.assertEqual(props["cuts"][0]["text"], "An illustrated night sky.")
        self.assertEqual(props["cuts"][0]["subtitle"], "")
        self.assertEqual(props["metadata"]["voiceover_script"][0]["text"], "তারারা রাতের আকাশে জ্বলে।")
        self.assertEqual(props["cuts"][1]["out_seconds"], 60)
        self.assertEqual(props["metadata"]["language"], "bn")

    def test_uses_english_visual_text_and_keeps_hindi_voiceover_script(self):
        props = scene_plan_to_props(valid_plan(), "hi")
        self.assertEqual(props["cuts"][0]["text"], "An illustrated night sky.")
        self.assertEqual(props["cuts"][0]["subtitle"], "")
        self.assertEqual(props["metadata"]["voiceover_script"][0]["text"], "रात के आकाश में तारे चमकते हैं।")

    def test_rejects_language_not_in_plan(self):
        with self.assertRaises(ValueError):
            scene_plan_to_props(valid_plan(), "en")

    def test_rejects_invalid_plan(self):
        plan = valid_plan()
        plan["scenes"][1]["start_seconds"] = 31
        with self.assertRaises(ScenePlanError):
            scene_plan_to_props(plan, "bn")


if __name__ == "__main__":
    unittest.main()
