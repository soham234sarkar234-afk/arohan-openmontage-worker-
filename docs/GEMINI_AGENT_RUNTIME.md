# Gemini CLI Agent Runtime

## What this adds

The workflow `.github/workflows/arohan-gemini-agent.yml` launches the real Gemini CLI agent in GitHub Actions, checks out the actual `OpenMontageInc/OpenMontage` project, reads its upstream agent guide and explainer pipeline instructions, and performs a research/proposal pass.

This is the first agent-runtime integration. It is deliberately **proposal-only**. It does not claim to render a video.

## One-time setup

1. Open the worker repository's **Settings → Secrets and variables → Actions**.
2. Add a repository secret named `GEMINI_API_KEY`.
3. Create the key in Google AI Studio. Never paste the key into chat, source files, workflow inputs, or commits.
4. Open **Actions → Arohan OpenMontage Agent → Run workflow**.
5. Enter a topic, choose `bn,hi`, choose `long`, and set `180` for the first three-minute brief.

The workflow is manual only. It has read-only repository permissions, and the Gemini API key is exposed only to the agent process. The proposal artifact is retained for seven days.

## Safety and approval boundary

- Gemini CLI runs in non-interactive plan mode.
- The job performs dependency setup and tool preflight, then asks the agent for research and a proposal.
- The workflow does not enable asset-generation or publishing stages.
- A workflow run is not approval to spend money or generate media.
- Do not enable provider calls or render stages until a separate approval/resume design is implemented and tested.

## Cost and quota

The Gemini API key is subject to the current Google AI Studio/Gemini API quotas and terms. Free quotas can change and may be exhausted. This repository does not promise unlimited free inference. OpenMontage media providers may have separate costs or quotas; the proposal must report what the actual preflight reveals.

## Current limitations

This first runtime milestone does not yet provide a durable approval queue, a resumable multi-stage production session, a persistent artifact store, or a rendered MP4. Those are subsequent milestones.
