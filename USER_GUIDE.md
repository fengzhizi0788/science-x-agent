# Personal Bilingual Science X Agent — User Guide

## 1. Project overview and objectives

This project explains mathematics, physics, astronomy, biology, medicine, cancer research, artificial intelligence, and major scientific breakthroughs to general readers.

For each topic it produces:

- An English article of approximately 900–1,100 words.
- A standalone Simplified Chinese article of approximately 1,500–2,000 Chinese characters.
- A short English promotional X post within the conservative weighted 280-character limit.
- A short Simplified Chinese promotional X post within the same limit.
- References, reviewer findings, revision history, and a human-approval packet.

The article targets are flexible reading-time guidance for your approximately five-minute articles. Because you have X membership, article length is not a publication blocker. Clarity comes first. The 280-character limit applies only to promotional posts, never to the main articles. Nothing is published without explicit approval of the exact text, target account, and format.

## 2. Complete agent architecture

```mermaid
flowchart TD
    U[User topic and constraints] --> M[Main Codex coordinator]
    M --> R[Research Agent]
    R --> W[Writer Agent]
    W --> C[Critic Agent]
    C --> SR[Scientific Reviewer]
    C --> ER[Example Reviewer]
    C --> PR[Public Reader]
    C --> XE[X Editor]
    C --> NV[Natural Voice Reviewer]
    SR --> MR[Meta Reviewer]
    ER --> MR
    PR --> MR
    XE --> MR
    NV --> MR
    MR --> W
    W --> G[Deterministic workflow gate]
    G --> H[Human approval]
    H --> P[Publishing Agent]
    P --> X[Article, long post, thread, or promo]
```

## 3. Agent responsibilities and communication

| Agent | Purpose | Configuration | Input | Output | Skills | Invoked by | Receives output |
|---|---|---|---|---|---|---|---|
| Research Agent | Find original/first-party evidence | `agents/research-agent.md` | Topic brief | Source ledger | `science-x-agent` | Main | Writer, reviewers |
| Writer Agent | Write two articles and two promotions | `agents/writer-agent.md` | Research, style, constraints | Draft artifact | `science-x-agent`, `science-x-article` | Main | Critic, Meta |
| Critic Agent | Coordinate independent reviews | `agents/critic-agent.md` | Draft and sources | Review packet | `science-x-review` | Main | Meta |
| Scientific Reviewer | Check claims, evidence, dates, uncertainty | `agents/scientific-reviewer.md` | Draft and sources | Accuracy review | `science-x-review` | Critic/native subagent | Critic, Meta |
| Example Reviewer | Check analogies and examples | `agents/example-reviewer.md` | Draft | Example review | `science-x-review` | Critic/native subagent | Critic, Meta |
| Public Reader | Check non-specialist accessibility | `agents/public-reader.md` | Draft | Readability review | `science-x-review` | Critic/native subagent | Critic, Meta |
| X Editor | Check long-form structure and promo limits | `agents/x-editor.md` | Draft and limits | Editing review | `science-x-review` | Critic/native subagent | Critic, Meta |
| Natural Voice Reviewer | Remove generic/formulaic writing | `agents/natural-voice-reviewer.md` | Draft and optional style files | Voice review | `science-x-review` | Critic/native subagent | Critic, Meta |
| Meta Reviewer | Integrate required/optional changes | `agents/meta-reviewer.md` | All reviews | Revision instructions | `science-x-review` | Critic/main | Writer, gate |
| Publishing Agent | Prepare exact approved format | `agents/publishing-agent.md` | Approved artifact | Link or manual packet | `science-x-publish` | Main after approval | User |

Personal writing samples are optional. Missing samples do not block publication. Each reviewer receives the same draft and source ledger and returns `pass`, `revise`, or `block` without silently rewriting.

## 4. Nested Chat architecture

```mermaid
sequenceDiagram
    participant Main as Main Codex session
    participant Critic as Critic coordinator
    participant S as Scientific subagent
    participant E as Example subagent
    participant R as Public Reader subagent
    participant X as X Editor subagent
    participant N as Natural Voice subagent
    participant Meta as Meta Reviewer
    Main->>Critic: Draft + sources
    Critic->>S: Independent accuracy review
    Critic->>E: Independent example review
    Critic->>R: Independent reader review
    Critic->>X: Independent format review
    Critic->>N: Independent natural-voice review
    S-->>Critic: Result
    E-->>Critic: Result
    R-->>Critic: Result
    X-->>Critic: Result
    N-->>Critic: Result
    Critic->>Meta: Complete review packet
    Meta-->>Main: Required and optional changes
```

