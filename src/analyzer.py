from collections import defaultdict

def summarize(rows):
    totals = defaultdict(lambda: {
        "purchased": 0.0, "sold": 0.0, "unsold": 0.0,
        "purchase_cost": 0.0, "selling_value": 0.0, "days": set()
    })
    for row in rows:
        item = totals[row["vegetable"]]
        item["purchased"] += row["purchased_kg"]
        item["sold"] += row["sold_kg"]
        item["unsold"] += row["unsold_kg"]
        item["purchase_cost"] += row["purchased_kg"] * row["purchase_price_per_kg"]
        item["selling_value"] += row["sold_kg"] * row["selling_price_per_kg"]
        item["days"].add(row["date"])

    return totals

def recommend_purchases(rows, safety_buffer=0.10):
    """
    Recommend a simple average of the most recent up-to-3 observed sales days,
    plus a configurable buffer. This is a transparent baseline, not an ML model.
    """
    if not 0 <= safety_buffer <= 1:
        raise ValueError("Safety buffer must be between 0 and 1.")

    by_vegetable = defaultdict(list)
    for row in rows:
        by_vegetable[row["vegetable"]].append(row)

    recommendations = {}
    for vegetable, entries in by_vegetable.items():
        # Aggregate sales by date so multiple rows on one date do not distort the average.
        daily_sales = defaultdict(float)
        for row in entries:
            daily_sales[row["date"]] += row["sold_kg"]

        recent_dates = sorted(daily_sales)[-3:]
        recent_average = sum(daily_sales[d] for d in recent_dates) / len(recent_dates)
        latest_date = max(row["date"] for row in entries)
        latest_usable_leftover = sum(
            row["unsold_kg"] for row in entries if row["date"] == latest_date
        )
        suggested = max(0.0, recent_average * (1 + safety_buffer) - latest_usable_leftover)
        recommendations[vegetable] = {
            "average_daily_sales": recent_average,
            "latest_usable_leftover": latest_usable_leftover,
            "recommended_kg": suggested,
            "days_used": len(recent_dates),
        }
    return recommendations
