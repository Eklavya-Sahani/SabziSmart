import csv
from datetime import date
from pathlib import Path

REQUIRED_COLUMNS = {
    "date", "vegetable", "purchased_kg", "sold_kg", "unsold_kg",
    "purchase_price_per_kg", "selling_price_per_kg"
}

def load_sales_data(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    rows, errors = [], []
    with path.open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError("CSV is empty or has no header.")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))

        for line_number, raw in enumerate(reader, start=2):
            try:
                row_date = date.fromisoformat(raw["date"].strip())
                vegetable = raw["vegetable"].strip()
                if not vegetable:
                    raise ValueError("vegetable name is empty")

                purchased = float(raw["purchased_kg"])
                sold = float(raw["sold_kg"])
                unsold = float(raw["unsold_kg"])
                purchase_price = float(raw["purchase_price_per_kg"])
                selling_price = float(raw["selling_price_per_kg"])

                values = [purchased, sold, unsold, purchase_price, selling_price]
                if any(value < 0 for value in values):
                    raise ValueError("quantities and prices cannot be negative")
                if sold > purchased:
                    raise ValueError("sold_kg cannot exceed purchased_kg")
                if unsold > purchased:
                    raise ValueError("unsold_kg cannot exceed purchased_kg")
                if abs((purchased - sold) - unsold) > 0.05:
                    raise ValueError("purchased_kg - sold_kg should approximately equal unsold_kg")

                rows.append({
                    "date": row_date,
                    "vegetable": vegetable,
                    "purchased_kg": purchased,
                    "sold_kg": sold,
                    "unsold_kg": unsold,
                    "purchase_price_per_kg": purchase_price,
                    "selling_price_per_kg": selling_price,
                })
            except (ValueError, TypeError, KeyError) as exc:
                errors.append(f"Line {line_number}: {exc}")

    if not rows:
        raise ValueError("No valid data rows found. Check data.csv.")
    return rows, errors
