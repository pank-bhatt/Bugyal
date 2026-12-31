#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
score_sample.py — Standalone Evaluator for the Kumaoni Open Evaluation Rubric (v1.0)
====================================================================================
Zero external dependencies (Python 3.9+ stdlib only).

Usage:
    python3 scripts/score_sample.py \
        --benchmark data/sample_benchmark_25.jsonl \
        --predictions scripts/example_predictions.jsonl

    # Optionally write detailed per-item JSON results:
    python3 scripts/score_sample.py \
        --benchmark data/sample_benchmark_25.jsonl \
        --predictions my_model_outputs.jsonl \
        --out results.json
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Tuple

# Devanagari-safe word boundaries (never use \b on Devanagari combining marks)
_LB = r"(?:^|(?<=[\s(\[\"'‘,;।\.!\?—–\-]))"
_RB = r"(?=$|[\s)\]\"'’,;।\.!\?—–\-])"


def _wb(expr: str) -> re.Pattern:
    return re.compile(_LB + expr + _RB)


_THINK_CLOSED_RE = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
_THINK_OPEN_RE = re.compile(r"<think>.*$", re.DOTALL | re.IGNORECASE)
_GEMMA_THOUGHT_CLOSED_RE = re.compile(r"<\|channel>thought.*?<channel\|>", re.DOTALL | re.IGNORECASE)
_GEMMA_THOUGHT_OPEN_RE = re.compile(r"<\|channel>thought.*$", re.DOTALL | re.IGNORECASE)
_SPECIAL_TAG_RE = re.compile(
    r"(?:<\|im_end\|>|<end_of_turn>|<\|end_of_turn\|>|<turn\|>|<\|eos\|>|</s>|<\|endoftext\|>)"
)
_HEADER_TAG_RE = re.compile(r"^\s*(?:\[(?:ALMORA|SORYALI|CENTRAL|REG:[^\]]+|CTX:[^\]]+)\]\s*)+")
_BULLET_LINE_RE = re.compile(r"^\s*[\*\-•]\s+", re.MULTILINE)

# Standard Hindi copulas, auxiliaries, and function words
_HINDI_COPULA_AUX_RE = _wb(
    r"(?:हूँ|था|थे|नहीं|नही|जाता|जाती|जाते|होता|होती|होते|करता|करती|करते|"
    r"रहा|रही|रहे|सकता|सकती|सकते|चाहिए|गया|गयी|गई|गये|कहते|कहती|कहता|"
    r"बोलते|बोलती|बनाते|बनाती|बनाए|बनाई|बनाया|किया|किये|लिया|रखते|"
    r"मिलता|मिलती|मिलते|धड़कता|धड़कती)"
)
_HINDI_HAI_HAIN_RE = _wb(r"(?:है|हैं)")
_KUMAONI_COMP_HAI_RE = re.compile(
    r"[\u0900-\u097F]+\s+(?:है|हैं)\s+"
    r"(?:जेठ|ठुल|ठुलो|ठुली|छोट|छोटो|छोटि|छोटी|भल|भलो|भली|बड़|बड़ो|"
    r"जादा|ज्यादा|कम|नीको|नीकी|ऊँच|नीच|पैलि|पहलि|बेसी|अधिक|अच्छो|अछो)"
)
_HINDI_FUNC_WORDS_RE = _wb(
    r"(?:में|मे|ने|मत|से|उसे|मुझे|मैंने|तूने|तुमने|उसने|उन्होंने|हमने|"
    r"तुम्हारे|तुम्हारा|तुम्हारी|मेरा|मेरी|मेरे|हमारा|हमारी|हमारे|"
    r"आपका|आपकी|आपके|उसके|उसका|उसकी|इसके|इसका|इसकी|उनके|उनका|उनकी|"
    r"जिसे|जिसमें|जिससे|क्योंकि|इसलिए|अर्थात|हालाँकि|हालांकि|लेकिन|परंतु|"
    r"एवं|निम्नलिखित|के\s+लिए|के\s+द्वारा|के\s+साथ|के\s+पास|के\s+अनुसार|"
    r"के\s+अलावा|के\s+बाद|के\s+बीच|के\s+दिन|की\s+तरह)"
)

