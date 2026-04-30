from __future__ import annotations

from src.database import initialize_database
from src.services import TransactionService, ValidationError


def run() -> None:
    initialize_database()
    service = TransactionService()

    print("=" * 50)
    print("BolsoRadar - Diagnostico inteligente de gastos")
    print("=" * 50)

    while True:
        print("\nEscolha uma opcao:")
        print("1. Adicionar transacao")
        print("2. Ver resumo mensal")
        print("3. Detectar gastos atipicos")
        print("4. Ver recomendacoes de economia")
        print("5. Carregar dados de demonstracao")
        print("6. Listar transacoes recentes")
        print("0. Sair")

        option = input("> ").strip()

        try:
            if option == "1":
                _add_transaction_flow(service)
            elif option == "2":
                _monthly_summary_flow(service)
            elif option == "3":
                _unusual_expenses_flow(service)
            elif option == "4":
                _recommendations_flow(service)
            elif option == "5":
                inserted = service.load_sample_data()
                print(f"\n{inserted} transacoes de demonstracao foram carregadas com sucesso.")
            elif option == "6":
                _list_recent_transactions_flow(service)
            elif option == "0":
                print("\nEncerrando o BolsoRadar. Ate a proxima.")
                break
            else:
                print("\nOpcao invalida. Escolha um numero do menu.")
        except ValidationError as exc:
            print(f"\nErro: {exc}")
        except KeyboardInterrupt:
            print("\n\nOperacao cancelada pelo usuario.")
        except Exception as exc:  # pragma: no cover
            print(f"\nOcorreu um erro inesperado: {exc}")


def _add_transaction_flow(service: TransactionService) -> None:
    print("\nNovo lancamento")
    kind = input("Tipo (receita/despesa): ")
    description = input("Descricao: ")
    category = input("Categoria: ")

    raw_amount = input("Valor: ").replace(",", ".").strip()
    try:
        amount = float(raw_amount)
    except ValueError as exc:
        raise ValidationError("Informe um valor numerico valido.") from exc

    transaction_date = input("Data (AAAA-MM-DD ou vazio para hoje): ")
    transaction = service.add_transaction(kind, description, category, amount, transaction_date)
    print(
        f"\nTransacao registrada com sucesso: #{transaction.id} "
        f"{transaction.description} - R$ {transaction.amount:.2f}"
    )


def _monthly_summary_flow(service: TransactionService) -> None:
    year_month = input("\nInforme o mes no formato AAAA-MM: ")
    summary = service.monthly_summary(year_month)

    print(f"\nResumo de {summary['period']}")
    print(f"Receitas: R$ {summary['income']:.2f}")
    print(f"Despesas: R$ {summary['expenses']:.2f}")
    print(f"Saldo:    R$ {summary['balance']:.2f}")
    print(f"Total de lancamentos: {summary['transaction_count']}")

    if summary["top_categories"]:
        print("\nRanking de categorias:")
        for index, (category, total) in enumerate(summary["top_categories"], start=1):
            print(f"{index}. {category}: R$ {total:.2f}")
    else:
        print("\nNenhuma despesa encontrada nesse periodo.")


def _unusual_expenses_flow(service: TransactionService) -> None:
    unusual = service.detect_unusual_expenses()

    if not unusual:
        print("\nNenhum gasto atipico foi identificado ate o momento.")
        return

    print("\nGastos atipicos detectados:")
    for item in unusual:
        transaction = item["transaction"]
        print(
            f"- {transaction.transaction_date} | {transaction.category} | "
            f"{transaction.description} | R$ {transaction.amount:.2f} "
            f"(media: R$ {item['average']:.2f}, limite: R$ {item['threshold']:.2f})"
        )


def _recommendations_flow(service: TransactionService) -> None:
    year_month = input("\nInforme o mes no formato AAAA-MM: ")
    recommendations = service.savings_recommendations(year_month)

    print("\nRecomendacoes:")
    for recommendation in recommendations:
        print(f"- {recommendation}")


def _list_recent_transactions_flow(service: TransactionService) -> None:
    transactions = service.list_recent_transactions()

    if not transactions:
        print("\nNenhuma transacao cadastrada ainda.")
        return

    print("\nTransacoes recentes:")
    for transaction in transactions:
        print(
            f"- #{transaction.id} | {transaction.transaction_date} | "
            f"{transaction.kind} | {transaction.category} | "
            f"{transaction.description} | R$ {transaction.amount:.2f}"
        )
