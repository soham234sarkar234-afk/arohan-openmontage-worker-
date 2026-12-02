"""Validate a bilingual scene plan before it is handed to OpenMontage.

This is a deterministic contract validator, not an AI scriptwriter or renderer.
"""
from __future__ import annotations

from typing import Any

SUPPORTED_LANGUAGES = {"bn", "hi", "en"}
MIN_SCENES = 1
MAX_SCENES = 40


class ScenePlanError(ValueError):
    """Raised when a scene plan cannot safely enter the render pipeline."""


def _required_text(value: Any, field: str, *, minimum: int = 1, maximum: int = 4000) -> str:
    if not isinstance(value, str):
        raise ScenePlanError(f"{field} must be text")
    cleaned = value.strip()
    if not minimum <= len(cleaned) <= maximum:
        raise ScenePlanError(f"{field} must contain {minimum}–{maximum} characters")
    if any(ord(ch) < 32 and ch not in "\\n\\t" for ch in cleaned):
        raise ScenePlanError(f"{field} contains unsupported control characters")
    return cleaned


def validate_scene_plan(plan: dict[str, Any]) -> dict[str, Any]:
    """Return a cleaned copy after validating language coverage and exact timing."""
    if not isinstance(plan, dict):
        raise ScenePlanError("scene plan must be an object")
    if plan.get("schema_version") != 1:
        raise ScenePlanError("schema_version must be 1")

    title = _required_text(plan.get("title"), "title", maximum=160)
    duration = plan.get("duration_seconds")
    if isinstance(duration, bool) or not isinstance(duration, int) or not 30 <= duration <= 600:
        raise ScenePlanError("duration_seconds must be an integer from 30 to 600")

    languages = plan.get("languages")
    if not isinstance(languages, list) or not languages:
        raise ScenePlanError("languages must be a non-empty list")
    normalized_languages = list(dict.fromkeys(
        lang.strip().lower() for lang in languages
        if isinstance(lang, str) and lang.strip()
    ))
    if len(normalized_languages) != len(languages):
        raise ScenePlanError("languages must contain non-empty language codes")
    unknown = sorted(set(normalized_languages) - SUPPORTED_LANGUAGES)
    if unknown:
        raise ScenePlanError(f"unsupported language code(s): {', '.join(unknown)}")

    scenes = plan.get("scenes")
    if not isinstance(scenes, list) or not MIN_SCENES <= len(scenes) <= MAX_SCENES:
        raise ScenePlanError(f"scenes must contain {MIN_SCENES}–{MAX_SCENES} items")

    cleaned_scenes = []
    cursor = 0
    for index, scene in enumerate(scenes, start=1):
        if not isinstance(scene, dict):
            raise ScenePlanError(f"scene {index} must be an object")
        start, end = scene.get("start_seconds"), scene.get("end_seconds")
        if (isinstance(start, bool) or not isinstance(start, int)
                or isinstance(end, bool) or not isinstance(end, int)):
            raise ScenePlanError(f"scene {index} start/end must be integers")
        if start != cursor:
            raise ScenePlanError(f"scene {index} must start at {cursor}s; got {start}s")
        if end <= start or end > duration:
            raise ScenePlanError(f"scene {index} must end after its start and within total duration")

        visual = _required_text(scene.get("visual_description"),
                                f"scene {index} visual_description", maximum=1000)
        narration = scene.get("narration")
        on_screen_text = scene.get("on_screen_text")
        if not isinstance(narration, dict) or not isinstance(on_screen_text, dict):
            raise ScenePlanError(f"scene {index} narration and on_screen_text must be objects")
        missing_narration = set(normalized_languages) - set(narration)
        missing_text = set(normalized_languages) - set(on_screen_text)
        if missing_narration or missing_text:
            raise ScenePlanError(f"scene {index} is missing language variants")
        cleaned_narration = {
            lang: _required_text(narration[lang], f"scene {index} narration.{lang}")
            for lang in normalized_languages
        }
        cleaned_text = {
            lang: _required_text(on_screen_text[lang], f"scene {index} on_screen_text.{lang}",
                                 maximum=500)
            for lang in normalized_languages
        }
        cleaned_scenes.append({
            "scene_id": index,
            "start_seconds": start,
            "end_seconds": end,
            "visual_description": visual,
            "narration": cleaned_narration,
            "on_screen_text": cleaned_text,
        })
        cursor = end

    if cursor != duration:
        raise ScenePlanError(f"scene timeline ends at {cursor}s, expected {duration}s")

    return {
        "schema_version": 1,
        "title": title,
        "duration_seconds": duration,
        "languages": normalized_languages,
        "scenes": cleaned_scenes,
        "validation": {"valid": True, "timeline_complete": True},
        "execution": {"state": "not_started", "renderer": "not_invoked"},
    }
