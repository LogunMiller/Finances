from dataclasses import dataclass, asdict

@dataclass
class Transaction:
    date: str
    description: str
    type: str
    amount: float
    current_balance: float
    status: str
    label: str

    def to_dict(self):
        return asdict(self)

    @classmethod
    def from_dict(cls, data):
        # Safely converts CSV strings to the correct Python data types
        return cls(
            date=data.get('Date', ''),
            description=data.get('Description', ''),
            type=data.get('Type', ''),
            amount=float(data.get('Amount', 0.0)),
            current_balance=float(data.get('Current balance', 0.0)),
            status=data.get('Status', ''),
            label=data.get('Label', 'Uncategorized')
        )