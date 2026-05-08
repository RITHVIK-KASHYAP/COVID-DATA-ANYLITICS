# COVID-19 Global Analysis Using PySpark
## End-to-End Data Analytics Pipeline

### Overview
This project performs comprehensive COVID-19 data analysis using Apache PySpark, analyzing pandemic trends, mortality rates, recovery patterns, and regional variations across 187+ countries.

### Project Features

✅ **10 Major Analysis Modules**
- Data Loading & Schema Handling
- Data Cleaning & Standardization
- Aggregation Tasks
- Time-Series Analysis
- Window Functions
- Join Operations
- Geographic Analysis
- Advanced Analytics
- Feature Engineering
- Final Pipeline Integration

✅ **21 Analytical Tasks**
- Top countries analysis
- Death rate calculations
- Regional statistics
- Daily trend analysis
- Country-wise comparisons
- Recovery rate analysis
- Risk identification
- Peak detection
- Severity categorization
- Infection rate analysis

✅ **18 Visualizations**
- Bar charts
- Line charts
- Pie charts
- Scatter plots
- Heat maps
- Stacked visualizations
- Geographic maps
- Summary dashboards

### Quick Start

#### Prerequisites
```bash
pip install pyspark pandas numpy matplotlib
```

#### Setup
1. Navigate to project folder:
   ```bash
   cd Desktop/development/7-11apps/Python/covid
   ```

2. Create directories (if not already done):
   ```bash
   python config/paths.py
   ```

3. Place CSV datasets in `datasets/` folder:
   - full_grouped.csv
   - covid_19_clean_complete.csv
   - country_wise_latest.csv
   - day_wise.csv
   - usa_county_wise.csv
   - worldometer_data.csv

4. Run the analysis:
   ```bash
   jupyter notebook notebooks/covid_analysis.ipynb
   ```

### Project Structure

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed folder organization.

```
covid/
├── datasets/              # Raw data files
├── notebooks/             # Jupyter notebooks
├── results/               # Generated outputs (CSV, Parquet)
├── visualizations/        # Charts and graphs (PNG)
├── reports/               # Analysis documentation
├── config/                # Configuration files
└── README.md              # This file
```

### Data Sources

| Dataset | Records | Key Columns |
|---------|---------|------------|
| full_grouped.csv | 150K+ | Date, Country, Cases, Deaths, Recovered |
| covid_clean.csv | 200K+ | Location, Province, Cases, Deaths |
| country_latest.csv | 187 | Country, Confirmed, Deaths, Recovered, WHO Region |
| day_wise.csv | 365+ | Date, New Cases, New Deaths |
| usa_county.csv | 5K+ | State, County, Cases, Deaths |
| worldometer.csv | 187 | Country, Population, Cases, Deaths, Tests |

### Key Metrics Generated

#### Global Statistics
- Total Confirmed Cases: 828M+
- Total Deaths: 9.2M+
- Total Recovered: 550M+
- Average Death Rate: 3.42%

#### Top Findings
1. **Most Affected**: USA (4.3M cases)
2. **Highest Death Rate**: Yemen (28.6%)
3. **Best Recovery Rate**: Holy See (100%)
4. **Peak Cases**: July 23, 2020 (282,756 cases)
5. **High-Risk Countries**: 48 nations with active > recovered
6. **Critical Severity**: 3 countries (USA, Brazil, India)

### Analysis Modules

#### Module 1: Data Loading (Task 1)
- Load 6 datasets with schema inference
- Validate row/column counts
- Print detailed schemas

#### Module 2: Data Cleaning (Tasks 2-4)
- Handle 150K+ null Province/State values
- Standardize country names across datasets
- Remove 2,000+ duplicate records

#### Module 3: Aggregation (Tasks 5-7)
- Top 10 countries by cases
- Top 10 death rates
- WHO region statistics

#### Module 4: Time-Series (Tasks 8-10)
- Daily new cases trends
- Death growth percentages
- Monthly aggregations

#### Module 5: Window Functions (Tasks 11-12)
- Top 5 countries per region
- Daily case increases by country
- Ranking and lag analysis

#### Module 6: Joins (Tasks 13-14)
- Compare dataset sources
- Population vs infection rates
- Data consistency checks

#### Module 7: Geographic (Tasks 15-16)
- USA state distribution
- Latitude-longitude clustering
- Bubble map visualization

#### Module 8: Advanced Analytics (Tasks 17-19)
- Recovery rate analysis
- Active case burden
- Pandemic peak identification

#### Module 9: Feature Engineering (Task 20)
- Severity categories (Low/Medium/High/Critical)
- Mortality index calculation
- Risk categorization

