# Quality Scorecard: Column MCP Server

Generated 2026-12-14 00:24 IST by mcp-harness against a local mock API built from the vendor's OpenAPI spec (no vendor keys used).

**Readiness: 100.0/100**  |  Tests: **101/101 passed**  |  Tools: **22** ({'read': 15, 'write': 5, 'destructive': 2})  |  Annotation coverage: **100.0%**

| Metric | Value |
|---|---|
| Spec | Column API 1.4 (openapi-3.0.3, 270 operations, sha256 `247d269bdb6b…`) |
| Avg tool definition size (est. tokens) | 272.8 |
| Largest tool definition (est. tokens) | 605 |
| All tool definitions (bytes) | 25802 |

## Score components
| Component | Points |
|---|---|
| tests_pass_rate (40) | 40.0 |
| annotation_coverage (15) | 15.0 |
| schema_compactness (15) | 15.0 |
| description_quality (10) | 10.0 |
| tool_count_in_10_25 (5) | 5 |
| packaging (15) | 15.0 |

## Tests by category
| Category | Passed | Failed |
|---|---|---|
| packaging | 14 | 0 |
| safety | 4 | 0 |
| schema | 24 | 0 |
| invoke | 44 | 0 |
| reliability | 8 | 0 |
| validation | 2 | 0 |
| auth | 2 | 0 |
| transport | 3 | 0 |

