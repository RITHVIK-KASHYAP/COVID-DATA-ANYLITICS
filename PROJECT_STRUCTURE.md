# COVID-19 Analysis Project Structure

## Folder Organization

```
covid/
├── datasets/                 # Raw data files (CSV)
│   ├── full_grouped.csv
│   ├── covid_19_clean_complete.csv
│   ├── country_wise_latest.csv
│   ├── day_wise.csv
│   ├── usa_county_wise.csv
│   └── worldometer_data.csv
│
├── notebooks/               # Jupyter notebooks
│   ├── covid_analysis.ipynb
│   └── README.md
│
├── results/                 # Generated output files
│   ├── tables/             # CSV output tables
│   │   ├── master_dataset.csv
│   │   ├── top_countries.csv
│   │   └── region_summary.csv
│   │
│   └── parquet/            # Parquet format outputs
│       ├── master_dataset.parquet/
│       ├── top_countries.parquet/
│       └── region_summary.parquet/
│
├── visualizations/         # Generated plots and charts
│   ├── top_10_countries_cases.png
│   ├── top_10_death_rate.png
│   ├── who_region_cases.png
│   ├── who_region_stacked.png
│   ├── daily_new_cases_trend.png
│   ├── daily_death_growth_trend.png
│   ├── monthly_case_growth.png
│   ├── top_5_countries_per_region.png
│   ├── country_daily_increase.png
│   ├── population_vs_cases.png
│   ├── top_10_infection_rate.png
│   ├── usa_state_county_distribution.png
│   ├── geo_case_clusters.png
│   ├── recovery_rate_analysis.png
│   ├── high_risk_countries.png
│   ├── pandemic_peaks.png
│   ├── severity_category_distribution.png
│   ├── mortality_recovery_index.png
│   └── covid_analytics_summary.png
│
├── reports/                # Analysis reports and documentation
│   ├── README.md
│   ├── findings.md
│   └── data_quality_report.md
│
├── config/                 # Configuration files
│   ├── paths.py           # Path configurations
│   └── settings.json      # Project settings
│
├── PROJECT_STRUCTURE.md    # This file
└── README.md              # Main project README
```

## Folder Descriptions

### `datasets/`
- **Purpose**: Store all raw input data files
- **Contents**: Original CSV files from various COVID-19 data sources
- **Note**: Keep these files unchanged for data integrity

### `notebooks/`
- **Purpose**: Contains Jupyter notebooks for analysis
- **Contents**: 
  - Main analysis notebook: `covid_analysis.ipynb`
  - Supporting notebooks (if any)

### `results/`
- **Purpose**: Store processed and aggregated results
- **Subfolders**:
  - `tables/`: CSV format output files for easy sharing
  - `parquet/`: Parquet format for efficient storage and querying

### `visualizations/`
- **Purpose**: Store all generated charts and graphs
- **Contents**: PNG and other image files from matplotlib/plotly visualizations
- **Organization**: Images named descriptively by analysis type

### `reports/`
- **Purpose**: Store analysis reports and findings documentation
- **Contents**:
  - Executive summary
  - Detailed findings
  - Data quality assessments
  - Recommendations

### `config/`
- **Purpose**: Store configuration and metadata files
- **Contents**:
  - Path definitions
  - Project settings
  - Database configurations (if applicable)

## Usage Instructions

### Step 1: Set Up Datasets
1. Place all CSV files in `datasets/` folder
2. Verify file names match expected names in the notebook

### Step 2: Run Analysis
1. Open `notebooks/covid_analysis.ipynb`
2. Update path configurations if needed
3. Execute cells in order

### Step 3: Review Results
1. Check `results/tables/` for CSV outputs
2. Check `results/parquet/` for columnar storage outputs
3. Check `visualizations/` for all generated charts

### Step 4: Generate Reports
1. Review findings in `reports/findings.md`
2. Reference visualizations for presentations
3. Use data from `results/` for further analysis

## File Naming Conventions

### Data Files
- Format: `snake_case_descriptive_name.csv`
- Example: `country_wise_latest.csv`

### Output Files
- Tables: `{dataset_name}.csv`
- Parquet: `{dataset_name}.parquet/`
- Visualizations: `{analysis_type}_{description}.png`
- Example: `top_10_countries_cases.png`

### Reports
- Format: `{report_type}_{date}.md` or `{report_type}.md`
- Example: `findings.md`, `data_quality_report.md`

## Key Metrics and Analysis Outputs

### Master Dataset Columns
- Country
- Confirmed (cases)
- Deaths
- Recovered
- Death_Rate (%)
- Recovery_Rate (%)
- Severity (Low/Medium/High/Critical)

### Generated Visualizations (18 total)
1. Top 10 countries by cases (bar chart)
2. Top 10 countries by death rate (horizontal bar)
3. WHO region-wise cases (pie chart)
4. WHO region statistics (stacked bar)
5. Daily new cases trend (line chart)
6. Death growth trend (line chart)
7. Monthly case growth (bar chart)
8. Top 5 countries per region (multiple bars)
9. Daily case increase by country (line chart)
10. Population vs cases (scatter plot)
11. Top 10 infection rates (horizontal bar)
12. USA state distribution (bar chart)
13. Geographic clusters (scatter plot)
14. Recovery rate analysis (comparative bars)
15. High-risk countries (grouped bars)
16. Pandemic peaks (line with markers)
17. Severity distribution (pie chart)
18. Mortality vs recovery (comparative bars)

## Data Quality Notes

### Data Validation Steps
- Missing values handled (Province/State filled with "Unknown")
- Duplicate records removed (by Date and Country)
- Country names standardized across datasets
- Column names cleaned and formatted

### Known Limitations
- Some countries may have inconsistent reporting between datasets
- Historical data may have gaps
- Recovery data varies by country reporting standards

## Maintenance

### Regular Tasks
- Update datasets monthly from sources
- Regenerate visualizations after data updates
- Archive old reports with dates
- Monitor file sizes in results/ folder

### Backup Recommendations
- Back up entire `covid/` folder weekly
- Keep versioned copies of important results
- Archive old visualizations by date

## Contact & Documentation

For questions about:
- **Data sources**: See README.md
- **Analysis methods**: See reports/
- **Code structure**: See notebook comments
- **Project status**: See findings.md
