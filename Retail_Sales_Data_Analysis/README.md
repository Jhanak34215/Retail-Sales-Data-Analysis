# Retail Sales Data Analysis

A beginner-friendly data analytics portfolio project using a **synthetic retail sales dataset**.

## Objective
Analyze sales performance across products, regions, channels and months. The dataset is generated for learning/demo purposes; it is not real company data.

## Tools
- Python
- Pandas
- Matplotlib
- SQLite / SQL
- CSV

## Project workflow
1. Load the sales CSV.
2. Clean missing region values and remove duplicate orders.
3. Create a month field for trend analysis.
4. Load the cleaned data into SQLite.
5. Run SQL aggregations for monthly, product and regional performance.
6. Export summary tables and charts.

## Run it
Install Python 3.10+ and dependencies:

```bash
pip install pandas matplotlib
python analyze_sales.py
```

Run the command from this project folder. Results are saved in `outputs/`.

## Output files
- `key_metrics.csv` — headline KPIs
- `monthly_revenue.csv` — monthly revenue summary
- `product_performance.csv` — revenue and units by product
- `regional_performance.csv` — revenue by region
- `monthly_revenue.png` — monthly trend chart
- `product_revenue.png` — product revenue chart
- `retail_sales.db` — SQLite database created by the script

## Important
This project uses generated sample data. Review the script, run it yourself, and be ready to explain the data-cleaning and SQL steps before listing it as a completed personal project on your resume.