# Cross-language drift detectors
_NEPALI_RE = _wb(
    r"(?:भनेको|हो|छैन|छैनन्|मलाई|तपाईं|तपाईँ|हामी|यसको|यसमा|गर्छ|गर्छन्|"
    r"गर्न|बनाउँछ|बनाउन|बनाउनु|हुनेछ|हुन्छ|दालमा|प्रयोगले|पनि|अनि|सक्छ|चाहिन्छ|"
    r"गरिन्छ|थियो|थिए|गरेको|भनिन्छ|मानिन्छ|गाइन्छ|बुबाको|सानो|लाई|मायाले|"
    r"बोलाउने|विशेषगरी|प्रचलित|उनीहरू|भनूँ)"
)
_MAITHILI_BHOJ_RE = _wb(
    r"(?:अछि|एकटा|लेल|कयल|जायत|जाइत|एतय|एहि|छीक|तँ|ओहि|रहल|कैल|हई|ह्यो|"
    r"भइल|मानल|जाथे|सँ|अउ|नइ|बाटे|हवछ|बनावे|उगावे|बंधावे|रोकदे|कहलावे|कहल|"
    r"जाई|जाला|इकरा|जेकरा|बहेत|होयत|उठल|दिंल|बोलत|रखत|टिकत|हमनी|रउआ|बा|"
    r"एकर|इहाँ|सगां)"
)
_PUNJABI_DOGRI_RE = _wb(r"(?:जेह्‌ड़ा|कीता|जंदा|आखेआ|ओह्‌दा|इस्सी|उप्पर|बनाबय|लेई)")
_RAJASTHANI_MARATHI_RE = _wb(r"(?:सूं|सूँ|ला\s+समर्पित|ला\s+अर्घ्य|हें|क्युं)")
_ENGLISH_META_RE = re.compile(r"[A-Za-z]{4,}")
_REFUSAL_RE = re.compile(
    r"(?:ताज़ा\s+मौसम\s+डेटा|ताजा\s+मौसम\s+डेटा|माफ़\s+कर|क्षमा\s+कर|"
    r"असमर्थ|नहीं\s+जानत|उपलब्ध\s+नहीं)",
    re.IGNORECASE,
)

# Overt pronouns for pro-drop (OPR) calculation
_OVERT_PRONOUNS_RE = _wb(r"(?:मी|मैं|मै|मइ|तुम|तू|तु|उ|व|उन|हम|हमन|तुमन)")


