# Bugyal.in (बुग्याल)

**Open-research evaluation rubrics, benchmarks, and resources for Uttarakhand’s voice-first Pahadi AI.**  
*Kumaoni (Soryali & Almoriya) Live · Garhwali Coming Next · Built with Gemma.*

🌐 **Explore live overview & benchmarks:** [bugyal.in](https://bugyal.in)  
🇮🇳 **AIKosh (IndiaAI Dataset Page):** [aikosh.indiaai.gov.in — Kumaoni Eval Rubric & Benchmark](https://aikosh.indiaai.gov.in/web/datasets/details/kumaoni_soryali_almoriya_eval_rubric_and_sample_benchmark.html)  
📬 **Private Beta & Garhwali Early Access:** Request an invite at [bugyal.in/#waitlist](https://bugyal.in/#waitlist)

---

## About Bugyal

**Bugyal.in** is an independent, non-commercial open-research initiative created by **Pankaj Bhatt** alongside his parents as Sor Valley Soryali language experts. Its mission is simple: help Uttarakhand’s Himalayan languages — starting with **Kumaoni (Soryali & Almoriya)** and expanding next to **Garhwali** — thrive naturally in the age of voice AI.

Rather than publishing only raw model scores, this repository shares **open, native-speaker-grounded evaluation tools** so researchers, community reviewers, and public initiatives (such as Uttarakhand’s **Bhasha AI** portal and **BHASHINI Bhashadaan**) can measure *dialect authenticity* consistently.

---

## What’s Inside This Repository

```text
Bugyal/
├── README.md                  ← You are here (umbrella project hub)
├── LICENSE                    ← CC-BY-4.0 (docs & benchmarks) / MIT (code)
└── kumaoni-soryali-eval/      ← Kumaoni evaluation rubric, 25-item sample & scorer
    ├── README.md
    ├── EVALUATION_RUBRIC.md   ← Soryali vs. Almoriya feature table & 0–2 rater guide
    ├── data/                  ← sample_benchmark_25.jsonl & sample_benchmark_25.csv
    ├── scripts/               ← Zero-dependency Python 3 scorer & example harness
    ├── aikosh_metadata.json   ← AIKosh dataset metadata & DPDP compliance card
    └── CITATION.cff
```

### Quickstart: Score Any Kumaoni Output in One Command

```bash
python3 kumaoni-soryali-eval/scripts/score_sample.py \
  --benchmark kumaoni-soryali-eval/data/sample_benchmark_25.jsonl \
  --predictions kumaoni-soryali-eval/scripts/example_predictions.jsonl
```

---

## Blind 100-Question Kumaoni Benchmark Summary

Evaluated locally across five balanced categories (`grammar`, `vocabulary`, `sentence_formation`, `cultural_knowledge`, `translation`):

| Model | Size | Authentic Kumaoni Accuracy | Non-Kumaoni Drift |
| :--- | :---: | :---: | :---: |
| **Bugyal** *(compact fine-tuned model)* | **7.2 GB** | **94% (94/100)**\* | **0%** |
| Gemma 4 26B-A4B | 14.0 GB | 12% (12/100) | 60% |
| Gemma 4 E4B (untuned base) | 7.2 GB | 7% (7/100) | 65% |
| Qwen 3.8 27B | 15.0 GB | 2% (2/100) | 74% |
| Sarvam 30B MXFP4 | 18.0 GB | 0% (0/100) | 89% |

*\*Conservative manual-review score reported at [bugyal.in/#benchmarks](https://bugyal.in/#benchmarks). Full training corpus and locked test sets remain private to prevent benchmark contamination.*

---

## Technical Highlights *(Built with Gemma)*

- **Tokenizer-safe adaptation:** Preserves Gemma 4’s native 262k vocabulary and all 42 Per-Layer Embedding (PLE) tables while aligning Kumaoni morphology.
- **Compact unified voice + text serving:** Runs native speech recognition and fine-tuned Kumaoni generation from a single `7.2 GB` local model on Apple Silicon (MLX).
- **Dialect-faithful evaluation:** Separates Standard Hindi calques, Nepali/Maithili/Bhojpuri drift, and authentic Kumaoni ablative-comparative `है/हैं` constructions using Devanagari-safe boundaries.

---

## Roadmap

- [x] **Kumaoni (`kfy`) — Soryali & Almoriya:** Voice-first private beta + open evaluation rubric & 25-item sample benchmark (`kumaoni-soryali-eval/`).
- [ ] **Garhwali (`gbm`):** Community-guided evaluation rubric and dataset expansion *(looking for native speakers & reviewers!)*.
- [ ] **Open technical write-ups:** Notes on low-resource adaptation, evaluation design, and unified voice serving on edge hardware.

---

## Contributing & Contact

Native **Kumaoni** (Soryali, Almoriya, Johari, Danpuriya) and **Garhwali** speakers, linguists, educators, and AI researchers are warmly invited to open an issue, submit PRs refining dialect variants, or get in touch:

- **Website:** https://bugyal.in
- **LinkedIn:** https://www.linkedin.com/in/pankbhatt
- **X:** https://x.com/_PankajBhatt
- **Email:** `pankajbhatt88@gmail.com`

---

## License

- **Rubrics, documentation, and sample benchmark data:** [CC BY 4.0](LICENSE)
- **Scoring scripts and code:** [MIT License](kumaoni-soryali-eval/scripts/LICENSE)

*Created by Pankaj Bhatt · Independent Open-Research Initiative for Uttarakhand.*