## All tests
| Result | Category | Test |
|---|---|---|
| PASS | packaging | pyproject.toml present |
| PASS | packaging | Dockerfile present |
| PASS | packaging | server.json present |
| PASS | packaging | .env.example present |
| PASS | packaging | README.md present |
| PASS | packaging | LICENSE present |
| PASS | packaging | mcpgen.lock.json present |
| PASS | packaging | server.json registry metadata valid |
| PASS | packaging | README has Claude Desktop snippet |
| PASS | packaging | README has Cursor snippet |
| PASS | packaging | README has Windsurf snippet |
| PASS | packaging | README has Docker snippet |
| PASS | packaging | Dockerfile runs non-root HTTP transport w/ healthcheck |
| PASS | packaging | .env.example lists all credential vars |
| PASS | safety | default mode exposes only read-only tools |
| PASS | safety | every default-mode tool has readOnlyHint=true |
| PASS | safety | ENABLE_WRITES exposes writes but not destructive |
| PASS | schema | all manifest tools listed in full mode |
| PASS | schema | tool names unique |
| PASS | schema | column_list_bank_accounts: name/schema/annotations/description |
| PASS | schema | column_get_bank_account: name/schema/annotations/description |
| PASS | schema | column_list_bank_account_activities: name/schema/annotations/description |
| PASS | schema | column_list_account_numbers: name/schema/annotations/description |
| PASS | schema | column_list_counterparties: name/schema/annotations/description |
| PASS | schema | column_get_counterparty: name/schema/annotations/description |
| PASS | schema | column_get_institution: name/schema/annotations/description |
| PASS | schema | column_search_transfers: name/schema/annotations/description |
| PASS | schema | column_list_ach_transfers: name/schema/annotations/description |
| PASS | schema | column_get_ach_transfer: name/schema/annotations/description |
| PASS | schema | column_list_wire_transfers: name/schema/annotations/description |
| PASS | schema | column_get_wire_transfer: name/schema/annotations/description |
| PASS | schema | column_list_entities: name/schema/annotations/description |
| PASS | schema | column_get_entity: name/schema/annotations/description |
| PASS | schema | column_list_events: name/schema/annotations/description |
| PASS | schema | column_create_counterparty: name/schema/annotations/description |
| PASS | schema | column_create_bank_account: name/schema/annotations/description |
| PASS | schema | column_create_account_number: name/schema/annotations/description |
| PASS | schema | column_create_book_transfer: name/schema/annotations/description |
| PASS | schema | column_create_ach_transfer: name/schema/annotations/description |
| PASS | schema | column_cancel_ach_transfer: name/schema/annotations/description |
| PASS | schema | column_delete_counterparty: name/schema/annotations/description |
| PASS | invoke | column_list_bank_accounts (required args) -> GET /bank-accounts |
| PASS | invoke | column_list_bank_accounts (full args) -> GET /bank-accounts |
| PASS | invoke | column_get_bank_account (required args) -> GET /bank-accounts/{bank_account_id} |
| PASS | invoke | column_get_bank_account (full args) -> GET /bank-accounts/{bank_account_id} |
| PASS | invoke | column_list_bank_account_activities (required args) -> GET /bank-accounts/{bank_account_id}/activities |
| PASS | invoke | column_list_bank_account_activities (full args) -> GET /bank-accounts/{bank_account_id}/activities |
| PASS | invoke | column_list_account_numbers (required args) -> GET /bank-accounts/{bank_account_id}/account-numbers |
| PASS | invoke | column_list_account_numbers (full args) -> GET /bank-accounts/{bank_account_id}/account-numbers |
| PASS | invoke | column_list_counterparties (required args) -> GET /counterparties |
| PASS | invoke | column_list_counterparties (full args) -> GET /counterparties |
| PASS | invoke | column_get_counterparty (required args) -> GET /counterparties/{counterparty_id} |
| PASS | invoke | column_get_counterparty (full args) -> GET /counterparties/{counterparty_id} |
| PASS | invoke | column_get_institution (required args) -> GET /institutions/{routing_number} |
| PASS | invoke | column_get_institution (full args) -> GET /institutions/{routing_number} |
| PASS | invoke | column_search_transfers (required args) -> GET /transfers |
| PASS | invoke | column_search_transfers (full args) -> GET /transfers |
| PASS | invoke | column_list_ach_transfers (required args) -> GET /transfers/ach |
| PASS | invoke | column_list_ach_transfers (full args) -> GET /transfers/ach |
| PASS | invoke | column_get_ach_transfer (required args) -> GET /transfers/ach/{ach_transfer_id} |
| PASS | invoke | column_get_ach_transfer (full args) -> GET /transfers/ach/{ach_transfer_id} |
| PASS | invoke | column_list_wire_transfers (required args) -> GET /transfers/wire |
| PASS | invoke | column_list_wire_transfers (full args) -> GET /transfers/wire |
| PASS | invoke | column_get_wire_transfer (required args) -> GET /transfers/wire/{wire_transfer_id} |
| PASS | invoke | column_get_wire_transfer (full args) -> GET /transfers/wire/{wire_transfer_id} |
| PASS | invoke | column_list_entities (required args) -> GET /entities |
| PASS | invoke | column_list_entities (full args) -> GET /entities |
| PASS | invoke | column_get_entity (required args) -> GET /entities/{entity_id} |
| PASS | invoke | column_get_entity (full args) -> GET /entities/{entity_id} |
| PASS | invoke | column_list_events (required args) -> GET /events |
| PASS | invoke | column_list_events (full args) -> GET /events |
| PASS | invoke | column_create_counterparty (required args) -> POST /counterparties |
| PASS | invoke | column_create_counterparty (full args) -> POST /counterparties |
| PASS | invoke | column_create_bank_account (required args) -> POST /bank-accounts |
| PASS | invoke | column_create_bank_account (full args) -> POST /bank-accounts |
| PASS | invoke | column_create_account_number (required args) -> POST /bank-accounts/{bank_account_id}/account-numbers |
| PASS | invoke | column_create_account_number (full args) -> POST /bank-accounts/{bank_account_id}/account-numbers |
| PASS | invoke | column_create_book_transfer (required args) -> POST /transfers/book |
| PASS | invoke | column_create_book_transfer (full args) -> POST /transfers/book |
| PASS | invoke | column_create_ach_transfer (required args) -> POST /transfers/ach |
| PASS | invoke | column_create_ach_transfer (full args) -> POST /transfers/ach |
| PASS | invoke | column_cancel_ach_transfer (required args) -> POST /transfers/ach/{ach_transfer_id}/cancel |
| PASS | invoke | column_cancel_ach_transfer (full args) -> POST /transfers/ach/{ach_transfer_id}/cancel |
| PASS | invoke | column_delete_counterparty (required args) -> DELETE /counterparties/{counterparty_id} |
| PASS | invoke | column_delete_counterparty (full args) -> DELETE /counterparties/{counterparty_id} |
| PASS | reliability | 429 then success: retried with Retry-After, succeeds |
| PASS | reliability | 503 x2 then success: exponential backoff recovers |
| PASS | reliability | persistent 500: structured upstream_error, retryable, bounded retries |
| PASS | reliability | persistent 429: structured rate_limited error with hint |
| PASS | reliability | 404: structured not_found error, no retry |
| PASS | reliability | non-idempotent write (column_create_counterparty) NOT retried on 5xx (no duplicate side effects) |
| PASS | reliability | non-idempotent write retried on 429 (request was rejected) |
| PASS | reliability | slow upstream: request timeout -> structured timeout error |
| PASS | validation | missing required args rejected locally (no upstream call) |
| PASS | validation | unknown args rejected (additionalProperties=false) |
| PASS | auth | bad credentials -> auth_error naming env vars, not retried |
| PASS | auth | missing credentials -> auth_missing before any upstream call |
| PASS | safety | write tool call refused in read-only mode (no upstream call) |
| PASS | transport | HTTP /healthz responds |
| PASS | transport | HTTP /mcp without bearer token -> 401 |
| PASS | transport | Streamable HTTP: initialize + tools/list + tools/call |
