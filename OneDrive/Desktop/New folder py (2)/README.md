# Company Profit Analysis Dashboard

This project calculates company profit using the formula:
**Profit = Sales × Number of Product - Cost of All Product**

## Features

- 📊 Interactive dashboard with multiple visualizations
- 💰 Profit calculation for multiple products
- 📈 Visual analysis including bar charts, pie charts, and scatter plots
- 📋 Summary tables and data export functionality

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

1. Open the Jupyter notebook:
```bash
jupyter notebook profit_analysis.ipynb
```

2. Run all cells to:
   - Generate sample company data
   - Calculate profit for each product
   - Display interactive dashboard
   - Export results to CSV

## Formula Explanation

For each product:
- **Sales** = Sales Price Per Unit
- **Number of Product** = Number of Products Sold
- **Cost of All Product** = Cost Per Unit × Number of Products Sold

**Profit** = (Sales Price Per Unit × Number of Products Sold) - (Cost Per Unit × Number of Products Sold)

## Dashboard Components

1. **Profit by Product**: Bar chart showing profit for each product
2. **Sales vs Cost Comparison**: Side-by-side comparison
3. **Profit Margin %**: Profitability percentage for each product
4. **Overall Summary**: Gauge indicator showing total company profit
5. **Profit Distribution**: Pie chart showing profit contribution
6. **Sales vs Cost Analysis**: Scatter plot with break-even line

## Output

The notebook generates:
- Console output with detailed profit analysis
- Interactive Plotly visualizations
- CSV export file: `profit_analysis_results.csv`