Real native execution requires `--subagents` and explicit delegation. This was verified in the current installation: five separate native reviewer subagents ran for the test, each with a distinct ID and independent result. Files in `reviews/` are artifacts; they do not, by themselves, prove native execution. `agents/` contains prompts, not an automatically executed registry.

## 5. Sequential, reflection, and revision workflow

```mermaid
flowchart LR
    A[Topic] --> B[Research + sources]
    B --> C[Two articles]
    C --> D[Two promo posts]
    D --> E[Independent reviews]
    E --> F[Meta review]
    F --> G{Revision needed?}
    G -- Round 1 or 2 --> C
    G -- No --> H[Deterministic gate]
    H --> I[Human approval]
    I --> J[Manual publication packet]
```

```mermaid
flowchart TD
    W1[Writer draft] --> R1[Specialist review packet]
    R1 --> M1[Meta: mandatory vs optional]
    M1 --> W2[Writer revision]
    W2 --> R2[Second review if needed]
    R2 --> M2[Final meta decision]
    M2 -->|pass| A[Approval packet]
    M2 -->|block or third round| S[Stop and ask user]
```

Maximum revisions: two. Material scientific errors, weak source records, meaning divergence, and failed approvals block the gate.

## 6. Human-in-the-loop approval

Before approval, display exact articles, promotional posts, references, reviewer results, unresolved concerns, word/character counts, estimated reading times, target account, and proposed X format. Approval applies only to the exact text, account, and format shown. Any later edit requires renewed approval. Records preserve exact text and SHA-256 hashes, and duplicate checks use `published_posts/`.

## 7. Available skills and agent-to-skill mapping

| Skill | Responsibility | Main agents |
|---|---|---|
| `skills/science-x-agent/SKILL.md` | End-to-end research, writing, review, approval | Research, Writer, Critic |
| `skills/science-x-article/SKILL.md` | Five-minute article structure and targets | Writer, X Editor |
| `skills/science-x-review/SKILL.md` | Specialist reviews and blocking rules | All reviewers, Meta |
| `skills/science-x-publish/SKILL.md` | Format selection and manual packets | Publishing |

```mermaid
flowchart LR
    A[science-x-agent] --> R[Research]
    A --> W[Writer]
    B[science-x-article] --> W
    B --> XE[X Editor]
    C[science-x-review] --> SR[Scientific]
    C --> ER[Example]
    C --> PR[Public Reader]
    C --> NV[Natural Voice]
    C --> MR[Meta]
    D[science-x-publish] --> P[Publishing]
```

## 8. Complete project directory structure

```text
AGENTS.md
USER_GUIDE.md
agents/                  Role prompts
skills/                  Reusable skills, references, and scripts
personal_style/          Optional writing samples and preferences
topics/                  Topic briefs
sources/                 Source ledgers and notes
drafts/                  Initial, revised, and final artifacts
reviews/                 Specialist and meta reviews
approved_posts/          Immutable approval snapshots
published_posts/         Publication records and duplicate history
history/                 Workflow and revision history
tests/                   No-publication test topics and results
```

## 9. Quick start

```bash
codex -C /Users/zzhou2/AI_Research/Scientific_Blog_Agent \
  --skip-git-repo-check --search --subagents
```

Use this initial prompt:

```text
Read AGENTS.md, skills/science-x-agent/SKILL.md, skills/science-x-article/SKILL.md, and skills/science-x-review/SKILL.md. Use separate native subagents for Research, Scientific Review, Example Review, Public Reader, X Editor, and Natural Voice Review. Create a five-minute English and Simplified Chinese article plus a short promotional post in each language. Do not publish.
```

## 10. Submit a scientific topic

```text
Create a five-minute bilingual science article about how gravitational-wave detectors measure tiny changes in distance. Target account: @myaccount. Use original or first-party sources, include two simple analogies, explain the breakthrough and its limits, and stop before human approval or publication.
```

Or create `topics/my-topic.md` and say:

```text
Read topics/my-topic.md and run the full bilingual article workflow with separate native reviewer subagents. Do not publish.
```

## 11. Generate five-minute bilingual articles

```text
Write two independent versions: English around 900–1,100 words and Simplified Chinese around 1,500–2,000 Chinese characters. Include background, one to three meaningful examples, the discovery, why it matters, and limitations. Also produce promo_english and promo_chinese within the weighted 280-character limit. Report counts and reading-time estimates.
```

The validator reports approximate reading-time guidance using about 200 English words/minute and 300 Chinese characters/minute. These are rough estimates, not publication limits.

## 12. Review and revise articles

```text
Show the complete articles, promotional posts, source ledger, individual native-subagent reviews, Meta Review, counts, reading times, and unresolved concerns. Do not publish.
```

