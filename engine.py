import csv
import os
from models import Transaction
from config import DATA_FILE_PATH


class FinanceEngine:
    def __init__(self, storage_path=DATA_FILE_PATH):
        self.storage_path = storage_path
        self.transactions = []
        self.load_data()

    def load_data(self):
        if not os.path.exists(self.storage_path):
            print(f"Warning: {self.storage_path} not found.")
            return

        with open(self.storage_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                self.transactions.append(Transaction.from_dict(row))

    def get_current_balance(self) -> float:
        """Returns the most recent balance. Bank CSVs usually list newest first."""
        if not self.transactions:
            return 0.0
        return self.transactions[0].current_balance

    def get_total_income(self) -> float:
        return sum(tx.amount for tx in self.transactions if tx.amount > 0)

    def get_total_spend(self) -> float:
        # Returns the absolute value of all negative transactions
        return abs(sum(tx.amount for tx in self.transactions if tx.amount < 0))

    def get_expense_breakdown(self) -> dict:
        breakdown = {}
        for tx in self.transactions:
            if tx.amount < 0:  # Only categorize expenses for this breakdown
                breakdown[tx.label] = breakdown.get(tx.label, 0.0) + abs(tx.amount)
        
        # Sort the dictionary by highest spend automatically
        return dict(sorted(breakdown.items(), key=lambda item: item[1], reverse=True))