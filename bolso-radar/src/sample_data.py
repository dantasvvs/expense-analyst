from __future__ import annotations

from datetime import date, timedelta

from src.models import Transaction


def build_sample_transactions() -> list[Transaction]:
    today = date.today()
    base_day = today.replace(day=1)

    return [
        Transaction("receita", "Salario", "Renda", 5200.00, base_day),
        Transaction("despesa", "Aluguel", "Moradia", 1800.00, base_day + timedelta(days=1)),
        Transaction("despesa", "Supermercado", "Alimentacao", 420.35, base_day + timedelta(days=2)),
        Transaction("despesa", "Internet", "Servicos", 120.00, base_day + timedelta(days=3)),
        Transaction("despesa", "Streaming", "Lazer", 39.90, base_day + timedelta(days=4)),
        Transaction("despesa", "Farmacia", "Saude", 87.40, base_day + timedelta(days=5)),
        Transaction("despesa", "Corrida de aplicativo", "Transporte", 42.00, base_day + timedelta(days=6)),
        Transaction("despesa", "Restaurante", "Alimentacao", 74.50, base_day + timedelta(days=8)),
        Transaction("despesa", "Fone Bluetooth", "Tecnologia", 499.90, base_day + timedelta(days=10)),
        Transaction("despesa", "Supermercado extra", "Alimentacao", 610.25, base_day + timedelta(days=12)),
        Transaction("receita", "Freelance", "Renda Extra", 850.00, base_day + timedelta(days=15)),
        Transaction("despesa", "Cinema", "Lazer", 52.00, base_day + timedelta(days=17)),
        Transaction("despesa", "Consulta", "Saude", 250.00, base_day + timedelta(days=18)),
        Transaction("despesa", "Energia", "Servicos", 146.80, base_day + timedelta(days=20)),
    ]
