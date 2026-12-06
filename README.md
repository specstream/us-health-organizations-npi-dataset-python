# US Healthcare Organizations NPI 2026 Python Toolkit

Zero dependency Python lookup CLI for 5,000 US CMS NPPES Type 2 healthcare organizations (CC BY 4.0 data, MIT code). Full catalog at specstream.ai/data/new-health-providers.

Updated December 6, 2026. Published by [SpecStream](https://specstream.ai), the live web data engine.

## Quick start

```bash
python3 lookup.py --query "Health" --limit 5
python3 lookup.py --remote --query "Health" --limit 10 --json
```

## Schema (17 columns)

`NPI issued`, `NPI`, `Type`, `Name`, `Credential`, `Specialty`, `Specialty group`, `Taxonomy code`, `Other name`, `Parent organization`, `Practice address`, `City`, `State`, `ZIP`, `Sole proprietor`, `Last updated in NPPES`, `Source`

All open sample rows pass strict zero PII validation (0 email addresses, 0 phone numbers).

## Cross platform mirrors

* **Full live directory:** [https://specstream.ai/data/new-health-providers](https://specstream.ai/data/new-health-providers)
* **Hugging Face (5,000 rows, CC BY 4.0):** [huggingface.co/datasets/SpecStreamAI/us-health-organizations-npi-2026](https://huggingface.co/datasets/SpecStreamAI/us-health-organizations-npi-2026)
* **Kaggle (5,000 rows, CC BY 4.0):** [kaggle.com/datasets/specstream/us-health-organizations-npi-2026](https://www.kaggle.com/datasets/specstream/us-health-organizations-npi-2026)
* **Live Search and Extract API ($2 free credit, no card):** [specstream.ai/signup](https://specstream.ai/signup)