```text
Apply only the mandatory Meta Reviewer changes. Preserve scientific meaning in both languages, keep the articles within flexible targets, re-run all specialist reviews, and treat this as revision round 1 of at most 2.
```

Missing personal writing samples should produce a note, not a publication block.

## 13. X publication formats

Current official X guidance says standard posts are up to 280 characters. X documents longer posts for eligible paid plans, with up to 4,000 characters in iOS/Android instructions and up to 25,000 characters in desktop instructions. X Articles are limited to eligible accounts/plans and are composed from the Articles tab. Threads remain a manual series of posts. Verify the target account and current UI immediately before choosing a format.

Official references: [X How to Post](https://help.x.com/en/using-x/how-to-post), [About X Articles](https://help.x.com/en/using-x/articles), [How to create a thread](https://help.x.com/en/using-x/create-a-thread).

The agent never silently truncates an article. If eligibility is uncertain, it prepares the complete article as a manual Article packet or complete thread packet.

## 14. Approve and publish

```text
Prepare the exact human-approval packet. Show both full articles, both promotional posts, sources, individual reviewer results, unresolved concerns, word/character counts, reading times, target account, and proposed X format. Do not create a link or publish.
```

```text
I approve the exact English article, Chinese article, English promotional post, and Chinese promotional post shown above for @myaccount in the proposed format. Record the exact text, hashes, account, format, timestamp, and approval. Do not change the content.
```

For a short promotional post:

```bash
python3 skills/science-x-publish/scripts/create_compose_link.py \
  drafts/my-topic-final.json approved_posts/my-topic-approval.json \
  --language english
```

For an X Article, eligible long-form post, or thread:

```bash
python3 skills/science-x-publish/scripts/prepare_publication_packet.py \
  drafts/my-topic-final.json approved_posts/my-topic-approval.json \
  --language english --format article
```

The packet prints the complete exact text and manual steps. Open X’s Articles tab, eligible long-post composer, or thread composer; verify the account and text; then click the final Publish/Post/Post all button yourself.

## 15. Practical examples

```text
Explain a recent mathematical conjecture for a general audience. Separate a proposed proof from an accepted proof, use one numerical example, and produce the full bilingual article plus short promotional posts.
```

```text
Explain what a phase 2 cancer trial can and cannot show. Use the trial registry and original paper, distinguish preliminary evidence from clinical standard of care, and do not make medical recommendations.
```

```text
Explain why a new AI benchmark result may not equal a real-world capability breakthrough. Use the original paper and benchmark data, include one everyday analogy, and avoid hype.
```

## 16. Troubleshooting

| Problem | What to do |
|---|---|
| No native reviewers ran | Restart with `--subagents` and explicitly say “spawn separate native subagents.” |
| Project skill not found | Tell Codex to read the exact `skills/.../SKILL.md` path. Project-local skills are not globally auto-registered in CLI 0.180.0. |
| Article is shorter or longer than the five-minute guideline | Treat the count as advisory. Improve clarity and completeness; the article length itself does not block publication for your X membership. |
| Promotional post fails | Shorten only `promo_english` or `promo_chinese`; never shorten the article to fit. |
| Article compose link is blocked | Use `prepare_publication_packet.py`; the compose helper is for short promotions. |
| X Article unavailable | Verify account plan and Articles tab; use a complete long-post or thread packet without truncation. |
| Review says revise | Apply Meta instructions, increment the revision round, and rerun reviews. Stop after round 2. |
| Personal samples missing | Continue; Natural Voice Review is provisional but not a blocker. |
| Approval fails | Text, account, format, or hashes changed; create a new exact approval record. |
| Duplicate risk | Check `published_posts/` before publication and record the final ID and URL afterward. |

## 17. Add new agents and skills

To add an agent, create `agents/<name>.md`, define its input/output and blocking status, add it to Critic and Meta instructions, update the artifact gate if mandatory, and run a real `--subagents` test.

To add a skill, create `skills/<name>/SKILL.md` with YAML frontmatter, link it from `AGENTS.md` and this guide, explicitly tell Codex to read it, and run a no-publication test. Do not assume project-local auto-discovery.

## 18. Current verification record

The mRNA test produced:

- English article: 990 words; estimated reading time about 5 minutes.
- Chinese article: 1,575 Chinese characters; estimated reading time about 5 minutes.
- English promotional post: 260 weighted characters.
- Chinese promotional post: 136 weighted characters.
- Five specialist reviews: executed as separate native subagents with distinct IDs; all returned `revise`, with no material scientific blocker.
- Meta Review: `revise`, requiring source-ledger reconciliation and small precision/readability improvements.
- Deterministic validator: article targets and promotional limits passed; publication correctly blocked by `test_only`.
- No X Article, long post, thread, or promotional post was published.
