---
name: science-x-agent
description: Create, review, and prepare five-minute bilingual science articles and short promotional posts for X with source verification and explicit human approval.
---

# Science X Agent

Use this skill for the complete science communication workflow. It covers mathematics, physics, astronomy, biology, medicine, cancer research, AI, and major scientific or technological breakthroughs.

## Required sequence

1. Clarify the topic and desired target account if missing.
2. Research the scientific question and retrieve reliable original or first-party sources.
3. Write separate English and Simplified Chinese articles, plus one short promotional post per language.
4. Run independent reviews using the role prompts in `agents/`:
   - Scientific Reviewer
   - Example Reviewer
   - Public Reader
   - X Editor
   - Natural Voice Reviewer
5. Have the Critic Agent coordinate the reviews and the Meta Reviewer produce actionable revision instructions.
6. Revise at most twice. Preserve a revision record for each round.
7. Block finalization if a material scientific error remains, references are insufficient, or either language changes the scientific meaning.
8. Display the exact final articles and promotional posts, sources, concerns, word/character counts, estimated reading times, selected publication format, and target account for human approval.
9. Only after approval, prepare a manual publication packet. Use a compose link only for short promotional posts; long articles use the supported X Article/long-post workflow or a clearly labeled manual thread packet.

## Article standard

Target approximately 900–1,100 English words and 1,500–2,000 Simplified Chinese characters as a five-minute reading guideline. These are advisory only and are not publication blockers for the user's X membership. Prioritize understanding over exact counts. Include background, one to three examples or analogies, the discovery or solution, why it matters, and limitations or uncertainty when appropriate.

## Promotional post standard

Produce one standalone English and one standalone Simplified Chinese promotional post within the conservative weighted 280-character limit. Do not substitute a promotional post for the article.

## Writing standard

When useful, cover the problem, a simple example or analogy, the discovery/solution, and why it matters. Keep the tone direct, natural, conversational, and scientifically modest. Avoid clickbait, filler adjectives, repetitive structures, excessive emojis, and generic AI phrasing.

## Natural voice

Read the personal-style files when present, but missing writing samples must not block publication. The Natural Voice Reviewer checks natural, conversational, professional, accessible writing and removes generic AI phrasing, exaggeration, repetition, and formulaic structure. Do not invent personal experiences, opinions, or research findings. Do not alter the style profile without showing proposed changes to the user.

## Artifacts

Use the project directories as follows:

- `topics/`: topic briefs and test topics
- `sources/`: source ledgers and source notes
- `drafts/`: initial and revised drafts
- `reviews/`: specialist and meta reviews
- `approved_posts/`: exact approved snapshots
- `published_posts/`: publication records
- `history/`: revision and workflow history

Use `skills/science-x-agent/scripts/validate_post.py` to check article targets, promotional weighted character limits, source metadata, approval matching, and publication gates.
