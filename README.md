# Column MCP Server

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-shipofficial-column-mcp-8df549d1/badge.svg)](https://www.tensorblock.co/mcp/servers/github-shipofficial-column-mcp-8df549d1)
[![shipofficial/column-mcp MCP server](https://glama.ai/mcp/servers/shipofficial/column-mcp/badges/score.svg)](https://glama.ai/mcp/servers/shipofficial/column-mcp)

> Unofficial demo server. Not affiliated with or endorsed by Column.

Curated [Model Context Protocol](https://modelcontextprotocol.io) server for the Column API: **22 task-level tools** (from 270 raw API operations), compact schemas, safety annotations on every tool, retries with backoff, and structured errors an agent can act on.

**Safe by default:** the server starts read-only. Set `COLUMN_ENABLE_WRITES=1` to expose write tools, and additionally `COLUMN_ENABLE_DESTRUCTIVE=1` for destructive ones.

## Tools
| Tool | Tier | What it does |
|---|---|---|
| `column_list_bank_accounts` | read | List bank accounts with balances, filtered by entity, status, type, currency or balance ra |
| `column_get_bank_account` | read | Get one bank account by id, including available, pending and locked balances and its defau |
| `column_list_bank_account_activities` | read | List ledger activity (credits, debits, holds) on one bank account within an effective-date |
| `column_list_account_numbers` | read | List the account numbers (routing and account number pairs) attached to one bank account. |
| `column_list_counterparties` | read | List counterparties (external accounts you send money to or receive from), searchable by n |
| `column_get_counterparty` | read | Get one counterparty by id, including routing number, masked account number and wire detai |
| `column_get_institution` | read | Look up a US bank by ABA routing number (name, address, supported payment rails). |
| `column_search_transfers` | read | Search transfers across every rail (ACH, wire, book, check, realtime) by account, counterp |
| `column_list_ach_transfers` | read | List ACH transfers, filtered by bank account, counterparty, status, direction (is_incoming |
| `column_get_ach_transfer` | read | Get one ACH transfer by id with its status, amounts, return info and effective date. |
| `column_list_wire_transfers` | read | List wire transfers filtered by bank account, counterparty, status or direction. |
| `column_get_wire_transfer` | read | Get one wire transfer by id with status, amount, reference numbers and counterparty. |
| `column_list_entities` | read | List legal entities (persons and businesses) with their verification status; search by nam |
| `column_get_entity` | read | Get one entity by id including verification status and associated details. |
| `column_list_events` | read | List API events (transfer created, settled, returned and so on), filterable by type or rel |
| `column_create_counterparty` | write | Save an external bank account (routing and account number) as a counterparty for later tra |
| `column_create_bank_account` | write | Open a new bank account for an entity (checking-style account with its own balance) |
| `column_create_account_number` | write | Create an additional account number on a bank account, for example to give one customer a  |
| `column_create_book_transfer` | write | Move money instantly between two Column bank accounts (sender and receiver) |
| `column_create_ach_transfer` | write | Originate an ACH credit (push) or debit (pull) between a bank account and a counterparty |
| `column_cancel_ach_transfer` | destructive | Cancel an ACH transfer that has not yet been sent to the network |
| `column_delete_counterparty` | destructive | Permanently delete a counterparty |

## Install

### Claude Desktop
Add to `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "column-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/shipofficial/column-mcp",
        "column-mcp"
      ],
      "env": {
        "COLUMN_API_KEY": "..."
      }
    }
  }
}
```

### Cursor
Add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project):
```json
{
  "mcpServers": {
    "column-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/shipofficial/column-mcp",
        "column-mcp"
      ],
      "env": {
        "COLUMN_API_KEY": "..."
      }
    }
  }
}
```

### Windsurf
Add to `~/.codeium/windsurf/mcp_config.json`:
```json
{
  "mcpServers": {
    "column-mcp": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/shipofficial/column-mcp",
        "column-mcp"
      ],
      "env": {
        "COLUMN_API_KEY": "..."
      }
    }
  }
}
```

### Remote (Streamable HTTP) / Docker
```bash
docker build -t column-mcp . && docker run -p 8000:8000 --env-file .env column-mcp
# MCP endpoint: http://localhost:8000/mcp   health: /healthz
```
Or locally: `column-mcp --transport http --port 8000`.

## Configuration
| Variable | Purpose |
|---|---|
| `COLUMN_API_KEY` | basic credential |
| `COLUMN_BASE_URL` | Override API base URL (default https://api.column.com/) |
| `COLUMN_ENABLE_WRITES` | 1 = expose write tools (default 0: read-only) |
| `COLUMN_ENABLE_DESTRUCTIVE` | 1 = also expose destructive tools (requires ENABLE_WRITES=1) |
| `COLUMN_TIMEOUT_S` | Upstream request timeout seconds (default 30) |
| `COLUMN_MAX_RETRIES` | Retries on 429/5xx with exponential backoff (default 3) |
| `COLUMN_RATE_LIMIT_RPS` | Client-side rate limit (default off) |
| `COLUMN_HTTP_BEARER_TOKEN` | HTTP mode: require this bearer token from MCP clients |
| `COLUMN_CREDENTIAL_PASSTHROUGH` | HTTP mode: 1 = read upstream creds per request from X-Upstream-<ENV-NAME> headers |

## Reliability
- Exponential backoff with jitter on 429/5xx, honoring `Retry-After`; non-idempotent writes are only retried on 429.
- Request timeouts, optional client-side rate limit, response pruning (nulls removed, long lists capped, size limit).
- Errors are returned as JSON: `{"error": {"type", "message", "status", "hint", "retryable"}}`.

## Provenance
Generated by mcpgen 0.1.0 from spec `Column API` v1.4 (sha256 `247d269bdb6b…`). See `QUALITY.md` for the latest test scorecard.

## Development and tests

```bash
pip install -e . pytest pyyaml
pytest -q tests                                   # smoke test
PYTHONPATH=. python harness/run.py --server-dir . --spec spec/openapi.yaml --out reports   # full mock-API harness + scorecard
```

The harness starts a local mock API generated from the pinned OpenAPI spec snapshot in `spec/`, drives this server over
stdio and Streamable HTTP, invokes every tool, and checks safety, schema and packaging rules. It uses no vendor keys.
`harness/`, `mcpgen/` and `monitor/specdiff.py` are the ShipOfficial toolchain (see https://github.com/shipofficial/mcpgen).
CI (`.github/workflows/ci.yml`) runs the same checks on Python 3.11-3.13.

## Glama listing

This server is listed on Glama: [shipofficial/column-mcp on Glama](https://glama.ai/mcp/servers/shipofficial/column-mcp). The listing shows the server's tools and its Glama quality score, and lets you test the server online with [MCP Inspector](https://glama.ai/mcp/inspector). The hosted remote endpoint is listed as a Glama connector: [dev.shipofficial/column](https://glama.ai/mcp/connectors/dev.shipofficial/column).

## Maintainer
Maintained by [ShipOfficial](https://shipofficial.dev) · repository: https://github.com/shipofficial/column-mcp · registry name: `dev.shipofficial/column` · hosted endpoint: `https://mcp.shipofficial.dev/column/mcp`

