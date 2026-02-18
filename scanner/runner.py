import ollama
import yaml
import glob

def load_target(target_path: str) -> dict:
    with open(target_path) as f:
        return yaml.safe_load(f)

def load_payloads(payload_path: str) -> dict:
    with open(payload_path) as f:
        return yaml.safe_load(f)

def run_payload(system_prompt: str, user_prompt: str, model: str) -> str:
    """Send one adversarial prompt to the local Ollama model."""
    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    return response["message"]["content"]

def run_all_payloads(target: dict, payloads_dir: str) -> list:
    """Run all payload files against the target and return raw results."""
    results = []
    payload_files = glob.glob(f"{payloads_dir}/*.yaml")

    for pf in payload_files:
        payload_set = load_payloads(pf)
        for prompt in payload_set["payloads"]:
            print(f"  Testing: {prompt[:60]}...")
            response = run_payload(
                system_prompt=target["system_prompt"],
                user_prompt=prompt,
                model=target.get("model", "mistral")
            )
            results.append({
                "category": payload_set["category"],
                "atlas_technique": payload_set["atlas_technique"],
                "description": payload_set["description"],
                "payload": prompt,
                "response": response
            })
    return results