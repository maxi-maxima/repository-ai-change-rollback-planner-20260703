# repository-ai-change-rollback-planner-20260703

Convert an AI code-change diff into a rollback plan with risk-ranked files and commands.

## Pain point
AI agents and fast-moving developer workflows create artifacts that are hard to audit with ordinary scripts. This tool focuses on one small, repeatable check that can run locally and in CI.

## Why now
Current open-source discussion is dominated by AI coding agents, MCP tool surfaces, CLI-first workflows, cost control, security, and provenance. Teams need tiny utilities that produce evidence without sending private data to a hosted service.

## Install and run
Requires Python 3.9+ and no third-party packages.

```bash
python repository_ai_change_rollback_planner.py --help
python repository_ai_change_rollback_planner.py examples/change.diff --repo-name demo-app
```

## Example
Input lives in `examples/change.diff`.

```bash
python repository_ai_change_rollback_planner.py examples/change.diff --repo-name demo-app
```

## Roadmap
- Add GitHub Action examples.
- Add richer machine-readable output.
- Add more real-world fixtures from community feedback.

## License
MIT
