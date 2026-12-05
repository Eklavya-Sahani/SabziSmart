# SabziSmart — Vegetable Demand & Waste Reduction Assistant

SabziSmart is a Python command-line application that helps small vegetable vendors make more informed purchasing decisions. It analyzes recorded vegetable purchases, sales, and unsold stock to estimate how much of each vegetable could be purchased for the next day.

The goal is to help vendors reduce avoidable leftover stock, limit potential financial losses, and make purchasing decisions using their own sales records.

## 1. Problem Statement

Small vegetable vendors often have difficulty estimating how much stock they should purchase for the next day.

- Purchasing too much can result in unsold vegetables and financial losses.
- Purchasing too little can lead to stock shortages and missed sales.
- Demand can vary across vegetables and days.
- Small vendors may not have a simple tool to analyze their previous sales.

During fieldwork at Phusro Sabji Market, I spoke with a vegetable vendor named Santosh. He described difficulties in running his vegetable business and making a good profit.

SabziSmart explores a simple, data-driven way to support this purchasing decision.

## 2. Fieldwork Context

| Detail | Information |
|---|---|
| Market visited | Phusro Sabji Market |
| Person interviewed | Santosh |
| Role | Vegetable vendor |
| Visit date | 3 December and 4 December 2026 |
| Visit time | 7:00 AM – 7:20 AM |
| Permission | Permission for photos and data was given |

### Key observations from the conversation

- The vendor described difficulties in running his vegetable business.
- He mentioned that he was not making a good profit.
- He discussed difficulties related to managing stock and business outcomes.

These points are a summary of the conversation, not verbatim quotations.

See [fieldwork.md](fieldwork.md) for the detailed fieldwork notes and data collection method.

## 3. Project Objectives

- Analyze vegetable-wise purchase and sales records.
- Calculate unsold stock and its estimated purchase cost.
- Identify vegetables with comparatively higher unsold rates.
- Estimate a starting purchase quantity for the next day.
- Provide understandable results through a simple command-line interface.
- Help vendors make better-informed decisions without requiring complex software.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.9+ | Application development |
| CSV | Storing purchase and sales records |
| Python standard library | Data processing and calculations |
| unittest | Testing application functionality |
| Git and GitHub | Version control and project hosting |

No third-party Python packages are required.

## 5. Project Structure

```text
SabziSmart/
│
├── data/
│   └── data.csv
│
├── evidence/
│   ├── phusro-market-photo-1.jpeg
│   └── phusro-market-photo-2.jpeg
│
├── src/
│   └── application source files
│
├── tests/
│   └── application test files
│
├── ai-chats/
│   └── exported AI conversation records
│
├── research.md
├── fieldwork.md
├── reflection.md
├── README.md
├── requirements.txt
├── demo_output.txt
└── .gitignore
```

The exact source filenames are available in the `src/` directory.

## 6. Dataset

The application reads vegetable purchase and sales information from a CSV file.

### CSV columns

```csv
date,vegetable,purchased_kg,sold_kg,unsold_kg,purchase_price_per_kg,selling_price_per_kg
```

| Column | Description |
|---|---|
| date | Date of the recorded transaction |
| vegetable | Name of the vegetable |
| purchased_kg | Quantity purchased in kilograms |
| sold_kg | Quantity sold in kilograms |
| unsold_kg | Quantity remaining unsold in kilograms |
| purchase_price_per_kg | Purchase price per kilogram |
| selling_price_per_kg | Selling price per kilogram |

### Data validation

The application checks the input records and skips invalid rows.

The expected relationship is:

`purchased_kg - sold_kg ≈ unsold_kg`

All quantities are recorded in kilograms, and prices are recorded in INR per kilogram.

### Data provenance

The dataset must contain genuine records personally collected during fieldwork to satisfy the assignment's data collection requirement.



## 7. How SabziSmart Works

The application follows this workflow:

```text
       CSV Dataset
            |
            v
      Read CSV File
            |
            v
       Validate Data
            |
            v
    Analyze Purchases
       and Sales
            |
            v
   Calculate Unsold Stock
            |
            v
 Calculate Average Demand
            |
            v
 Generate Purchase Suggestion
            |
            v
       Display Results
```

### Main calculations

**1. Total unsold quantity**

`Unsold Quantity = Purchased Quantity - Sold Quantity`

**2. Unsold rate**

`Unsold Rate = (Unsold Quantity / Purchased Quantity) × 100`

**3. Estimated value of unsold stock**

`Unsold Stock Value = Unsold Quantity × Purchase Price per kg`

**4. Average sales**

The application calculates average sales across the most recent three recorded dates for each vegetable, or fewer dates when less history is available.

`Average Sales = Total Sales Across Selected Dates / Number of Selected Dates`

