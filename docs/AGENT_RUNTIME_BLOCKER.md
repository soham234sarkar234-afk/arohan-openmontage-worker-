# OpenMontage Agent Runtime: Integration Blocker

## Why the green runtime check is not production

The upstream OpenMontage project defines an instruction-driven production process. Its AGENT_GUIDE.md requires an AI coding agent to read a pipeline manifest and stage-director skills, discover tools from the registry, execute stages, checkpoint work, self-review, and obtain human approval.

The current GitHub Actions workflow proves that the upstream source can be installed, its contract tests pass, and its provider preflight command runs. It does not provide the AI coding agent that interprets and executes those instructions.

## Do not fake the missing runtime

- Do not replace the upstream agent with ad-hoc scripts that call media APIs directly.
- Do not claim that a dependency-install workflow is an OpenMontage production run.
- Do not silently choose paid providers or spend credits.
- Do not store generated assets only on the ephemeral Actions runner.
- Do not accept unauthenticated job dispatches from a public endpoint.

## Required decision before production

Choose an agent host that can genuinely operate OpenMontage's tool registry and stage skills. It must have a secure server-side credential boundary, support explicit approval checkpoints, and be triggerable on demand without keeping the user's PC running.

Until that host exists, this repository can safely validate runtime and job manifests, but cannot truthfully promise topic-to-MP4 production.
