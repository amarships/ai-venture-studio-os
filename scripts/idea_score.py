#!/usr/bin/env python3
"""
idea_score.py - AI Venture Studio OS
A CLI tool that:
  1. Scores a venture idea on 10 bottleneck criteria (pain, urgency, budget, etc.)
  2. Assesses which of the 18 moats the idea can credibly build
  3. Outputs a combined ranking: bottleneck score + moat fit + final verdict
"""

# ─────────────────────────────────────────────────────────────
# PART 1: BOTTLENECK SCORING CRITERIA
# ─────────────────────────────────────────────────────────────

CRITERIA = [
    {
        "name": "Pain Severity",
        "description": "How critical and expensive is this problem for the buyer?",
        "low": "Minor inconvenience",
        "high": "Hair-on-fire, costs them significant money/time daily",
    },
    {
        "name": "Buyer Budget",
        "description": "Does the target buyer have budget to pay for a premium solution?",
        "low": "Consumers or cash-strapped SMBs",
        "high": "Enterprise teams actively spending on this problem today",
    },
    {
        "name": "Urgency",
        "description": "How urgently do they need a solution?",
        "low": "Nice to have, maybe in a few years",
        "high": "Actively looking for a solution right now",
    },
    {
        "name": "Access to Customers",
        "description": "How easily can you reach and talk to ideal buyers?",
        "low": "Zero network, must rely on cold outbound",
        "high": "Warm list of 500+ ideal buyers ready to take your call",
    },
    {
        "name": "Speed to Prototype",
        "description": "How quickly can you build a concierge MVP?",
        "low": "6+ months of complex engineering required",
        "high": "Can simulate with existing LLM APIs in 48 hours",
    },
    {
        "name": "Data Availability",
        "description": "Is the data needed to power the AI accessible?",
        "low": "Siloed, proprietary, or strictly regulated data",
        "high": "Publicly available or customer will provide it immediately",
    },
    {
        "name": "Defensibility",
        "description": "How hard is it to clone your solution?",
        "low": "A thin wrapper around an LLM API",
        "high": "Proprietary data flywheel, deep integrations, or network effects",
    },
    {
        "name": "Regulatory/Legal Risk",
        "description": "What is the legal/regulatory exposure? (10 = safest)",
        "low": "Extreme risk (FDA approval, HIPAA, etc.)",
        "high": "Zero regulatory risk, pure operational optimization",
    },
    {
        "name": "Support Burden",
        "description": "How much human support will this product require?",
        "low": "Constant intervention, high-touch 24/7 support",
        "high": "Self-serve, highly autonomous, works reliably",
    },
    {
        "name": "Distribution Advantage",
        "description": "Do you have a unique, low-cost channel to acquire customers?",
        "low": "Crowded market dominated by incumbents with huge budgets",
        "high": "Unique viral loop, exclusive partnership, or strong personal brand",
    },
]

RISK_FLAGS = {
    "Regulatory/Legal Risk": (1, 4, "HIGH LEGAL RISK: Regulatory exposure may be too high for a solo founder."),
    "Pain Severity":         (1, 5, "WEAK PAIN: Buyers may not be willing to pay for this."),
    "Buyer Budget":          (1, 4, "BUDGET CONCERN: Target audience may not have sufficient purchasing power."),
    "Defensibility":         (1, 4, "LOW MOAT: This can be cloned easily. The moat assessment below is critical."),
}

# ─────────────────────────────────────────────────────────────
# PART 2: THE 18 MOATS (from AI Venture Studio Moat Framework)
# ─────────────────────────────────────────────────────────────

