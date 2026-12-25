import pytest

from src.importer import import_csv


def test_import_csv_file_not_found():
    with pytest.raises(FileNotFoundError):
        import_csv("data/raw/arquivo_inexistente.csv")


def test_import_csv_missing_columns(tmp_path):
    invalid_file = tmp_path / "invalid_transactions.csv"

    invalid_file.write_text(
        "transaction_id,transaction_date,customer_id,category\n"
        "T001,2026-01-05,C001,Electronics\n"
    )

    with pytest.raises(ValueError):
        import_csv(str(invalid_file))