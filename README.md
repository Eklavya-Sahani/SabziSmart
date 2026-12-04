# SabziSmart — Vegetable Demand & Waste Reduction Assistant

A small Python command-line tool that analyzes a vegetable vendor's recorded purchases, sales, and unsold stock, then suggests a starting purchase quantity for the next day.

## Important data notice

The included `data/data.csv` is **synthetic demonstration data** created only to test the software. It is not fieldwork evidence and must not be represented as real vendor data. Before assignment submission, replace it with at least 20 genuine entries collected by you from your local vendor, and document the collection method in `fieldwork.md`.

## Requirements

- Python 3.9 or newer
- No third-party packages required

## Run

From the project root:

```bash
python -m src.main --data data/data.csv --buffer 0.10
```

`--buffer 0.10` adds a 10% safety buffer to the recent average sales. Try `--buffer 0.20` for 20%.

## CSV format

Required columns:

```csv
date,vegetable,purchased_kg,sold_kg,unsold_kg,purchase_price_per_kg,selling_price_per_kg
```

- Date format: `YYYY-MM-DD`
- Quantities are in kilograms.
- Prices are currency per kilogram (the sample uses INR).
- Each row represents one vegetable on one date.
- `purchased_kg - sold_kg` should approximately equal `unsold_kg`.
- Invalid rows are skipped and reported.

## How the recommendation works

For each vegetable, the tool:
1. Adds sales by date.
2. Calculates average sales across the most recent three recorded dates (or fewer if less history exists).
3. Adds the chosen safety buffer.
4. Subtracts the latest recorded unsold quantity, assuming it is still usable.
5. Floors the recommendation at zero.

This is a transparent baseline heuristic, not machine learning. It is intended as decision support, not an automatic purchasing instruction.

## Example output

Run the command above to see the output generated from the included synthetic demo dataset. Your output will differ when you replace the sample data with your own observations.

## What it gets wrong / limitations

- It assumes recorded unsold stock is still usable. Spoiled stock must be separated from usable leftovers.
- It uses a short historical average and cannot reliably handle sudden demand changes.
- It does not model weekday/weekend effects, weather, festivals, local events, supplier constraints, or price changes.
- It assumes the recorded quantities are accurate.
- It does not guarantee that the vendor will avoid waste or stockouts.

## Test

```bash
python -m unittest discover -s tests -v
```

## Assignment evidence still to add

- Complete `research.md` using two sources you personally read.
- Complete `fieldwork.md` after the real visit and conversation.
- Add two timestamped photos with the vendor's permission under `evidence/`.
- Replace the synthetic CSV with at least 20 genuine entries.
- Write `reflection.md` yourself without AI.
- Record a 3-minute screen demonstration and link it here.
- Export the AI conversations you used into `ai-chats/`.
- Make at least five meaningful commits spread across your workday.
