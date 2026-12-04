import argparse
from pathlib import Path
from src.data_loader import load_sales_data
from src.analyzer import summarize, recommend_purchases

def money(value):
    return f"Rs. {value:,.2f}"

def run(data_path, safety_buffer):
    rows, errors = load_sales_data(data_path)
    totals = summarize(rows)
    recommendations = recommend_purchases(rows, safety_buffer)

    print("\n========== SABZISMART ==========")
    print("Vegetable Demand & Waste Reduction Assistant")
    print(f"Rows read: {len(rows) + len(errors)} | Valid: {len(rows)} | Invalid: {len(errors)}")
    if errors:
        print("\nDATA WARNINGS")
        for error in errors:
            print(" - " + error)

    total_purchased = sum(r["purchased_kg"] for r in rows)
    total_sold = sum(r["sold_kg"] for r in rows)
    total_unsold = sum(r["unsold_kg"] for r in rows)
    estimated_unsold_cost = sum(r["unsold_kg"] * r["purchase_price_per_kg"] for r in rows)

    print("\n========== OVERALL SUMMARY ==========")
    print(f"Total purchased : {total_purchased:.2f} kg")
    print(f"Total sold      : {total_sold:.2f} kg")
    print(f"Total unsold    : {total_unsold:.2f} kg")
    print(f"Estimated value of unsold stock at purchase cost: {money(estimated_unsold_cost)}")

    print("\n========== VEGETABLE-WISE INSIGHTS ==========")
    for vegetable, item in sorted(totals.items()):
        waste_rate = (item["unsold"] / item["purchased"] * 100) if item["purchased"] else 0
        print(
            f"{vegetable:15} | Sold: {item['sold']:7.2f} kg | "
            f"Unsold: {item['unsold']:7.2f} kg | "
            f"Unsold rate: {waste_rate:5.1f}%"
        )

    print("\n========== TOMORROW'S PURCHASE SUGGESTION ==========")
    print(f"Safety buffer: {safety_buffer * 100:.0f}%")
    for vegetable, rec in sorted(recommendations.items()):
        print(
            f"{vegetable:15} | Avg sales: {rec['average_daily_sales']:6.2f} kg | "
            f"Usable leftover: {rec['latest_usable_leftover']:6.2f} kg | "
            f"Buy: {rec['recommended_kg']:6.2f} kg"
        )

    print("\nIMPORTANT")
    print("- Suggestions are simple historical averages, not guaranteed forecasts.")
    print("- The tool assumes all recorded unsold stock is usable; remove spoiled stock from usable inventory.")
    print("- It does not account for weather, festivals, price changes, or sudden demand shifts.")
    print("- Verify recommendations with the vendor before purchasing.")
    print("=======================================\n")
    return 0

def main():
    parser = argparse.ArgumentParser(description="Analyze vegetable sales and suggest tomorrow's purchase quantities.")
    parser.add_argument("--data", default="data/data.csv", help="Path to the sales CSV file.")
    parser.add_argument("--buffer", type=float, default=0.10, help="Safety buffer from 0 to 1 (default: 0.10).")
    args = parser.parse_args()
    try:
        return run(Path(args.data), args.buffer)
    except (FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
