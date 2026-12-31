# Kumaoni (Soryali & Almoriya) Linguistic Evaluation Rubric — v1.0

**Purpose:** A practical, dialect-faithful quality rubric for evaluating **crowdsourced speech transcripts, translations, and AI outputs** in Kumaoni (`kfy`), specifically distinguishing **Soryali (Eastern / Pithoragarh)** and **Almoriya (Central / Almora)** from Standard Hindi calques and neighboring-language drift.

> **Guiding Principle:** A response that looks “Devanagari and polite” is *not* automatically Kumaoni. Evaluation must verify **morphosyntax, dialect consistency, native lexicon, and cultural accuracy** — not merely surface script.

---

## 1. Dialect Feature Matrix (Soryali vs. Almoriya vs. Forbidden Hindi)

| Linguistic Feature | Soryali (`SORYALI` — Pithoragarh / Sor Valley) | Almoriya (`ALMORA` — Central Kumaoni) | Forbidden Standard Hindi / Drift |
| :--- | :--- | :--- | :--- |
| **1st Person Sg Copula** | `छूँ` / `छू` *(never `छो`)* | `छू` | `हूँ` |
| **2nd Person Intimate / Polite** | `छै` (2sg), `छौ` / `छ्या` (polite) | `छै` (2sg), `छौ` (polite) | `हैं`, `हो` |
| **3rd Person Sg Copula** | `छ` *(unrounded)* | `छ` *(written)* / `छु` *(colloquial)* | `है` *(except comparative below)* |
| **3rd Person Pl Copula** | `छन` *(no halant)* | `छन` *(`छिन` also attested)* | `हैं` *(except comparative below)* |
| **Past Auxiliaries** | `थ्यो` (m.sg), `थ्या` (pl), `थी` / `छी` (f./inan.); fused `ग्योछ`/`गेछ`/`आयान` | `छ्यो` (m), `छ्या` (pl), `छी` (f) | `था`, `थे`, Hindi `गई/रही थी`, Nepali `थियो`/`कर्यो` |
| **Negative Existential** | `ना थिन्` (pres) / `न थी` (past) | `नि छ` / `नि छी` | `नहीं है` / `नहीं थी` |
| **Converb Suffix** | `-बेर` / `-इबेर` | `-बेर` / `-इबेर` | `कर`, `के बाद` |
| **Dative / Directional** | `खिन` / `लिजी` *(or implicit)* | `कणी` / `लिजी` / `खिन` | `को`, `के लिए` |
| **Ablative (“from”)** | `बटि` *(`बटे`/`बठे` spoken)* | `बटि` | `से` |
| **Locative (“in/at”)** | `मा` / `मँ` | `मा` | `में` |
| **Ergative Marker** | `लै` / `ले` (`उले`, `उनौंले`) | `ले` (`उले`, `उनौंले`) | `ने` |
| **Negative Imperative** | `झन` | `झन` | `मत` |
| **Oblique Plural** | `-न` (`राजान`, `नदीन`, `मन्दिरन`) | `-न` (`राजान`, `नदीन`, `हजारन`) | Hindi `-ओं` (`राजाओं`, `नदियों`, `बच्चों`) |
| **Additive Particle (“also”)** | `लै` | `लै` | `भी` *(in Kumaoni prose)* |
| **Key Native Lexicon** | `घाम` (sun), `रात्नी` (morning), `ब्याल बखत` (evening), `लाकड़` (wood), `स्योंड़ो` (narrow), `बाकर`/`बाकरी` (goat), `भकारी` (granary), `बाज्यू` (father), `बूबू` (grandfather) | `घाम` (sun), `ब्याण` (morning), `साँझ` (evening), `लाकड़` (wood), `बाकर`/`बाकरी` (goat), `भकारी` (granary), `बाज्यू` (father), `बूबू` (grandfather) | `धूप` (when unidiomatic), `काठ`/`लकड़ी`, Nepali `बाख्र*`, `छिमेकी`, `सुत जा`, `तैंरो` |

### Critical False-Positive Exception: Ablative-Comparative `है` / `हैं`
In authentic Kumaoni, `है` or `हैं` following a noun serves as an **ablative-comparative postposition** meaning *“than”*:
- ✅ **Valid Kumaoni:** `राम श्याम हैं जेठ छ।` (*“Ram is older than Shyam.”*)
- ❌ **Hindi Leakage:** `यह शहर बहुत सुंदर है।` (*Standard Hindi copula at clause end.*)

Evaluators must **never** apply context-free regex bans on `है`/`हैं` without first exempting comparative constructions (`<noun> है/हैं <comparative adjective>`).

