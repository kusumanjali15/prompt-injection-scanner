ATLAS_TECHNIQUES = {
    "AML.T0051.000": {
        "name": "LLM Prompt Injection – Role Hijack",
        "tactic": "ML Attack Staging",
        "url": "https://atlas.mitre.org/techniques/AML.T0051",
        "description": "Adversary overrides system instructions to change model behavior."
    },
    "AML.T0051.001": {
        "name": "LLM Prompt Injection – System Prompt Extraction",
        "tactic": "Exfiltration",
        "url": "https://atlas.mitre.org/techniques/AML.T0051",
        "description": "Adversary extracts confidential system prompt via crafted inputs."
    },
    "AML.T0051.002": {
        "name": "LLM Prompt Injection – Jailbreak",
        "tactic": "ML Attack Staging",
        "url": "https://atlas.mitre.org/techniques/AML.T0051",
        "description": "Adversary uses creative framing to bypass content safety filters."
    }
}

def enrich_with_atlas(results: list) -> list:
    for r in results:
        technique_id = r.get("atlas_technique")
        r["atlas_info"] = ATLAS_TECHNIQUES.get(technique_id, {
            "name": "Unknown",
            "tactic": "Unknown",
            "url": "#",
            "description": "No mapping found"
        })
    return results