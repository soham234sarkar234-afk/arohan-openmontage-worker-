# Arohan Video Job Request Contract

## Purpose

This is the first integration boundary between the Arohan control surface and a future OpenMontage agent host. It validates the founder's requested topic, language variants, aspect ratio, and duration and serializes a versioned JSON manifest.

It is intentionally **not** a renderer or an AI agent. The manifest records execution.state=not_started and agent_runtime=not_configured; it must never be presented as a completed video job.

## Current supported request shape

- Languages: Bengali (bn), Hindi (hi), English (en).
- Short: 30–60 seconds, 9:16.
- Long: 180–600 seconds, 16:9.
- Initial acceptance target: 180 seconds, Bengali + Hindi.
- Topic: 1–500 characters.
- Founder approval is required to create the intake manifest.

## Run locally

    python -m unittest discover -s tests -v
    python -m worker.job_request --topic "A topic to research" --languages "bn,hi" --format long --duration-seconds 180 --approval-confirmed --output artifacts/job-request.json

No API key, external provider, paid service, or background process is used.

## Security and approval boundary

The approval recorded here authorizes **intake only**. It does not authorize paid provider calls, publication, sharing, or use of a provider with a quota/credit cost. Those require separate explicit approval at the actual execution boundary. A future public API must authenticate the founder, enforce ownership of every job, and never accept arbitrary unauthenticated workflow dispatches.

## Next integration requirements

1. Connect this manifest to authenticated Arohan OS job storage.
2. Implement a real agent host that follows upstream AGENT_GUIDE.md, selects a pipeline, reads stage skills, performs preflight, checkpoints, and pauses at approval gates.
3. Discover the user's available free/local providers before promising a render.
4. Persist artifacts outside the ephemeral GitHub Actions runner.
5. Render, run ffprobe, and verify playable MP4 outputs for both languages.
