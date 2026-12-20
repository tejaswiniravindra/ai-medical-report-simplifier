from typing import List, Dict, Any, Optional
from backend.app.medical_dictionary.dictionary_data import MEDICAL_TERMS


def get_dictionary_entries(
    query: str = "",
    category: str = "",
    letter: str = "",
    lang: str = "en",
) -> List[Dict[str, Any]]:
    q = (query or "").strip().lower()
    cat = (category or "").strip().lower()
    ltr = (letter or "").strip().lower()
    lang_code = lang if lang in ("en", "kn", "hi") else "en"

    results = []
    for item in MEDICAL_TERMS:
        if cat and cat != "all" and item["category"].lower() != cat:
            continue
        if ltr and ltr != "all":
            if not item["term"].lower().startswith(ltr):
                continue
        if q:
            haystack = " ".join(
                [
                    item["term"],
                    item.get("abbreviation") or "",
                    item.get("full_form") or "",
                    " ".join(item.get("aliases", [])),
                    item["category"],
                    item["body_system"],
                    item["en"]["meaning"],
                ]
            ).lower()
            if q not in haystack:
                continue

        localized = item.get(lang_code, item["en"])
        results.append(
            {
                "term": item["term"],
                "aliases": item.get("aliases", []),
                "abbreviation": item.get("abbreviation"),
                "full_form": item.get("full_form"),
                "category": item["category"],
                "body_system": item["body_system"],
                "pronunciation": item.get("pronunciation"),
                "source": item.get("source"),
                "meaning": localized["meaning"],
                "purpose": localized["purpose"],
                "en": item["en"],
                "kn": item["kn"],
                "hi": item["hi"],
            }
        )
    return results


def get_dictionary_categories() -> List[str]:
    return sorted({item["category"] for item in MEDICAL_TERMS})


def find_term_entry(name: str) -> Optional[Dict[str, Any]]:
    if not name:
        return None
    cleaned = name.strip().lower()
    for item in MEDICAL_TERMS:
        if item["term"].lower() == cleaned:
            return item
        if item.get("abbreviation") and item["abbreviation"].lower() == cleaned:
            return item
        for alias in item.get("aliases", []):
            if alias.lower() == cleaned:
                return item
    # Substring fallback for composite test names (e.g. "Serum Creatinine (Jaffe)")
    for item in MEDICAL_TERMS:
        candidates = [item["term"]] + item.get("aliases", [])
        if item.get("abbreviation"):
            candidates.append(item["abbreviation"])
        for cand in candidates:
            if len(cand) >= 3 and cand.lower() in cleaned:
                return item
    return None