MOATS = [
    {
        "id": 1,
        "name": "Proprietary Data",
        "question": "Will this idea accumulate proprietary or hard-to-access data from real customers, incidents, or workflows?",
        "strong_framing": "The product surface may be copied, but the accumulated dataset cannot be copied overnight.",
    },
    {
        "id": 2,
        "name": "Workflow Integration",
        "question": "Will this product become deeply embedded in a customer's daily operational workflow (not just a standalone tool)?",
        "strong_framing": "The moat is not the chatbot. The moat is becoming the system of record or system of action for a painful workflow.",
    },
    {
        "id": 3,
        "name": "Distribution",
        "question": "Do you have a trusted channel, warm buyer relationships, or market access that a competitor cannot easily replicate?",
        "strong_framing": "In AI, distribution becomes more important because product creation is easier.",
    },
    {
        "id": 4,
        "name": "Trust",
        "question": "Is this a high-stakes domain (security, finance, compliance, identity) where credibility and reputation are part of the product?",
        "strong_framing": "In trust-heavy categories, credibility itself is part of the product.",
    },
    {
        "id": 5,
        "name": "Domain Expertise",
        "question": "Do you have years of operating experience, scar tissue, or insider knowledge in this specific domain that AI cannot instantly replicate?",
        "strong_framing": "AI can generate information. It cannot instantly generate judgment, scar tissue, or trusted context.",
    },
    {
        "id": 6,
        "name": "System Integration",
        "question": "Will the product integrate deeply into customer systems (CRM, ERP, cloud logs, security tools, procurement systems)?",
        "strong_framing": "The deeper we integrate into customer data and workflows, the less the product is a disposable AI wrapper.",
    },
    {
        "id": 7,
        "name": "Execution Speed & Learning",
        "question": "Can you use your speed advantage to secure design partners, build integrations, and capture first-mover traction before competitors react?",
        "strong_framing": "The Studio's advantage should be fast learning loops with real users, not just fast software generation.",
    },
    {
        "id": 8,
        "name": "Regulatory / Operational Complexity",
        "question": "Is the target workflow in a regulated, sensitive, or operationally complex environment where generic AI clones struggle to compete?",
        "strong_framing": "The more regulated or operationally sensitive the workflow, the harder it is for a generic AI clone to replace a trusted provider.",
    },
    {
        "id": 9,
        "name": "Partner Ecosystem",
        "question": "Is there a clear path to embedding the product into a partner ecosystem (security vendors, cloud providers, enterprise platforms)?",
        "strong_framing": "The more the product is embedded into partner ecosystems, the harder it is to replace with a standalone clone.",
    },
    {
        "id": 10,
        "name": "User Traction & Adoption",
        "question": "Is there a clear path to early user traction in a narrow niche that creates case studies, switching costs, and social proof?",
        "strong_framing": "A competitor can copy the software, but not the customer base, usage history, proof points, and trust created through early adoption.",
    },
    {
        "id": 11,
        "name": "System of Record / System of Action",
        "question": "Could this product become the place where critical information is stored OR where critical decisions/actions are executed?",
        "strong_framing": "The goal is to move from AI tool to operational infrastructure.",
    },
    {
        "id": 12,
        "name": "Domain Anchor",
        "question": "Do you have (or can you recruit) an insider, advisor, or design partner with first-hand experience in the target market?",
        "strong_framing": "AI can prepare and synthesize, but humans close to the problem must supply the real signal.",
    },
    {
        "id": 13,
        "name": "First-Mover in Narrow Niche",
        "question": "Is there a specific, narrow, high-value niche where you can be the first to deeply solve a painful workflow before competitors notice?",
        "strong_framing": "First-mover advantage matters only when paired with focus, execution, integration, and customer traction.",
    },
    {
        "id": 14,
        "name": "Operational Playbook",
        "question": "Will repeated execution of this workflow generate proprietary playbooks, processes, and institutional knowledge that competitors cannot quickly replicate?",
        "strong_framing": "Real-world repetition turns services, workflows, and judgment into productized intelligence.",
    },
    {
        "id": 15,
        "name": "Brand & Credibility",
        "question": "Is there a clear path to building brand credibility through public research, case studies, founder-led content, or proof-of-work in this domain?",
        "strong_framing": "In crowded AI markets, credibility and proof-of-work become part of the product.",
    },
    {
        "id": 16,
        "name": "Community & Ecosystem",
        "question": "Could this product attract a community, developer network, or ecosystem that creates distribution, data, and network effects?",
        "strong_framing": "A product can be copied. A trusted ecosystem is much harder to copy.",
    },
    {
        "id": 17,
        "name": "Customer-Specific Learning",
        "question": "Will the product become more valuable over time as it learns each customer's specific workflows, policies, and decisions?",
        "strong_framing": "The product should become more valuable the longer it is used.",
    },
    {
        "id": 18,
        "name": "Buyer Access",
        "question": "Do you have warm, direct access to the budget owners (CISOs, CTOs, Heads of Risk, Procurement Leads) who can approve a pilot?",
        "strong_framing": "The first advantage is not having an idea. It is having access to people who can tell you whether the idea matters.",
    },
]