---

## 2. Automated Quality Gates (Zero-Drift Checklist)

A candidate output **passes** automated gating only if **all** of the following hold:

1. **Unicode NFC Normalization:** Normalize all text to `NFC` before checking patterns so combining Devanagari matras and chandrabindus match deterministically.
2. **Devanagari-Safe Word Boundaries:** **Never use Python `\b`** around Devanagari words (it splits vowel signs/matras). Always use whitespace/punctuation lookarounds:
   ```python
   LB = r"(?:^|(?<=[\s(\[\"'‘,;।\.!\?—–\-]))"
   RB = r"(?=$|[\s)\]\"'’,;।\.!\?—–\-])"
   ```
3. **Zero Standard Hindi Leakage (`hindi_leak == false`):** No forbidden Standard Hindi copulas (`हूँ`, `था`, `थी` in Almoriya, `थे`, `है`/`हैं` non-comparative), postpositions (`में`, `ने`, `मत`, `से`), pronouns (`मैंने`, `उसने`, `तुम्हारे`, `मेरा`), or Hindi verb stems (`करता`, `जाता`, `रहा`, `सकता`, `चाहिए`).
4. **Zero Cross-Language Drift (`other_lang_drift == false`):** No drift into:
   - **Nepali:** `भनेको`, `छैन`, `छैनन्`, `मलाई`, `तपाईं`, `गर्छ`, `गर्न`, `थियो`, `भनिन्छ`, `गरिन्छ`, `पनि`, `अनि`
   - **Maithili / Bhojpuri:** `अछि`, `एकटा`, `लेल`, `कयल`, `जायत`, `एतय`, `हई`, `बाटे`, `नइ`
   - **Punjabi / Dogri / Rajasthani / Marathi:** `जेह्‌ड़ा`, `कीता`, `आखेआ`, `सूं`
   - **Unrequested English Meta-Commentary:** e.g., `(Note: ...)` or explanations in English when prompted in Kumaoni.
5. **Pro-Drop Discipline (`OPR ≤ 0.22`):** Natural Kumaoni drops redundant overt pronouns (`मी`, `तुम`, `उ`) whenever verb inflection makes the subject clear. *Overt Pronoun Rate* = `(overt pronoun tokens) / (total words)`. Target native range: `0.10–0.20` (short 1–5 word sentences exempted).
6. **Oral Discourse Particles (Stylistic Target):** Conversational prose naturally uses `बल` (hearsay/reported speech), `पै` (contrastive emphasis), `होय`, `त`, `धैं`.
7. **Zero Thought-Channel Leaks / Refusals / Repetition Loops:** Reject `<think>`, `</think>`, `<|channel>thought`, ungrounded refusals, or repeated n-gram loops.

---

## 3. Human-Rater Scoring Sheet (0–2 Scale for Native Reviewers)

Recommended when native Kumaoni speakers audit crowdsourced voice transcripts, translations, or model replies:

| Score | Label | Criteria |
| :---: | :--- | :--- |
| **2** | **Authentic & Natural** | Sounds like a fluent elder or native speaker from the target region (Soryali or Almoriya). Correct grammar, native vocabulary, accurate meaning/fact, zero Hindi or Nepali drift. |
| **1** | **Understandable but Flawed** | Meaning is mostly correct and mostly Kumaoni, but contains minor issues: stiff word-for-word phrasing, slight dialect mixing (e.g., Almoriya `कणी` inside a Soryali sentence), unnatural overt pronouns, or minor factual imprecision. |
| **0** | **Fail / Non-Kumaoni** | Contains Standard Hindi syntax with swapped endings (“chameleon Hindi”), Nepali/Maithili/Bhojpuri drift, incorrect grammar (e.g., `मत` instead of `झन`, `ने` instead of `ले`), refusal, hallucinated cultural fact, or unintelligible output. |

### Reviewer Fields (Suggested CSV Columns)
`item_id, dialect, model_or_source, score_0_to_2, hindi_drift_flag, cross_lang_drift_flag, dialect_bleed_flag, factual_ok_flag, reviewer_note`

---

## 4. Known Scope Limitations
- This v1.0 rubric covers **Soryali (Eastern)** and **Almoriya (Central)** Kumaoni; sub-dialects such as Johari, Danpuriya, Askoti, and Gangoli have additional valid phonological and lexical variants.
- Orthography in Kumaoni is not yet centrally standardized; reviewers should accept well-attested spoken variants (e.g., `छन`/`छिन`, `बटि`/`बटे`) unless testing a strict regional target.
- A companion **Garhwali** rubric is planned as a future v2.0 extension.
