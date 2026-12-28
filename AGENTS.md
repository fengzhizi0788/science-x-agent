# Personal Bilingual Science X Agent

This repository implements a reusable Codex workflow for producing scientifically accurate five-minute English and Simplified Chinese science articles plus short promotional posts for X.

## Operating rules

- Treat `personal_style/` as user-owned style data. Read it before drafting when it contains content.
- Treat `sources/` as verification material, not as prose to copy.
- Keep English and Chinese articles standalone and meaning-equivalent; do not mechanically translate.
- Main article length is flexible guidance for an approximately five-minute reading experience: target 900–1,100 English words and 1,500–2,000 Simplified Chinese characters. These are not publication blockers for the user's X membership. Do not apply the 280-character limit to articles.
- Generate separate short promotional posts in both languages; only promotional posts use the conservative weighted 280-character limit.
- Distinguish established evidence, preliminary findings, hypotheses, and proposed mathematical proofs.
- Use original or first-party sources whenever possible, and record URLs, titles, dates, and source type.
- Never publish without explicit approval of the exact English/Chinese text and target account shown in the approval record.
- Any text, account, or material change after approval invalidates that approval.
- Use the publication format supported by the user's account: long-form post, X Article, thread, or short promotional post. Never silently truncate an article. API publishing is disabled unless the user explicitly configures and authorizes it.
- Maximum revision rounds: two. Any unresolved material scientific error blocks publication.
- Do not invent personal experiences, opinions, research findings, or style preferences.

## Workflow

Research → Article Draft + Promotional Drafts → Independent Specialist Reviews → Meta Review → Revision (0–2 rounds) → Final Bilingual Articles + Promotional Posts → Human Approval → Manual Article/long-post/thread packet or promotional compose link.

The project-level skill is `skills/science-x-agent/SKILL.md`. Specialized instructions live in `skills/science-x-review/SKILL.md`, `skills/science-x-article/SKILL.md`, and `skills/science-x-publish/SKILL.md`. Agent role prompts live in `agents/`.

## Safe defaults

- Research and drafting may use web search, but source claims must be recorded before finalization.
- The publishing agent prepares artifacts only; it does not click X's final Post button.
- Do not store credentials, tokens, cookies, or secrets in this repository.
- Prefer standard-library scripts; do not add dependencies without a clear need.