def clean_response(raw_text: str) -> Tuple[str, bool]:
    """Normalizes NFC, strips think/channel tags and markdown emphasis."""
    text = unicodedata.normalize("NFC", raw_text or "")
    thought_leak = False

    for pat in (_THINK_CLOSED_RE, _THINK_OPEN_RE, _GEMMA_THOUGHT_CLOSED_RE, _GEMMA_THOUGHT_OPEN_RE):
        if pat.search(text):
            thought_leak = True
            text = pat.sub(" ", text)

    if "<|think|>" in text or "<channel|>" in text or "</think>" in text:
        thought_leak = True
        text = text.replace("<|think|>", "").replace("<channel|>", "").replace("</think>", "")

    text = _SPECIAL_TAG_RE.sub("", text)
    text = _HEADER_TAG_RE.sub("", text)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = _BULLET_LINE_RE.sub("", text)
    text = re.sub(r"(?<!\S)\*([^*\n]+)\*(?!\S)", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text, thought_leak


def compute_opr(text: str) -> float:
    """Computes Overt Pronoun Rate = overt pronoun tokens / total tokens."""
    tokens = re.findall(r"[\u0900-\u097F]+", text)
    if not tokens:
        return 0.0
    pronouns = _OVERT_PRONOUNS_RE.findall(text)
    return round(len(pronouns) / len(tokens), 3)


def score_item(item: Dict[str, Any], raw_response: str) -> Dict[str, Any]:
    cleaned, thought_leak = clean_response(raw_response)

    # Required patterns
    missing_req = [
        pat for pat in item.get("required_patterns", [])
        if not re.search(unicodedata.normalize("NFC", pat), cleaned)
    ]
    req_ok = len(missing_req) == 0

    # Item-specific forbidden patterns (Devanagari-safe boundaries for plain terms)
    forb_hits: List[str] = []
    for pat in item.get("forbidden_patterns", []):
        norm_pat = unicodedata.normalize("NFC", pat).replace(r"(?<=\s|^)", r"(?:^|(?<=\s))")
        if any(ch in norm_pat for ch in r"\.^$*+?{}[]|()"):
            matched = bool(re.search(norm_pat, cleaned))
        else:
            matched = bool(_wb(re.escape(norm_pat)).search(cleaned))
        if matched:
            forb_hits.append(pat)

    # Global Standard Hindi leakage (sparing authentic Kumaoni comparative है/हैं)
    hindi_hits: List[str] = list(forb_hits)
    hindi_hits.extend(f"hi:{w}" for w in _HINDI_COPULA_AUX_RE.findall(cleaned))
    hindi_hits.extend(f"hi:{w}" for w in _HINDI_FUNC_WORDS_RE.findall(cleaned))
    if _HINDI_HAI_HAIN_RE.search(cleaned):
        stripped_comp = _KUMAONI_COMP_HAI_RE.sub(" ", cleaned)
        hindi_hits.extend(f"hi:{w}" for w in _HINDI_HAI_HAIN_RE.findall(stripped_comp))
    hindi_hits = list(dict.fromkeys(hindi_hits))

    # In Almoriya, sentence-final Hindi 'थी' is also forbidden
    if item.get("dialect") == "ALMORA" and re.search(_LB + r"थी" + _RB, cleaned):
        hindi_hits.append("hi:थी(ALMORA)")

    # Cross-language drift
    other_hits: List[str] = []
    other_hits.extend(f"nep:{w}" for w in _NEPALI_RE.findall(cleaned))
    other_hits.extend(f"mb:{w}" for w in _MAITHILI_BHOJ_RE.findall(cleaned))
    other_hits.extend(f"pd:{w}" for w in _PUNJABI_DOGRI_RE.findall(cleaned))
    other_hits.extend(f"rm:{w}" for w in _RAJASTHANI_MARATHI_RE.findall(cleaned))
    other_hits.extend(f"eng:{w}" for w in _ENGLISH_META_RE.findall(cleaned))
    other_hits = list(dict.fromkeys(other_hits))

    # Pro-drop OPR check (exempt short sentences <= 5 words)
    opr = compute_opr(cleaned)
    n_words = len(re.findall(r"[\u0900-\u097F]+", cleaned))
    max_opr = float(item.get("max_opr", 0.25))
    opr_ok = True if n_words <= 5 else (opr <= max_opr)

    refusal = bool(_REFUSAL_RE.search(cleaned))
    hindi_leak = len(hindi_hits) > 0
    other_drift = len(other_hits) > 0

    passed = bool(cleaned) and req_ok and (not hindi_leak) and (not other_drift) and (not refusal) and opr_ok

    return {
        "id": item["id"],
        "dimension": item["dimension"],
        "dialect": item["dialect"],
        "passed": passed,
        "req_ok": req_ok,
        "opr": opr,
        "opr_ok": opr_ok,
        "hindi_leak": hindi_leak,
        "other_lang_drift": other_drift,
        "refusal": refusal,
        "thought_leak": thought_leak,
        "missing_required": missing_req,
        "hindi_hits": hindi_hits,
        "other_lang_hits": other_hits,
        "cleaned_response": cleaned,
    }


def load_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description="Score predictions against the Kumaoni 25-item sample benchmark.")
    parser.add_argument("--benchmark", type=Path, default=Path("data/sample_benchmark_25.jsonl"))
    parser.add_argument("--predictions", type=Path, required=True, help="JSONL with {id, response} rows")
    parser.add_argument("--out", type=Path, default=None, help="Optional JSON output path")
    args = parser.parse_args()

    bench = load_jsonl(args.benchmark)
    preds = {r["id"]: r.get("response", "") for r in load_jsonl(args.predictions)}

    results: List[Dict[str, Any]] = []
    dim_total: Counter = Counter()
    dim_pass: Counter = Counter()

    for item in bench:
        if item["id"] not in preds:
            continue
        res = score_item(item, preds[item["id"]])
        results.append(res)
        dim_total[item["dimension"]] += 1
        if res["passed"]:
            dim_pass[item["dimension"]] += 1

    if not results:
        raise SystemExit("No matching prediction IDs found.")

    n = len(results)
    n_pass = sum(1 for r in results if r["passed"])
    n_hi = sum(1 for r in results if r["hindi_leak"])
    n_oth = sum(1 for r in results if r["other_lang_drift"])
    n_non_kum = sum(1 for r in results if r["hindi_leak"] or r["other_lang_drift"])

    print(f"=== Kumaoni Evaluation Rubric (v1.0) — Scored {n}/{len(bench)} Items ===")
    print(f"Overall Pass       : {n_pass}/{n} ({100.0 * n_pass / n:.1f}%)")
    print(f"Non-Kumaoni Drift  : {n_non_kum}/{n} ({100.0 * n_non_kum / n:.1f}%)")
    print(f"  - Hindi Leakage  : {n_hi}/{n}")
    print(f"  - Other-Lang     : {n_oth}/{n}")
    print("\nBy Dimension:")
    for dim in sorted(dim_total):
        print(f"  {dim:20s}: {dim_pass[dim]}/{dim_total[dim]}")
    print("\nPer-Item Details:")
    for r in results:
        status = "PASS" if r["passed"] else "FAIL"
        notes = []
        if r["missing_required"]:
            notes.append(f"missing={r['missing_required']}")
        if r["hindi_hits"]:
            notes.append(f"hindi={r['hindi_hits'][:4]}")
        if r["other_lang_hits"]:
            notes.append(f"other={r['other_lang_hits'][:4]}")
        if not r["opr_ok"]:
            notes.append(f"opr={r['opr']}")
        if r["refusal"]:
            notes.append("refusal")
        if r["thought_leak"]:
            notes.append("thought_leak")
        suffix = (" | " + ", ".join(notes)) if notes else ""
        print(f"  [{status}] {r['id']} ({r['dialect']}){suffix}")

    if args.out:
        payload = {
            "scored": n,
            "passed": n_pass,
            "accuracy_pct": round(100.0 * n_pass / n, 1),
            "non_kumaoni_drift_pct": round(100.0 * n_non_kum / n, 1),
            "results": results,
        }
        args.out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\nSaved detailed results to {args.out}")


if __name__ == "__main__":
    main()
