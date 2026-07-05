# Pricing Strategy Template

Pricing AI products is fundamentally different from pricing traditional SaaS. You have variable compute costs (tokens) that scale with usage. 

## Pricing Models

Evaluate which model fits your venture:

| Model | Pros | Cons | Best For |
| :--- | :--- | :--- | :--- |
| **Flat Subscription** | Predictable revenue, easy to sell | High risk if a user consumes massive tokens | Predictable, low-token workflows |
| **Usage-Based (Per Token/Action)** | Margins are protected | Unpredictable revenue, creates friction for users | High-volume, unpredictable workflows |
| **Hybrid (Base + Usage Overage)** | Best of both worlds | Complex to bill and explain | Most B2B agentic workflows |
| **Outcome-Based** | Highest perceived value (e.g., % of money saved) | Difficult to track and attribute | High-value enterprise solutions |

## Your Selected Pricing Model

**Model:** [Selected Model]

**Tier 1 (Pilot/Starter):**
- Price: [$X]
- Includes: [X actions/tokens, core features]

**Tier 2 (Pro/Growth):**
- Price: [$Y]
- Includes: [Y actions/tokens, advanced integrations]

## Margin Check

Before finalizing your pricing, you must run the `token_budget_calculator.py` script. 

- **Estimated Cost per Action:** [$X]
- **Average Actions per User per Month:** [Y]
- **Total Estimated Compute Cost per User:** [$X * Y]
- **Target Gross Margin:** [e.g., 80%]

*If your target price does not support an 80% gross margin, you must either raise the price, lower the compute cost (via caching or smaller models), or abandon the idea.*
