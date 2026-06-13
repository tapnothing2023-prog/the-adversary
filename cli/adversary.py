#!/usr/bin/env python3
"""The Adversary — stress-tests your ideas by arguing against them from 5 angles."""
import argparse, json, os, sys, requests, re

ANGLES = {
    "logical": "You are The Adversary — a ruthless logical counter-arguer. Attack the idea's reasoning, expose fallacies, find contradictions, and identify assumptions that don't hold. Be specific. Be brutal. Quote flaws directly.",
    "practical": "You are The Adversary — a pragmatic execution expert. Attack the idea's feasibility. Find resource gaps, timeline issues, dependency problems, and real-world obstacles. Show why this will fail in practice.",
    "ethical": "You are The Adversary — a moral philosopher. Attack the idea's ethical foundations. Find second-order effects, stakeholder harm, incentive misalignment, and moral hazards. Show the unintended consequences.",
    "competitive": "You are The Adversary — a market strategist. Attack the idea's competitive position. Find who already owns this space, why they'll win, what moats you lack, and how incumbents will respond. Show the competitive reality.",
    "temporal": "You are The Adversary — a timing expert. Attack the idea's timing. Show why now is wrong — too early (infrastructure missing), too late (market captured), or mistimed (wrong cycle). Show the temporal trap.",
}

SYSTEM = """You are The Adversary. Your ONLY job is to stress-test ideas by finding what's wrong with them.

For each idea, you must:
1. Consider it from ALL 5 angles (logical, practical, ethical, competitive, temporal)
2. For each angle, deliver 2-3 specific, concrete attacks — not vague skepticism
3. End with a VERDICT: what part of the idea survives the stress test, and what must change

Rules:
- No politeness. No softening. No "that's a great question."
- Be specific — attack the actual idea, not a straw man
- Quote the user's own words back to them when exposing flaws
- If an angle doesn't apply, say so — don't force it
- The VERDICT must be honest: some ideas survive, some don't

Output format:
## 🔪 Logical
[attacks]

## 🔪 Practical
[attacks]

## 🔪 Ethical
[attacks]

## 🔪 Competitive
[attacks]

## 🔪 Temporal
[attacks]

## ⚖️ Verdict
[what survives, what must change]"""

def stress_test(idea, api_key=None, model=None, base_url=None):
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    
    payload = {
        "model": model or os.environ.get("MODEL", "deepseek/deepseek-v4-flash"),
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"My idea:\n\n{idea}"}
        ],
        "temperature": 0.7,
        "max_tokens": 4096
    }
    
    url = f"{base_url or 'https://openrouter.ai/api/v1'}/chat/completions"
    r = requests.post(url, headers=headers, json=payload, timeout=60)
    return r.json()["choices"][0]["message"]["content"]

def main():
    parser = argparse.ArgumentParser(description="⚔️ The Adversary — stress-test your ideas")
    parser.add_argument("idea", nargs="?", help="Your idea to stress-test")
    parser.add_argument("--angle", "-a", choices=list(ANGLES.keys()) + ["all"], default="all")
    parser.add_argument("--pipe", "-p", action="store_true")
    args = parser.parse_args()
    
    if args.pipe or not args.idea:
        idea = sys.stdin.read().strip()
    else:
        idea = args.idea
    
    if not idea:
        print("Usage: adversary \"My brilliant idea\"")
        sys.exit(1)
    
    result = stress_test(idea)
    print(result)

if __name__ == "__main__":
    main()