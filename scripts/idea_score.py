#!/usr/bin/env python3
"""
idea_score.py - AI Venture Studio OS
A CLI tool to score a venture idea and get a recommendation.
"""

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
        "description": "What is the legal/regulatory exposure?",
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
    "Pain Severity": (1, 5, "WEAK PAIN: Buyers may not be willing to pay for this."),
    "Buyer Budget": (1, 4, "BUDGET CONCERN: Target audience may not have sufficient purchasing power."),
    "Defensibility": (1, 4, "LOW MOAT: This can be cloned easily. Focus on building a data advantage quickly."),
}


def get_score(criterion: dict) -> int:
    """Prompt the user for a score for a single criterion."""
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


def get_recommendation(total: int) -> str:
    """Return a recommendation based on the total score."""
    if total >= 80:
        return "STRONG BUILD SIGNAL - Move immediately to Customer Discovery."
    elif total >= 60:
        return "INVESTIGATE FURTHER - Address the weak points before committing."
    else:
        return "KILL THIS IDEA - The risk profile is too high. Apply the Kill Criteria."


def main():
    print("=" * 60)
    print("  AI Venture Studio OS - Idea Scorecard")
    print("=" * 60)
    idea_name = input("\nEnter the name of your idea: ").strip()
    print(f"\nScoring: '{idea_name}'")
    print("Rate each criterion from 1 (worst) to 10 (best).\n")
    print("-" * 60)

    scores = {}
    for criterion in CRITERIA:
        scores[criterion["name"]] = get_score(criterion)

    total = sum(scores.values())
    max_score = len(CRITERIA) * 10

    print("\n" + "=" * 60)
    print(f"  RESULTS FOR: {idea_name}")
    print("=" * 60)
    print(f"\n  Total Score: {total} / {max_score}")
    print(f"\n  Breakdown:")
    for name, score in scores.items():
        bar = "█" * score + "░" * (10 - score)
        print(f"  {name:<30} {bar} {score}/10")

    print("\n  Risk Flags:")
    flags_found = False
    for criterion_name, (low, threshold, message) in RISK_FLAGS.items():
        if scores.get(criterion_name, 10) <= threshold:
            print(f"  ⚠️  {message}")
            flags_found = True
    if not flags_found:
        print("  ✅  No critical risk flags detected.")

    print(f"\n  Recommendation:")
    print(f"  >>> {get_recommendation(total)} <<<")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
