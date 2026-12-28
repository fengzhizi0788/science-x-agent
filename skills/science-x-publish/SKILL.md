---
name: science-x-publish
description: Prepare explicitly approved bilingual science articles, long-form posts, threads, and short promotional posts for manual X publication while enforcing exact-version and account-level approval gates.
---

# Science X Publishing

Publishing is a separate, gated operation. The default is manual confirmation. Short promotional posts can use an X compose URL. Long articles must use a manual publication packet for an eligible X long post or X Article; otherwise prepare a thread packet. Never silently truncate.

Current official capability notes are in `references/x-capabilities.md`. Verify the user's account and current X UI before selecting a format.

## Approval gate

Before preparing a compose link, verify:

- The approval record names the exact English text, exact Chinese text, and target account.
- The approval status is `approved_english`, `approved_chinese`, or `approved_both` as applicable.
- The approved text hashes match the final text hashes.
- The account shown now matches the approved target account.
- No material text or account change occurred after approval.
- No unresolved material scientific error remains.
- The selected format is supported by the user's account.
- Long articles are complete; no truncation or hidden shortening occurred. Article length ranges are advisory for the user's X membership, not blockers.

If any check fails, request renewed approval. Never infer approval from an earlier draft. Use `scripts/create_compose_link.py` only for approved short promotional posts. Use `scripts/prepare_publication_packet.py` for long-form posts, X Articles, or threads. Read `references/approval-schema.md` when creating or inspecting approval records.

## API mode

API mode is disabled by default. Before enabling it, explain likely platform/API costs, request explicit user authorization, keep credentials outside the repository, require explicit approval for every post, check for duplicates, and save the returned post ID and URL. Never publish automatically from a draft or review artifact.
