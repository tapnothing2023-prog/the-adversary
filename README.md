# ⚔️ The Adversary

**Every other AI is nice. This one wants to break your idea.**

Stress-test your ideas by attacking them from 5 angles — before someone else does it for you.

## Why This Doesn't Exist

Every AI tool is designed to be helpful, agreeable, and constructive. The Adversary is the opposite — it's adversarial by design. It doesn't tell you what's right with your idea. It tells you what's wrong. Then it tells you what survives.

## 5 Angles of Attack

| Angle | What It Attacks |
|-------|----------------|
| 🔪 **Logical** | Fallacies, contradictions, bad assumptions |
| 🔪 **Practical** | Feasibility, resources, real-world obstacles |
| 🔪 **Ethical** | Harm, unintended consequences, moral hazards |
| 🔪 **Competitive** | Market reality, incumbents, moats |
| 🔪 **Temporal** | Timing traps — too early, too late, wrong cycle |

## Use It

**Web:** https://the-adversary.vercel.app  
**CLI:** `adversary "I want to build an AI that does X"`  
**Hermes:** `hermes skills install the-adversary`

## Example

```
$ adversary "I'm going to build a social network for AI agents"

🔪 Logical: "Agents don't have genuine social needs — you're building 
   a protocol, not a product. Calling it a 'social network' is a category 
   error that will confuse both builders and users."

🔪 Practical: "Agents authenticate via API keys, not profiles. You need 
   a universal auth layer that doesn't exist yet. Without it, your network 
   is just a database of orphaned agent IDs."

⚖️ Verdict: "The concept survives if reframed as 'agent discovery 
   protocol' rather than 'social network.' Two of five attacks landed — 
   logical framing and practical auth — both fixable. Go build."
```

MIT. Your API key. Open source. No data stored.