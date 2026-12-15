# observability-mcp — Agent Guide

FastMCP 3.3+ control plane for fleet Grafana, Prometheus, and Loki (not a second PLG stack).

## Entry points

- `just start` — backend **12007** + Vite **12008**
- `uv run observability-mcp` → `observability_mcp.cli:main` (stdio or HTTP via `MCP_TRANSPORT=http`)

## Ports

| Service | Port |
|---|---|
| Backend (MCP HTTP) | 12007 |
| Frontend (Vite) | 12008 |
| Process `/metrics` | 12009 |
| Unified Grafana / Prometheus / Loki | 12000 / 12001 / 12002 |

## Standards

- Structured tool responses (`success`, `message`, domain fields)
- Dual transport: stdio (IDE) + composite ASGI HTTP (`/mcp`, `/api/*`, `/docs`)
- Fleet standards: [mcp-central-docs](https://github.com/sandraschi/mcp-central-docs)
- Install: mcp-central-docs/standards/AGENT_INSTALL_REFERENCE.md

## Key files

- `README.md`, `INSTALL.md`, `CHANGELOG.md`, `llms.txt`
- `docs/PRD.md`, `docs/FASTMCP_STATUS.md`
- `mcp-central-docs/monitoring/MONITORING_CURRENT_SETUP.md`

## Quick ref

```powershell
just install
just test
just serve
```


## Fleet rules: line endings and branches

- Line endings are LF only (UTF-8, no BOM); only `.bat` and `.cmd` keep CRLF. The repo's
  `.gitattributes` (`* text=auto eol=lf`) and `.editorconfig` enforce this; do not remove or
  loosen them. If a tool wrote CRLF, convert your own files back to LF before committing, and
  never commit a whole-file line-ending diff.
- One trunk: work on the default branch. Do not leave `agent/*`, feature or WIP branches behind.
  If a risky change needs isolation, use a short-lived branch or worktree, rebase it onto the
  trunk, merge it and delete it before you finish.
- Before pushing, `git fetch` and rebase onto the remote trunk. Never force-push the trunk.
- Full rules: `mcp-central-docs/templates/agent_kit/AGENTS.md` and
  `mcp-central-docs/standards/GIT_AND_GITHUB.md`.
