# Arohan OpenMontage Worker

On-demand runtime validation foundation for Arohan OS.

> Status: this repository does not yet execute a complete agent-driven OpenMontage production. A GitHub Actions runner is ephemeral compute, not an always-on server.

## Current capability

- Manual-only workflow; no cron, idle polling, or persistent process.
- Checks out the actual upstream OpenMontage repository.
- Installs documented Python, Node.js, FFmpeg, and Make dependencies.
- Runs upstream contract tests and provider preflight.
- Records the upstream commit and toolchain versions.

## Not implemented yet

- Topic-to-MP4 production.
- Arohan OS authentication, job API, or approval queue.
- Autonomous agent/orchestrator execution.
- Permanent video storage.
- Free unlimited AI media generation.

OpenMontage's AGENT_GUIDE.md requires an AI coding agent to select pipelines, read stage skills, discover tools, run checkpoints, and obtain human approvals. Installing dependencies alone is not equivalent to running that agent.

## Run the runtime check

1. Open Actions in this repository.
2. Select OpenMontage Runtime Check.
3. Choose Run workflow on main.
4. Manually dispatch the run; this is the founder's approval to consume runner time.
5. Inspect the summary and logs.

There is no scheduled workflow. No runner is allocated while no workflow is running.

## Upstream requirements

- Python 3.10+
- Node.js patched 22.x / 24.x / 26.x (upstream currently selects 22.23.4)
- FFmpeg and Make
- Upstream make setup installs Python dependencies, Remotion npm dependencies, optional Piper TTS, and warms HyperFrames.

## Cost and security

GitHub Actions is subject to plan quotas, included minutes, storage and usage policies. Never put API keys or private job payloads in this public repository. The workflow uses no AI API keys. OpenMontage is AGPL-3.0; review obligations before redistributing modified copies or offering a modified network service.

Upstream: https://github.com/OpenMontageInc/OpenMontage
