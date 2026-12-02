# Bilingual Scene Plan Contract

## Purpose

The scene plan is the structured hand-off between a future script/agent stage and the OpenMontage composition stage. It gives every scene exact timing, visual direction, narration and on-screen text for each requested language.

The validator is deterministic. It does **not** generate scripts, translate narration, fetch media, call an AI provider, or render a video.

## Schema version 1

Top-level fields:

- `schema_version`: exactly `1`.
- `title`: 1–160 characters.
- `duration_seconds`: integer from 30 to 600.
- `languages`: non-empty subset of `bn`, `hi`, `en`.
- `scenes`: 1–40 ordered scene objects.

Each scene contains:

- `start_seconds` and `end_seconds`: integer boundaries; scenes must be contiguous, without gaps or overlaps.
- `visual_description`: 1–1000 characters.
- `narration`: non-empty narration for every selected language.
- `on_screen_text`: non-empty text for every selected language.

The final scene must end at exactly `duration_seconds`. The validator returns a normalized copy and explicitly marks execution as `not_started`.

## Example

See `tests/test_scene_plan.py` for a minimal bilingual example with a 60-second timeline.

## Run tests

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs these tests before checking out and rendering the actual OpenMontage demo.

## Next stage

A real agent must produce this schema from a user-approved topic, then pause for human review before any provider usage or media rendering. Only after approval should a separate adapter translate the scene plan into the upstream OpenMontage composition format.
