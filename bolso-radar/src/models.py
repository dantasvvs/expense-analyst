from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class Transaction:
    kind: str
    description: str
    category: str
    amount: float
    transaction_date: date
    id: int | None = None

    @property
    def signed_amount(self) -> float:
        return self.amount if self.kind == "receita" else -self.amount
