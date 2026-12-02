"""Adapt validated bilingual scene plans to OpenMontage Remotion Explainer props.

This first adapter intentionally uses built-in text_card cuts only. It does not
fetch imagery, synthesize speech, or claim to create cinematic visuals.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from worker.scene_plan import validate_scene_plan


def scene_plan_to_props(plan: dict[str, Any], language: str) -> dict[str, Any]:
    clean = validate_scene_plan(plan)
    language = language.strip().lower()
    if language not in clean["languages"]:
        raise ValueError(f"language {language!r} is not present in this scene plan")

    cuts = []
    for scene in clean["scenes"]:
        cuts.append({
            "id": f"scene-{scene['scene_id']:02d}",
            "source": "",
            "type": "text_card",
            "in_seconds": scene["start_seconds"],
            "out_seconds": scene["end_seconds"],
            "text": scene["visual_description"],
            "subtitle": "",
            "backgroundColor": "#0B1220",
            "color": "#F8FAFC",
        })

    return {
        "theme": "flat-motion-graphics",
        "cuts": cuts,
        "overlays": [],
        "captions": [],
        "audio": {},
        "metadata": {
            "title": clean["title"],
            "language": language,
            "duration_seconds": clean["duration_seconds"],
            "source": "arohan-scene-plan-adapter",
            "media_mode": "english_on_screen_native_language_voiceover_pending",
            "voiceover_script": [
                {"scene_id": scene["scene_id"], "text": scene["narration"][language]}
                for scene in clean["scenes"]
            ],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert an Arohan scene plan to OpenMontage Remotion props.")
    parser.add_argument("input", type=Path)
    parser.add_argument("--language", choices=("bn", "hi", "en"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    plan = json.loads(args.input.read_text(encoding="utf-8"))
    props = scene_plan_to_props(plan, args.language)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(props, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Created {args.output} with {len(props['cuts'])} {args.language} text-card cuts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
