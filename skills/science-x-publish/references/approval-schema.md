# Approval record

An approval record must identify the exact final artifact and account:

```json
{
  "approval_status": "approved_both",
  "target_account": "@example",
  "artifact_id": "drafts/example-final.json",
  "article_english": "exact approved English article",
  "article_chinese": "exact approved Chinese article",
  "promo_english": "exact approved English promotional post",
  "promo_chinese": "exact approved Chinese promotional post",
  "approved_hashes": {
    "english": "sha256-of-exact-english-text",
    "chinese": "sha256-of-exact-chinese-text"
  },
  "approved_at": "2026-12-27T00:00:00Z",
  "approved_by": "user"
}
```

The compose-link helper refuses changed text, changed accounts, and partial approvals.
