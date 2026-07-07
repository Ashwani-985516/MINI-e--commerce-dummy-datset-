# E-Commerce Sales Analysis

A comprehensive data analysis project for e-commerce sales data with insights into product performance, regional trends, payment methods, and profitability.

## 📋 Project Overview

This project analyzes e-commerce sales data from 2024 to provide business intelligence and actionable insights. It includes data quality checks, sales analysis, visualizations, and profitability reports across different regions, product categories, and payment methods.

## 📁 Project Structure

```
Mini-e commerce/
├── deepr.ipynb                                  # Main analysis notebook with all classes and visualizations
├── analysis.ipynb                              # Additional analysis notebook
├── cleaned_sales_dataset_2024.csv              # Main dataset (cleaned)
├── clean_sales_dataset.py                      # Data cleaning script
├── load_sales_to_sqlite.py                     # Script to load data into SQLite
├── E-Commerce Visualization with Dummy Dataset.twbx  # Tableau workbook
├── README.md                                   # This file
└── outputs/                                    # Generated analysis files
    ├── monthly_profit_trend.csv
    ├── payment_method.csv
    ├── product_profit.csv
    └── region_sales.csv
```

## 📊 Dataset Information

**Source File:** `cleaned_sales_dataset_2024.csv`

**Key Columns:**
- `Order_Date` - Date of the transaction
- `Product_Name` - Name of the product
- `Product_Category` - Category of the product
- `Region` - Geographic region
- `Total_Amount` - Total sale amount
- `Quantity` - Quantity sold
- `Discount_Percent` - Discount percentage applied
- `Payment_Method` - Method of payment
- `Profit` - Profit from the transaction

**Data Quality:**
- ✅ No missing values
- ✅ No duplicate rows
- ✅ Valid date conversions
- ✅ Consistent column naming

## 🔍 Analysis Features

The main analysis notebook (`deepr.ipynb`) includes the following classes and analyses:

### Data Quality & Reporting
- **DataQualityReport** - Comprehensive data quality metrics
- Null values, duplicates, and date conversion error detection

### Sales Analysis
- **sales_analysis** - Sales trends over time and by category
- Top products by sales volume
- **SalesVisualization** - Visual representations of top products

### Product Analysis
- **TopSalesAnalysis** - Top-performing products by region and category
- **MinMaxSalesAnalysis** - Min/max sales insights by region and category

### Discount Analysis
- **DiscountAnalysis** - Average discounts by product and region
- **DiscountVisualization** - Visual analysis of discounted products

### Payment Methods
- **PaymentMethodAnalysis** - Payment method distribution
- **PaymentMethodVisualization** - Visual insights on payment patterns
- **PaymentMethodRegionVisualization** - Regional payment method analysis

### Profitability
- **ProfitAnalysis** - Profit metrics by payment method, region, and category
- **MinMaxProfitAnalysis** - Profit ranges by region and category
- **MinMaxProductSalesProfitVisualization** - Product-level profit analysis

### Summary Analysis
- **SalesDatasetAnalysis** - Integrated analysis combining all metrics

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Required packages: pandas, numpy, matplotlib, seaborn

### Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "Mini- e commerce"
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install pandas numpy matplotlib seaborn
   ```

### Running the Analysis

1. **Open the main notebook:**
   ```bash
   jupyter notebook deepr.ipynb
   ```

2. **Run all cells** to execute the complete analysis and generate visualizations

3. **For data cleaning:**
   ```bash
   python clean_sales_dataset.py
   ```

4. **For SQLite loading:**
   ```bash
   python load_sales_to_sqlite.py
   ```

## 📈 Key Insights Generated

The analysis provides:

✅ **Sales Performance** - Top products, sales trends, category performance  
✅ **Regional Analysis** - Sales and profit distribution across regions  
✅ **Payment Trends** - Most popular payment methods by region/category  
✅ **Discount Impact** - Average discounts and their distribution  
✅ **Profitability** - Profit margins by product, region, and payment method  
✅ **Min/Max Analysis** - Performance ranges and outliers  

## 📊 Visualization Types

- Bar charts for category and product comparisons
- Time series plots for trend analysis
- Pie charts for distribution analysis
- Multi-dimensional visualizations by region, category, and payment method

## 🔧 Troubleshooting

**Issue: Column name errors**
- Ensure you're using the correct column names: `Total_Amount`, `Product_Category`, `Product_Name`, `Payment_Method`, `Profit`, `Discount_Percent`, etc.

**Issue: Date conversion errors**
- The code uses `errors='coerce'` to handle invalid dates safely

**Issue: Missing visualizations**
- Ensure matplotlib and seaborn are installed and Jupyter is configured for display

## 📝 Notes

- All analysis is performed on the cleaned dataset (`cleaned_sales_dataset_2024.csv`)
- Visualizations are generated inline in the notebook
- Data is grouped by combinations of Region, Product_Category, and other dimensions
- Profit calculations are based on the existing `Profit` column in the dataset

## 🤝 Contributing

To extend this analysis:
1. Add new analysis classes following the existing patterns
2. Implement visualization methods for new metrics
3. Test with the existing dataset
4. Document changes in this README

## 📄 License

This project is for educational and business intelligence purposes.

---

**Last Updated:** July 2024  
**Dataset Period:** 2024  
**Status:** Active Analysis