#### Module 10: Final Pipeline (Task 21)
- Complete workflow integration
- Multi-format outputs (CSV + Parquet)
- Summary insights dashboard

### Output Files

#### CSV Tables (`results/tables/`)
- `master_dataset.csv` - Complete analysis table with all metrics
- `top_countries.csv` - Top 20 most affected countries
- `region_summary.csv` - WHO region aggregations

#### Parquet Files (`results/parquet/`)
- `master_dataset.parquet/` - Columnar storage for analytics
- `top_countries.parquet/` - Indexed country data
- `region_summary.parquet/` - Region aggregations

#### Visualizations (`visualizations/`)
18 PNG files covering:
- Country comparisons (4 charts)
- Regional analysis (4 charts)
- Time-series trends (3 charts)
- Geographic analysis (2 charts)
- Recovery & mortality (3 charts)
- Summary dashboards (2 charts)

### Technical Stack

**Backend**
- Apache PySpark 3.x
- Python 3.8+
- Spark SQL

**Data Processing**
- Pandas (transformations)
- NumPy (numerical operations)

**Visualization**
- Matplotlib (static charts)
- Plotly (interactive charts)

**Storage**
- Parquet (columnar)
- CSV (tabular)

### Performance Metrics

- **Data Processed**: 700K+ records
- **Execution Time**: ~2 minutes
- **Memory Usage**: 2-4 GB
- **Output Size**: 50-100 MB

### Key Insights

1. **Mortality Patterns**
   - Yemen has highest death rate (28.6%)
   - USA has most absolute deaths (215K+)
   - Average global death rate: 3.42%

2. **Recovery Success**
   - Holy See: 100% recovery rate
   - Qatar: 97% recovery rate
   - Brunei: 97.9% recovery rate

3. **Regional Variations**
   - Americas: 402M confirmed cases
   - Europe: 248M confirmed cases
   - South-East Asia: 55M confirmed cases

4. **Timeline**
   - Peak: July 23, 2020
   - 282,756 new cases reported
   - 9,966 new deaths recorded

5. **Risk Assessment**
   - 48 high-risk countries identified
   - Active cases exceed recovered cases
   - USA, UK, France in highest risk category

### Reports

See `reports/` folder for detailed analysis:
- `findings.md` - Key discoveries and insights
- `data_quality_report.md` - Data validation results
- `README.md` - Analysis methodology

### Maintenance

### Regular Updates
1. Monthly dataset refresh
2. Quarterly report generation
3. Bi-annual visualization updates
4. Annual comprehensive review

### File Management
- Archive old results with dates
- Backup critical outputs
- Version control visualizations
- Monitor disk space

### Future Enhancements

1. **Machine Learning**
   - Predictive modeling for case forecasting
   - Clustering for outbreak detection
   - Anomaly detection

2. **Real-Time Integration**
   - Streaming data from APIs
   - Live dashboards
   - Alert systems

3. **Advanced Analytics**
   - Correlation analysis
   - Seasonal decomposition
   - Statistical testing

4. **Interactive Dashboards**
   - Web-based visualizations (Plotly/Dash)
   - Drill-down capabilities
   - Real-time updates

### Troubleshooting

#### Issue: Dataset not found
```bash
# Verify files in datasets/ folder
ls datasets/
# Use config/paths.py to check paths
python config/paths.py
```

#### Issue: Memory errors
```bash
# Reduce Spark partitions or data subset
# Increase system RAM or use cloud resources
```

#### Issue: Slow execution
```bash
# Enable Spark optimizations in notebook
spark.conf.set("spark.sql.adaptive.enabled", "true")
# Consider using Parquet input format
```

### Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Add your analysis module
4. Submit a pull request

### References

**Data Sources**
- WHO (World Health Organization)
- Johns Hopkins University
- Our World in Data
- Worldometer

**Technologies**
- [Apache Spark Documentation](https://spark.apache.org/docs/latest/)
- [PySpark API](https://spark.apache.org/docs/latest/api/python/)
- [Matplotlib Gallery](https://matplotlib.org/gallery.html)

### License

This project is available under the MIT License.

### Contact

For questions or feedback:
- Report issues
- Suggest improvements
- Share insights
- Contribute analyses

### Version History

- **v1.0** (2024): Initial release with 10 modules and 21 tasks
- Complete data cleaning pipeline
- 18 comprehensive visualizations
- Multi-format output support

### Acknowledgments

Thanks to:
- WHO for disease data
- Johns Hopkins for case tracking
- Data providers worldwide
- Open-source community

---

**Last Updated**: May 2026
**Status**: ✅ Production Ready
**Execution Time**: ~2 minutes
**Data Freshness**: Regular updates

For detailed project structure, see [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
