"""Validate and serialize an approved Arohan video-job request.

This module deliberately does not invoke providers or render media. It creates a
safe, deterministic hand-off manifest for a future authenticated orchestrator.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

ALLOWED_LANGUAGES = {"bn", "hi", "en"}
DURATION_LIMITS = {"short": (30, 60), "long": (180, 600)}


class RequestError(ValueError):
    """Raised when a job request is invalid or lacks founder approval."""


def build_request(*, topic: str, languages: Sequence[str], video_format: str,
                  duration_seconds: int, approval_confirmed: bool) -> dict:
    topic = topic.strip()
    if not topic:
        raise RequestError("topic must not be empty")
    if len(topic) > 500:
        raise RequestError("topic must be 500 characters or fewer")
    if any(ord(ch) < 32 and ch not in "\\t" for ch in topic):
        raise RequestError("topic contains unsupported control characters")

    normalized = list(dict.fromkeys(lang.strip().lower() for lang in languages if lang.strip()))
    if not normalized:
        raise RequestError("select at least one language")
    unknown = sorted(set(normalized) - ALLOWED_LANGUAGES)
    if unknown:
        raise RequestError(f"unsupported language code(s): {', '.join(unknown)}")

    if video_format not in DURATION_LIMITS:
        raise RequestError("format must be 'short' or 'long'")
    low, high = DURATION_LIMITS[video_format]
    if not low <= duration_seconds <= high:
        raise RequestError(f"{video_format} duration must be between {low} and {high} seconds")
    if not approval_confirmed:
        raise RequestError("founder approval is required before creating a job request")

    return {
        "schema_version": 1,
        "job_type": "openmontage_video",
        "status": "approved_for_intake",
        "topic": topic,
        "languages": normalized,
        "format": video_format,
        "duration_seconds": duration_seconds,
        "aspect_ratio": "9:16" if video_format == "short" else "16:9",
        "resolution": "1080x1920" if video_format == "short" else "1920x1080",
        "pipeline": "animated-explainer",
        "approval": {
            "founder_confirmed": True,
            "scope": "request_intake_only_not_provider_spend_or_publication",
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "execution": {
            "state": "not_started",
            "agent_runtime": "not_configured",
            "rendered_files": [],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", required=True)
    parser.add_argument("--languages", required=True, help="Comma-separated: bn,hi,en")
    parser.add_argument("--format", required=True, choices=sorted(DURATION_LIMITS))
    parser.add_argument("--duration-seconds", required=True, type=int)
    parser.add_argument("--approval-confirmed", action="store_true",
                        help="Explicitly confirm founder approval for request intake")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    try:
        request = build_request(
            topic=args.topic, languages=re.split(r"[,;]", args.languages),
            video_format=args.format, duration_seconds=args.duration_seconds,
            approval_confirmed=args.approval_confirmed,
        )
    except RequestError as exc:
        parser.error(str(exc))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(request, ensure_ascii=False, indent=2) + "\\n",
                           encoding="utf-8")
    print(f"Validated request manifest: {args.output}")
    print("Intake validation only; no AI provider or renderer was run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
