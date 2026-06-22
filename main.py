from engine import FinanceEngine
from analyzer import LocalAIAnalyzer
from config import DATA_FILE_PATH, OLLAMA_MODEL, OLLAMA_HOST


def main():
    print("=== Financial Tracker (CSV Native Edition) Initialized ===")
    
    # Initialize our separated layers
    engine = FinanceEngine(storage_path=DATA_FILE_PATH)
    analyzer = LocalAIAnalyzer(OLLAMA_MODEL, OLLAMA_HOST)  # Change to your local model if needed

    if not engine.transactions:
        print("No transactions found! Please place 'transactions.csv' in the 'data/' folder.")
        return

    # 1. Execute Offline Local Logic
    balance = engine.get_current_balance()
    income = engine.get_total_income()
    spend = engine.get_total_spend()
    breakdown = engine.get_expense_breakdown()

    print(f"\n[OFFLINE CALCULATION]")
    print(f"Current Balance: ${balance:.2f}")
    print(f"Total Income:    ${income:.2f}")
    print(f"Total Expenses:  ${spend:.2f}")
    print("\nExpense Breakdown (Top to Bottom):")
    for label, amt in breakdown.items():
        print(f"  {label}: ${amt:.2f}")

    # 2. Execute Local AI Analysis Layer
    print("\n[LOCAL AI ANALYSIS] Querying Ollama...")
    insights = analyzer.analyze_spending(balance, income, spend, breakdown)
    print("\nAI Analyst Insights:")
    print(insights)

if __name__ == "__main__":
    main()