# Moats are grouped by tier for ranking purposes
TIER_1_MOATS = {1, 2, 6, 11, 17}   # Strongest long-term moats (data, workflow, integration, SoR/SoA, learning)
TIER_2_MOATS = {3, 4, 5, 8, 12}    # Strong structural moats (distribution, trust, domain, complexity, anchor)
TIER_3_MOATS = {7, 9, 10, 13, 14, 15, 16, 18}  # Valuable but more temporary moats

# ─────────────────────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────────────────────

def get_score(criterion: dict) -> int:
    """Prompt the user for a score for a single bottleneck criterion."""
    print(f"\n  Criterion: {criterion['name']}")
    print(f"  {criterion['description']}")
    print(f"  1 = {criterion['low']}")
    print(f"  10 = {criterion['high']}")
    while True:
        try:
            score = int(input("  Your score (1-10): ").strip())
            if 1 <= score <= 10:
                return score
            print("  Please enter a number between 1 and 10.")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def ask_moat(moat: dict) -> bool:
    """Ask the user whether a moat applies to their idea."""
    print(f"\n  Moat #{moat['id']}: {moat['name']}")
    print(f"  {moat['question']}")
    print(f"  Framing: \"{moat['strong_framing']}\"")
    while True:
        answer = input("  Does this moat credibly apply? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        print("  Please enter y or n.")


def get_bottleneck_recommendation(total: int) -> str:
    if total >= 80:
        return "STRONG BUILD SIGNAL"
    elif total >= 60:
        return "INVESTIGATE FURTHER"
    else:
        return "HIGH RISK — CONSIDER KILLING"


def get_moat_verdict(t1: int, t2: int, t3: int, total_moats: int) -> str:
    """Return a moat-based verdict."""
    if t1 >= 3:
        return "HIGHLY DEFENSIBLE — Strong Tier-1 moats (data, workflow, integration)."
    elif t1 >= 2 and t2 >= 2:
        return "DEFENSIBLE — Good mix of structural moats. Prioritize deepening Tier-1."
    elif total_moats >= 5:
        return "MODERATELY DEFENSIBLE — Enough moats to proceed, but Tier-1 moats must be built urgently."
    elif total_moats >= 3:
        return "WEAK MOAT — Proceed only if you can build at least 2 Tier-1 moats within 90 days."
    else:
        return "COPYABLE — This idea has insufficient moats. It will be cloned. Kill or radically pivot."


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def main():
    print("=" * 65)
    print("  AI Venture Studio OS — Idea Scorer + Moat Ranker")
    print("=" * 65)
    idea_name = input("\nEnter the name of your idea: ").strip()
    print(f"\nScoring: '{idea_name}'")

    # ── PART 1: BOTTLENECK SCORING ──────────────────────────────
    print("\n" + "─" * 65)
    print("  PART 1 OF 2: BOTTLENECK SCORING")
    print("  Rate each criterion from 1 (worst) to 10 (best).")
    print("─" * 65)

    bottleneck_scores = {}
    for criterion in CRITERIA:
        bottleneck_scores[criterion["name"]] = get_score(criterion)

    bottleneck_total = sum(bottleneck_scores.values())
    max_bottleneck = len(CRITERIA) * 10

    # ── PART 2: MOAT ASSESSMENT ─────────────────────────────────
    print("\n" + "─" * 65)
    print("  PART 2 OF 2: MOAT ASSESSMENT")
    print("  Answer yes/no for each of the 18 moats.")
    print("  Be honest. Optimism here leads to bad decisions later.")
    print("─" * 65)

    active_moats = []
    for moat in MOATS:
        if ask_moat(moat):
            active_moats.append(moat)

    tier1_moats = [m for m in active_moats if m["id"] in TIER_1_MOATS]
    tier2_moats = [m for m in active_moats if m["id"] in TIER_2_MOATS]
    tier3_moats = [m for m in active_moats if m["id"] in TIER_3_MOATS]

    # ── RESULTS ─────────────────────────────────────────────────
    print("\n" + "=" * 65)
    print(f"  FULL RESULTS FOR: {idea_name}")
    print("=" * 65)

    # Bottleneck breakdown
    print(f"\n  ── BOTTLENECK SCORE: {bottleneck_total} / {max_bottleneck} ──")
    for name, score in bottleneck_scores.items():
        bar = "█" * score + "░" * (10 - score)
        print(f"  {name:<30} {bar} {score}/10")

    print(f"\n  Risk Flags:")
    flags_found = False
    for criterion_name, (_, threshold, message) in RISK_FLAGS.items():
        if bottleneck_scores.get(criterion_name, 10) <= threshold:
            print(f"  ⚠️  {message}")
            flags_found = True
    if not flags_found:
        print("  ✅  No critical bottleneck risk flags.")

    # Moat breakdown
    print(f"\n  ── MOAT ASSESSMENT: {len(active_moats)} / 18 moats credibly apply ──")
    print(f"\n  Tier 1 Moats (Strongest — Data, Workflow, Integration, SoR/SoA, Learning): {len(tier1_moats)}")
    for m in tier1_moats:
        print(f"    ✅  #{m['id']} {m['name']}")
    if not tier1_moats:
        print("    ❌  None identified.")

    print(f"\n  Tier 2 Moats (Structural — Distribution, Trust, Domain, Complexity, Anchor): {len(tier2_moats)}")
    for m in tier2_moats:
        print(f"    ✅  #{m['id']} {m['name']}")
    if not tier2_moats:
        print("    ❌  None identified.")

    print(f"\n  Tier 3 Moats (Valuable but Temporary): {len(tier3_moats)}")
    for m in tier3_moats:
        print(f"    ✅  #{m['id']} {m['name']}")
    if not tier3_moats:
        print("    ❌  None identified.")

    missing_moats = [m for m in MOATS if m not in active_moats]
    if missing_moats:
        print(f"\n  Moats NOT yet present (consider how to build these):")
        for m in missing_moats:
            tier = "T1" if m["id"] in TIER_1_MOATS else ("T2" if m["id"] in TIER_2_MOATS else "T3")
            print(f"    ○  [{tier}] #{m['id']} {m['name']}")

    # Final verdicts
    print(f"\n  ── FINAL VERDICT ──")
    bottleneck_verdict = get_bottleneck_recommendation(bottleneck_total)
    moat_verdict = get_moat_verdict(len(tier1_moats), len(tier2_moats), len(tier3_moats), len(active_moats))

    print(f"\n  Bottleneck Score ({bottleneck_total}/{max_bottleneck}): >>> {bottleneck_verdict} <<<")
    print(f"  Moat Ranking ({len(active_moats)}/18 moats):        >>> {moat_verdict} <<<")

    # Combined recommendation
    print(f"\n  Combined Recommendation:")
    if bottleneck_total >= 60 and len(tier1_moats) >= 2:
        print("  ✅  PROCEED TO CUSTOMER DISCOVERY — Strong bottleneck signal and credible moat path.")
    elif bottleneck_total >= 60 and len(active_moats) >= 3:
        print("  ⚠️  PROCEED WITH CAUTION — Good pain signal, but moats are weak. Your first 90 days")
        print("      must be focused on building Tier-1 moats (data, workflow integration, or system of record).")
    elif bottleneck_total < 60 and len(active_moats) >= 5:
        print("  ⚠️  STRONG MOAT, WEAK PAIN — The defensibility is there, but the pain signal is too weak.")
        print("      Revisit the target customer segment or the specific workflow you are solving.")
    else:
        print("  ❌  KILL THIS IDEA — Both the bottleneck score and moat profile are insufficient.")
        print("      Return to 01-thesis and select a new market segment.")

    print("\n" + "=" * 65)
    print("  Reference: 01-thesis/moat-framework.md for full moat descriptions.")
    print("  Reference: 01-thesis/defensibility-screen.md for the full checklist.")
    print("=" * 65 + "\n")


if __name__ == "__main__":
    main()