**5. Tomorrow's purchase suggestion**

The application adds a configurable safety buffer to average sales and subtracts the latest recorded unsold quantity, assuming that leftover stock is still usable.

`Suggested Purchase = max(0, Average Sales × (1 + Safety Buffer) - Usable Leftover)`

For example, a safety buffer of `0.10` represents 10%.

This is a simple historical-average-based recommendation, not a machine-learning forecast.

## 8. How to Run the Project

### Requirements

- Python 3.9 or newer
- Windows, Linux, or macOS
- No external dependencies required

### Step 1: Clone the repository

```bash
git clone https://github.com/Eklavya-Sahani/SabziSmart.git
```

### Step 2: Open the project directory

```bash
cd SabziSmart
```

### Step 3: Run the application

```bash
python -m src.main --data data/data.csv --buffer 0.10
```

### Step 4: Try a different safety buffer

For a 20% safety buffer:

```bash
python -m src.main --data data/data.csv --buffer 0.20
```

The application displays overall statistics, vegetable-wise insights, and suggested purchase quantities.

## 9. Example Output

The following is an example from the demonstration dataset. It is not evidence of actual vendor transactions.

```text
========== SABZISMART ==========
Vegetable Demand & Waste Reduction Assistant
Rows read: 24 | Valid: 24 | Invalid: 0

========== OVERALL SUMMARY ==========
Total purchased : 661.00 kg
Total sold      : 564.00 kg
Total unsold    : 97.00 kg
Estimated value of unsold stock at purchase cost: Rs. 2,170.00

========== VEGETABLE-WISE INSIGHTS ==========
Onion           | Sold: 190.00 kg | Unsold: 26.00 kg | Unsold rate: 12.0%
Potato          | Sold: 225.00 kg | Unsold: 39.00 kg | Unsold rate: 14.8%
Tomato          | Sold: 149.00 kg | Unsold: 32.00 kg | Unsold rate: 17.7%

========== TOMORROW'S PURCHASE SUGGESTION ==========
Safety buffer: 10%

Onion           | Avg sales: 95.00 kg | Usable leftover: 13.00 kg | Buy: 91.50 kg
Potato          | Avg sales: 112.50 kg | Usable leftover: 20.00 kg | Buy: 103.75 kg
Tomato          | Avg sales: 74.50 kg | Usable leftover: 16.00 kg | Buy: 65.95 kg

IMPORTANT
- Suggestions are simple historical averages, not guaranteed forecasts.
- The tool assumes all recorded unsold stock is usable.
- Remove spoiled stock from usable inventory.
- Verify recommendations with the vendor before purchasing.
=======================================
```

Actual output may differ when the dataset is replaced with genuine fieldwork records.

## 10. Testing

The project includes unit tests for important calculations and input validation.

Run the tests using:

```bash
python -m unittest discover -s tests -v
```

Example test result:

```text
test_invalid_buffer ... ok
test_recommendation_accounts_for_leftover ... ok
test_summary_totals ... ok

Ran 3 tests

OK
```

## 11. Limitations

SabziSmart is an initial decision-support prototype. It has several limitations:

- It uses a short historical sales average and may not predict sudden demand changes.
- It assumes unsold stock is still usable unless spoiled stock is separately excluded.
- It does not account for weather conditions.
- It does not account for festivals, holidays, or local events.
- It does not consider sudden changes in market prices.
- It assumes that recorded purchase and sales quantities are accurate.
- It does not account for supplier availability or purchasing constraints.
- Its suggestions are not guaranteed to prevent waste or stock shortages.

The vendor should always verify the recommendation before making a purchase.

## 12. Future Improvements

Possible improvements include:

- Add a simple web interface for vendors.
- Support multiple vendors and historical records.
- Track spoiled and usable leftover stock separately.
- Include market price changes in purchasing decisions.
- Add weekday and seasonal demand analysis.
- Generate daily and weekly reports.
- Explore more advanced forecasting after collecting sufficient reliable data.

## 13. Fieldwork Evidence

Fieldwork documentation and supporting photographs are maintained in the repository.

- [Fieldwork notes](fieldwork.md)
- [Research notes](research.md)
- [Reflection](reflection.md)


## 14. AI Usage

AI tools were used for assistance during development, debugging, documentation, and understanding implementation details.

Relevant AI conversation exports are maintained in the `ai-chats/` directory. The project implementation, data collection, testing, and final explanations should be reviewed and understood by the author.

## 15. Author

**Eklavya Sahani**

GitHub: https://github.com/Eklavya-Sahani

Project: https://github.com/Eklavya-Sahani/SabziSmart

---

**SabziSmart — Turning simple vegetable sales records into more informed purchasing decisions.**
