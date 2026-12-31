# Kumaoni (Soryali & Almoriya) Open Evaluation Rubric & Sample Benchmark

**Maintainer:** Pankaj Bhatt · [Bugyal.in](https://bugyal.in) *(Independent Open-Research Initiative)*  
**License:** `CC-BY-4.0` (rubric, documentation & sample benchmark) · `MIT` (`scripts/score_sample.py`)  
**Languages:** Kumaoni (`kfy` — **Soryali / Eastern** & **Almoriya / Central**), with Hindi (`hi`) & English (`en`) rubric documentation.

---

## Why This Exists

General-purpose multilingual models frequently produce **Hindi-inflected hybrids** or drift into **Nepali, Maithili, or Bhojpuri** when asked to speak Himalayan languages like Kumaoni. As Uttarakhand expands public voice-collection efforts (including the state’s **Bhasha AI** portal and the **BHASHINI Bhashadaan** campaign), **collecting raw audio is only half the work** — communities and researchers also need clear, native-speaker-grounded **evaluation rubrics** that measure *dialect authenticity*.

This repository provides a **lightweight, public-safe evaluation kit**:
1. **[`EVALUATION_RUBRIC.md`](EVALUATION_RUBRIC.md):** Complete Soryali & Almoriya linguistic rubric, forbidden calque/drift taxonomy, authentic ablative-comparative `है/हैं` exception, pro-drop (OPR) guardrail, and a 0–2 human-rater scoring sheet for native speakers reviewing crowdsourced data or AI outputs.
2. **[`data/sample_benchmark_25.jsonl`](data/sample_benchmark_25.jsonl) & [`.csv`](data/sample_benchmark_25.csv):** A **25-item curated sample benchmark** (5 items × 5 dimensions, spanning Soryali & Almoriya) with canonical references, grammatical rules, and Devanagari-safe required/forbidden patterns.
3. **[`scripts/score_sample.py`](scripts/score_sample.py):** A zero-dependency Python 3 evaluator you can run immediately against any model’s outputs.
4. **[`aikosh_metadata.json`](aikosh_metadata.json):** Ready-to-use metadata & DPDP/compliance summary for **AIKosh** (`aikosh.indiaai.gov.in`) dataset publication.

> **Why only a 25-item sample?** To prevent benchmark contamination and protect ongoing research, the full Bugyal training corpus, sealed human literary test set, and complete 100-question blind evaluation suite are kept private. This 25-item sample illustrates the exact rubric and scoring format with zero overlap against our sealed test set.

---

## Benchmark Summary (Full 100-Question Blind Local Evaluation)

For context, below are results from running our full 100-question blind Kumaoni benchmark (20 questions × 5 dimensions) across five locally evaluated models:

| Model | Size | Authentic Kumaoni Accuracy | Non-Kumaoni Drift |
| :--- | :---: | :---: | :---: |
| **Bugyal** *(compact fine-tuned model)* | **7.2 GB** | **94% (94/100)**\* | **0%** |
| Gemma 4 26B-A4B | 14.0 GB | 12% (12/100) | 60% |
| Gemma 4 E4B (untuned base) | 7.2 GB | 7% (7/100) | 65% |
| Qwen 3.8 27B | 15.0 GB | 2% (2/100) | 74% |
| Sarvam 30B MXFP4 | 18.0 GB | 0% (0/100) | 89% |

*\*Conservative manual-review score reported across [bugyal.in](https://bugyal.in/#benchmarks). Built with Gemma.*

---

## Five Evaluation Dimensions (`5 × 5 = 25` Sample Items)

| Dimension | Items | Focus |
| :--- | :---: | :--- |
| `grammar` | 5 | Split-ergativity (`ले`/`लै`), negative prohibitives (`झन`), converbs (`-बेर`), copulas (`छूँ`/`छै`/`छ`) |
| `vocabulary` | 5 | Native mountain flora, cuisine, hydrology (`गाड़`/`गधेर`), tools (`दथुड़`), and architecture (`तिबारी`) |
| `sentence_formation` | 5 | Correlatives, clause chaining, discourse particles (`बल`, `पै`), natural pro-drop |
| `cultural_knowledge` | 5 | Uttarakhand temples, history, geography, ecology, and folk traditions in pure Kumaoni |
| `translation` | 5 | Hindi/Almoriya → Soryali/Almoriya faithful translation without Hindi-calque leakage |

---

## Quickstart: Score Any Model’s Outputs

Requires only Python 3.9+ (no external packages):

```bash
# Test against the bundled example predictions
python3 scripts/score_sample.py \
  --benchmark data/sample_benchmark_25.jsonl \
  --predictions scripts/example_predictions.jsonl
```

Prediction JSONL format (one JSON object per line):
```json
{"id": "KUM-S25-GRAM-01", "response": "तू के करछै?"}
```

---

## Contributing & Contact

Native **Kumaoni** (Soryali, Almoriya, Danpuriya, Johari) and **Garhwali** speakers, linguists, and researchers are warmly invited to suggest rubric refinements, flag regional variants, or contribute additional community items via GitHub issues/PRs.

- **Web & Live Overview:** https://bugyal.in
- **AIKosh (IndiaAI):** https://aikosh.indiaai.gov.in/web/datasets/details/kumaoni_soryali_almoriya_eval_rubric_and_sample_benchmark.html
- **GitHub:** https://github.com/pank-bhatt/Bugyal
- **LinkedIn:** https://www.linkedin.com/in/pankbhatt
- **Email:** `pankajbhatt88@gmail.com`

---

## Citation

See [`CITATION.cff`](CITATION.cff) or use:

```bibtex
@misc{bhatt2026kumaonieval,
  author       = {Bhatt, Pankaj},
  title        = {Kumaoni (Soryali \& Almoriya) Open Evaluation Rubric and Sample Benchmark},
  year         = {2026},
  howpublished = {Bugyal.in Open-Research Initiative},
  url          = {https://bugyal.in},
  note         = {v1.0, CC-BY-4.0}
}
```
