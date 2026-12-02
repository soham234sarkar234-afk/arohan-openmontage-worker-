# Arohan OpenMontage Worker

On-demand runtime validation and approved video-job intake foundation for Arohan OS.

> Status: this repository does not yet execute a complete agent-driven OpenMontage production. A GitHub Actions runner is ephemeral compute, not an always-on server.

## Current capability

- Manual-only runtime workflow; no cron, idle polling, or persistent process.
- Checks out the actual upstream OpenMontage repository.
- Installs documented Python, Node.js, FFmpeg, and Make dependencies.
- Runs the upstream contract tests and provider preflight.
- Runs standard-library tests for Arohan's versioned video-job request contract.
- Validates topic, languages (Bengali/Hindi/English), format, duration, and explicit founder approval for intake.
- Produces a request manifest that clearly remains not_started until a real agent host exists.

## Not implemented yet

- Topic-to-MP4 production.
- Arohan OS authentication, persistent job API, or approval queue.
- Autonomous agent/orchestrator execution.
- Permanent video storage.
- Free unlimited AI media generation.

OpenMontage's AGENT_GUIDE.md requires an AI coding agent to select pipelines, read stage skills, discover tools, run checkpoints, and obtain human approvals. Installing dependencies and validating a request manifest are not equivalent to running that agent.

## Validate the runtime

1. Open Actions in this repository.
2. Select OpenMontage Runtime Check.
3. Choose Run workflow on main.
4. Manually dispatch the run; this consumes runner time.
5. Inspect the summary and logs.

There is no scheduled workflow. No runner is allocated while no workflow is running.

## Job request contract

See docs/JOB_REQUEST_CONTRACT.md. It can validate the first 3-minute Bengali + Hindi request without any API key or paid dependency. Its approval scope is intake only, not provider spending, publishing, or sharing.

## Cost and security

GitHub Actions is subject to plan quotas, included minutes, storage and usage policies. Never put API keys or private job payloads in this public repository. The workflow uses no AI API keys. OpenMontage is AGPL-3.0; review obligations before redistributing modified copies or offering a modified network service.

Upstream: https://github.com/OpenMontageInc/OpenMontage
