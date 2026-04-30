from __future__ import annotations

from collections import defaultdict
from datetime import date, datetime
from statistics import mean, pstdev

from src.database import get_connection
from src.models import Transaction


class ValidationError(ValueError):
    """Erro de validacao para entradas do usuario."""


class TransactionService:
    VALID_KINDS = {"receita", "despesa"}

    def __init__(self, db_path=None) -> None:
        self.db_path = db_path

    def add_transaction(
        self,
        kind: str,
        description: str,
        category: str,
        amount: float,
        transaction_date: str | date,
    ) -> Transaction:
        normalized_kind = kind.strip().lower()
        cleaned_description = description.strip()
        cleaned_category = category.strip()

        if normalized_kind not in self.VALID_KINDS:
            raise ValidationError("O tipo deve ser 'receita' ou 'despesa'.")
        if not cleaned_description:
            raise ValidationError("A descricao nao pode ficar vazia.")
        if not cleaned_category:
            raise ValidationError("A categoria nao pode ficar vazia.")
        if amount <= 0:
            raise ValidationError("O valor deve ser maior que zero.")

        parsed_date = self._parse_date(transaction_date)
        transaction = Transaction(
            kind=normalized_kind,
            description=cleaned_description,
            category=cleaned_category,
            amount=round(float(amount), 2),
            transaction_date=parsed_date,
        )

        with get_connection(self.db_path) as connection:
            cursor = connection.execute(
                """
                INSERT INTO transactions (kind, description, category, amount, transaction_date)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    transaction.kind,
                    transaction.description,
                    transaction.category,
                    transaction.amount,
                    transaction.transaction_date.isoformat(),
                ),
            )
            transaction.id = cursor.lastrowid

        return transaction

    def list_recent_transactions(self, limit: int = 10) -> list[Transaction]:
        with get_connection(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT id, kind, description, category, amount, transaction_date
                FROM transactions
                ORDER BY transaction_date DESC, id DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [self._row_to_transaction(row) for row in rows]

    def monthly_summary(self, year_month: str) -> dict:
        year, month = self._parse_year_month(year_month)
        pattern = f"{year:04d}-{month:02d}-%"

        with get_connection(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT kind, category, amount
                FROM transactions
                WHERE transaction_date LIKE ?
                """,
                (pattern,),
            ).fetchall()

        income = 0.0
        expenses = 0.0
        category_totals: dict[str, float] = defaultdict(float)

        for row in rows:
            amount = float(row["amount"])
            if row["kind"] == "receita":
                income += amount
            else:
                expenses += amount
                category_totals[row["category"]] += amount

        top_categories = sorted(
            category_totals.items(), key=lambda item: item[1], reverse=True
        )

        return {
            "period": f"{year:04d}-{month:02d}",
            "income": round(income, 2),
            "expenses": round(expenses, 2),
            "balance": round(income - expenses, 2),
            "transaction_count": len(rows),
            "top_categories": top_categories,
        }

    def detect_unusual_expenses(self) -> list[dict]:
        with get_connection(self.db_path) as connection:
            rows = connection.execute(
                """
                SELECT id, kind, description, category, amount, transaction_date
                FROM transactions
                WHERE kind = 'despesa'
                ORDER BY transaction_date ASC, id ASC
                """
            ).fetchall()

        transactions = [self._row_to_transaction(row) for row in rows]
        history_by_category: dict[str, list[float]] = defaultdict(list)
        unusual: list[dict] = []

        for transaction in transactions:
            category_history = history_by_category[transaction.category]
            if len(category_history) >= 2:
                avg = mean(category_history)
                deviation = pstdev(category_history) if len(category_history) > 1 else 0.0
                threshold = max(avg * 1.6, avg + deviation * 2)
                if transaction.amount > threshold:
                    unusual.append(
                        {
                            "transaction": transaction,
                            "average": round(avg, 2),
                            "threshold": round(threshold, 2),
                        }
                    )
            category_history.append(transaction.amount)

        return unusual

    def savings_recommendations(self, year_month: str) -> list[str]:
        summary = self.monthly_summary(year_month)
        categories = summary["top_categories"]

        if not categories:
            return ["Nenhuma despesa encontrada no periodo informado."]

        recommendations: list[str] = []
        top_category, top_value = categories[0]
        recommendations.append(
            f"A categoria com maior impacto foi '{top_category}' com R$ {top_value:.2f}."
        )

        if len(categories) > 1:
            runner_up, runner_up_value = categories[1]
            difference = top_value - runner_up_value
            recommendations.append(
                f"Reducao gradual em '{top_category}' pode gerar ate R$ {difference:.2f} a mais do que cortar '{runner_up}'."
            )

        unusual = self.detect_unusual_expenses()
        for item in unusual[-2:]:
            transaction = item["transaction"]
            recommendations.append(
                f"Revise '{transaction.description}' em '{transaction.category}': R$ {transaction.amount:.2f} contra media historica de R$ {item['average']:.2f}."
            )

        if summary["balance"] < 0:
            recommendations.append(
                "O saldo do mes ficou negativo. Priorize revisar categorias variaveis antes de cortar despesas essenciais."
            )
        else:
            recommendations.append(
                "O saldo do mes esta positivo. Considere reservar parte dele para uma meta ou fundo de emergencia."
            )

        return recommendations

    def load_sample_data(self, force: bool = False) -> int:
        from src.sample_data import build_sample_transactions

        with get_connection(self.db_path) as connection:
            count = connection.execute("SELECT COUNT(*) AS total FROM transactions").fetchone()["total"]
        if count and not force:
            raise ValidationError("Ja existem dados cadastrados. Use uma base vazia para carregar a demonstracao.")

        inserted = 0
        for transaction in build_sample_transactions():
            self.add_transaction(
                kind=transaction.kind,
                description=transaction.description,
                category=transaction.category,
                amount=transaction.amount,
                transaction_date=transaction.transaction_date,
            )
            inserted += 1
        return inserted

    @staticmethod
    def _parse_date(value: str | date) -> date:
        if isinstance(value, date):
            return value
        cleaned_value = value.strip()
        if not cleaned_value:
            return date.today()
        try:
            return datetime.strptime(cleaned_value, "%Y-%m-%d").date()
        except ValueError as exc:
            raise ValidationError("A data deve estar no formato AAAA-MM-DD.") from exc

    @staticmethod
    def _parse_year_month(value: str) -> tuple[int, int]:
        try:
            parsed = datetime.strptime(value.strip(), "%Y-%m")
        except ValueError as exc:
            raise ValidationError("O periodo deve estar no formato AAAA-MM.") from exc
        return parsed.year, parsed.month

    @staticmethod
    def _row_to_transaction(row) -> Transaction:
        return Transaction(
            id=row["id"],
            kind=row["kind"],
            description=row["description"],
            category=row["category"],
            amount=float(row["amount"]),
            transaction_date=datetime.strptime(row["transaction_date"], "%Y-%m-%d").date(),
        )
