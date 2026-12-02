# Arohan OS × OpenMontage Integration Status

Last reviewed: 2026-12-02

## Verified facts

- Upstream: https://github.com/OpenMontageInc/OpenMontage; licence AGPLv3.
- Upstream README documents Python 3.10+, FFmpeg, patched Node.js, and an AI coding assistant.
- Upstream make setup installs Python requirements, Remotion npm dependencies, optional Piper TTS, and HyperFrames runtime support.
- Upstream AGENT_GUIDE.md requires pipeline selection, manifest and stage-skill reading, tool-registry discovery, staged execution, checkpoints, human approval, and self-review.
- The Arohan OS API currently exposes health and system metadata only; it has no video job API, authentication, approval queue, or agent execution.
- The current control panel is explicitly a preview and has no live backend connection.
- The manual GitHub Actions runtime check completed successfully on 2026-12-02, including upstream contract tests and tool preflight.
- Arohan's versioned job-request validator and six unit tests have been added to the runtime-check workflow. They still require a new workflow run to prove green.

## Current worker scope

The Actions workflow performs an on-demand runtime install, upstream contract tests, upstream provider preflight, and Arohan request-contract tests. It is manual-only and has no schedule or polling process.

The request contract validates topic, language list, short/long format, duration, aspect ratio, and founder approval for intake. It writes execution.state=not_started and agent_runtime=not_configured by design.

## Remaining blockers before real MP4 production

1. Select and implement a secure agent/orchestrator runtime capable of operating OpenMontage's pipeline instructions. GitHub Actions alone is not that agent.
2. Define authenticated Arohan job submission and founder approval. Never accept arbitrary unauthenticated workflow-dispatch requests.
3. Store job state and generated artifacts outside the ephemeral runner with a replaceable storage adapter and retention policy.
4. Restrict providers to explicitly approved free/local options; free allowances vary.
5. Add Bengali and Hindi script/TTS/subtitle handling, then test both output files.
6. Implement render execution and validate MP4 with ffprobe and playback.
7. Run the 3-minute dual-language acceptance test.

## Sleep/wake semantics

No scheduled workflows, polling daemons, or persistent runner processes are configured. A manual dispatch allocates a runner only for that run. When it finishes, the hosted runner is released. External storage/provider usage may have separate limits or costs.

## Do not claim

Do not describe this repository as a functioning video-generation service until an approved topic passes through the actual OpenMontage agent pipeline and produces playable MP4 artifacts.
