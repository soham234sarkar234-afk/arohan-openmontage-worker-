# Arohan OpenMontage Agent Runtime

This repository uses Google's Gemini CLI as the **agent runtime** for the actual OpenMontage project. OpenMontage remains the production system and source of truth; this file only defines the Arohan deployment boundary.

## Mandatory reading

Before planning any video, read these files from the checked-out `OpenMontage/` directory:

1. `OpenMontage/AGENT_GUIDE.md`
2. `OpenMontage/PROJECT_CONTEXT.md`
3. `OpenMontage/pipeline_defs/animated-explainer.yaml`
4. `OpenMontage/skills/pipelines/explainer/research-director.md`
5. `OpenMontage/skills/pipelines/explainer/proposal-director.md`
6. The referenced schemas and meta skills required by those directors.

Follow the upstream guide, not an improvised Arohan replacement. In particular, use its pipeline, tool registry, stage skills, artifact schemas, cost tracker, reviewer and checkpoint protocol.

## Current execution boundary: proposal-only

The GitHub Actions workflow currently authorizes only:
- OpenMontage dependency installation and tool preflight;
- topic research;
- creation of a research brief and production proposal;
- reporting available tools, provider status, render engines and honest cost estimates.

It does **not** authorize image/audio/video generation, paid provider calls, rendering, publishing, outbound messages, or deployment. Stop at the proposal approval checkpoint. Never treat workflow dispatch or the existence of a Gemini API key as approval to generate media or spend money.

Do not claim an MP4 exists unless a real output file was rendered and passed the upstream validation/ffprobe checks.

## User requirements

- Target: Bengali and Hindi variants from one topic.
- First acceptance target: 180 seconds, 1920x1080, 1080p long-form.
- Also support 30–60 second vertical Shorts later.
- Target spend: ₹0. Do not promise unlimited free use. Report every unavailable provider and any quota/cost uncertainty.
- Prefer local/offline tools where the upstream registry confirms they work.
- Do not silently substitute a still-image slideshow for requested motion/video.
- Do not publish or share anything without separate explicit approval.

## Output contract

Write a concise Markdown proposal with:
1. research summary and source URLs;
2. three genuinely different concept options grounded in research;
3. tool preflight summary copied from actual registry output;
4. Bengali/Hindi localization approach;
5. proposed runtime and composition mode, with alternatives if available;
6. itemized costs and explicit unknowns;
7. a clear list of blockers and what must be approved next.

The proposal must state that no media assets or MP4 were generated in this run.
