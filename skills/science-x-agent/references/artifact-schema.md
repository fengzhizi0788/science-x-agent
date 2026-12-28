# Artifact schema

The minimum final-post JSON shape is:

```json
{
  "topic": "",
  "target_account": "@example",
  "article_english": "900–1,100 word article",
  "article_chinese": "1,500–2,000 Chinese character article",
  "promo_english": "short promotional post",
  "promo_chinese": "short promotional post",
  "sources": [
    {"title": "", "url": "", "source_type": "original|first_party|secondary", "supports": ""}
  ],
  "unresolved_material_error": false,
  "approval_status": "pending",
  "approved_hashes": {"english": "", "chinese": ""}
}
```

Use the validator script to calculate article word/character counts, promotional weighted counts, and hashes. Approval records must preserve the exact article and promotional text and account shown to the user. Legacy short-post artifacts using `english` and `chinese` remain supported for historical records.
