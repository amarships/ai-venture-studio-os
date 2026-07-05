#!/usr/bin/env python3
"""
token_budget_calculator.py - AI Venture Studio OS
A CLI tool to estimate LLM costs and validate unit economics.
"""

# Approximate pricing per 1,000 tokens (input/output) as of mid-2024.
# Update these as model pricing changes.
MODEL_PRICING = {
    "1": {"name": "GPT-4o",              "input": 0.005,    "output": 0.015},
    "2": {"name": "GPT-4o-mini",         "input": 0.00015,  "output": 0.0006},
    "3": {"name": "Claude 3.5 Sonnet",   "input": 0.003,    "output": 0.015},
    "4": {"name": "Claude 3 Haiku",      "input": 0.00025,  "output": 0.00125},
    "5": {"name": "Llama 3 (self-hosted)","input": 0.00,    "output": 0.00},
}


def select_model() -> dict:
    """Prompt the user to select a model."""
    print("\n  Available Models:")
    for key, model in MODEL_PRICING.items():
        print(f"  [{key}] {model['name']} (In: ${model['input']:.5f}/1k | Out: ${model['output']:.5f}/1k)")
    while True:
        choice = input("  Select model number: ").strip()
        if choice in MODEL_PRICING:
            return MODEL_PRICING[choice]
        print("  Invalid choice. Please enter a number from the list.")


def get_int(prompt: str) -> int:
    """Get a positive integer from the user."""
    while True:
        try:
            val = int(input(prompt).strip())
            if val >= 0:
                return val
            print("  Please enter a non-negative number.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def get_float(prompt: str) -> float:
    """Get a positive float from the user."""
    while True:
        try:
            val = float(input(prompt).strip())
            if val >= 0:
                return val
            print("  Please enter a non-negative number.")
        except ValueError:
            print("  Invalid input. Please enter a number.")


def format_currency(value: float) -> str:
    """Format a float as a currency string."""
    if value < 0.01:
        return f"${value:.6f}"
    return f"${value:.4f}"


def main():
    print("=" * 60)
    print("  AI Venture Studio OS - Token Budget Calculator")
    print("=" * 60)
    print("\nThis tool estimates your LLM compute costs and validates")
    print("your pricing model before you commit to building.\n")
    print("-" * 60)

    # --- Workflow Definition ---
    print("\n[1/4] WORKFLOW DEFINITION")
    workflow_name = input("  Name of the workflow (e.g., 'Contract Ingestion'): ").strip()

    print("\n  Select the primary model for this workflow:")
    model = select_model()

    avg_input_tokens = get_int("  Average input tokens per execution (e.g., 5000): ")
    avg_output_tokens = get_int("  Average output tokens per execution (e.g., 1000): ")

    # --- Cost per Execution ---
    cost_per_execution = (
        (avg_input_tokens / 1000) * model["input"]
        + (avg_output_tokens / 1000) * model["output"]
    )

    print("\n[2/4] USAGE PATTERNS")
    executions_per_user_per_day = get_float("  Average executions per user per day: ")
    active_users = get_int("  Number of active users (for monthly projection): ")

    # --- Monthly Projections ---
    executions_per_user_per_month = executions_per_user_per_day * 30
    compute_cost_per_user_per_month = cost_per_execution * executions_per_user_per_month
    total_monthly_compute = compute_cost_per_user_per_month * active_users

    print("\n[3/4] PRICING MODEL")
    subscription_price = get_float("  Monthly subscription price per user ($): ")
    target_margin = get_float("  Target gross margin % (e.g., 80): ")

    # --- Margin Analysis ---
    if subscription_price > 0:
        actual_margin = ((subscription_price - compute_cost_per_user_per_month) / subscription_price) * 100
    else:
        actual_margin = 0.0

    required_price_for_target = compute_cost_per_user_per_month / (1 - (target_margin / 100)) if target_margin < 100 else float('inf')
    suggested_buffer = required_price_for_target * 1.2  # 20% safety buffer

    # --- Output ---
    print("\n" + "=" * 60)
    print(f"  RESULTS FOR: {workflow_name}")
    print("=" * 60)

    print(f"\n  Model Selected:              {model['name']}")
    print(f"  Avg Tokens per Execution:    {avg_input_tokens:,} in / {avg_output_tokens:,} out")

    print(f"\n  --- Cost per Execution ---")
    print(f"  Input Cost:                  {format_currency((avg_input_tokens / 1000) * model['input'])}")
    print(f"  Output Cost:                 {format_currency((avg_output_tokens / 1000) * model['output'])}")
    print(f"  Total Cost per Execution:    {format_currency(cost_per_execution)}")

    print(f"\n  --- Monthly Cost per User ---")
    print(f"  Executions/User/Month:       {executions_per_user_per_month:,.0f}")
    print(f"  Compute Cost/User/Month:     {format_currency(compute_cost_per_user_per_month)}")

    print(f"\n  --- Business Projections ({active_users} users) ---")
    print(f"  Total Monthly Compute Cost:  {format_currency(total_monthly_compute)}")
    print(f"  Total Monthly Revenue:       {format_currency(subscription_price * active_users)}")
    print(f"  Net Margin (Revenue-Compute):{format_currency((subscription_price - compute_cost_per_user_per_month) * active_users)}")

    print(f"\n  --- Margin Analysis ---")
    print(f"  Your Subscription Price:     ${subscription_price:.2f}/user/month")
    print(f"  Compute Cost per User:       {format_currency(compute_cost_per_user_per_month)}")
    print(f"  Actual Gross Margin:         {actual_margin:.1f}%")
    print(f"  Your Target Margin:          {target_margin:.0f}%")

    print(f"\n  --- Recommendation ---")
    if actual_margin >= target_margin:
        print(f"  ✅  MARGINS ARE HEALTHY. Your pricing supports a {actual_margin:.1f}% gross margin.")
    else:
        print(f"  ⚠️  MARGIN WARNING. Your current pricing yields only {actual_margin:.1f}% gross margin.")
        print(f"  To hit your {target_margin:.0f}% target, you need to charge at least ${required_price_for_target:.2f}/user/month.")
        print(f"  Suggested price with 20% safety buffer: ${suggested_buffer:.2f}/user/month")
        print(f"\n  Consider these optimizations:")
        print(f"  1. Route simpler steps to a cheaper model (e.g., GPT-4o-mini or Claude Haiku).")
        print(f"  2. Implement prompt caching to reduce repeated input tokens.")
        print(f"  3. Raise the subscription price and anchor against the cost of manual labor.")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
