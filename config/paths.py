# COVID-19 Analysis Project - Path Configuration
# This file centralizes all path definitions for the project

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data directories
DATASETS_DIR = PROJECT_ROOT / "datasets"
RESULTS_DIR = PROJECT_ROOT / "results"
VISUALIZATIONS_DIR = PROJECT_ROOT / "visualizations"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
REPORTS_DIR = PROJECT_ROOT / "reports"
CONFIG_DIR = PROJECT_ROOT / "config"

# Results subdirectories
TABLES_DIR = RESULTS_DIR / "tables"
PARQUET_DIR = RESULTS_DIR / "parquet"

# Dataset file paths
DATASET_PATHS = {
    'full_grouped': DATASETS_DIR / 'full_grouped.csv',
    'covid_clean': DATASETS_DIR / 'covid_19_clean_complete.csv',
    'country_latest': DATASETS_DIR / 'country_wise_latest.csv',
    'day_wise': DATASETS_DIR / 'day_wise.csv',
    'usa_county': DATASETS_DIR / 'usa_county_wise.csv',
    'worldometer': DATASETS_DIR / 'worldometer_data.csv'
}

# Output file paths
OUTPUT_PATHS = {
    'master_dataset_csv': TABLES_DIR / 'master_dataset.csv',
    'top_countries_csv': TABLES_DIR / 'top_countries.csv',
    'region_summary_csv': TABLES_DIR / 'region_summary.csv',
    'master_dataset_parquet': PARQUET_DIR / 'master_dataset.parquet',
    'top_countries_parquet': PARQUET_DIR / 'top_countries.parquet',
    'region_summary_parquet': PARQUET_DIR / 'region_summary.parquet'
}

# Visualization file paths
VISUALIZATION_PATHS = {
    'top_10_cases': VISUALIZATIONS_DIR / 'top_10_countries_cases.png',
    'top_10_death_rate': VISUALIZATIONS_DIR / 'top_10_death_rate.png',
    'who_region_cases': VISUALIZATIONS_DIR / 'who_region_cases.png',
    'who_region_stacked': VISUALIZATIONS_DIR / 'who_region_stacked.png',
    'daily_new_cases': VISUALIZATIONS_DIR / 'daily_new_cases_trend.png',
    'daily_death_growth': VISUALIZATIONS_DIR / 'daily_death_growth_trend.png',
    'monthly_growth': VISUALIZATIONS_DIR / 'monthly_case_growth.png',
    'top_5_per_region': VISUALIZATIONS_DIR / 'top_5_countries_per_region.png',
    'country_daily_increase': VISUALIZATIONS_DIR / 'country_daily_increase.png',
    'population_vs_cases': VISUALIZATIONS_DIR / 'population_vs_cases.png',
    'infection_rate': VISUALIZATIONS_DIR / 'top_10_infection_rate.png',
    'usa_state_dist': VISUALIZATIONS_DIR / 'usa_state_county_distribution.png',
    'geo_clusters': VISUALIZATIONS_DIR / 'geo_case_clusters.png',
    'recovery_rate': VISUALIZATIONS_DIR / 'recovery_rate_analysis.png',
    'high_risk': VISUALIZATIONS_DIR / 'high_risk_countries.png',
    'pandemic_peaks': VISUALIZATIONS_DIR / 'pandemic_peaks.png',
    'severity_dist': VISUALIZATIONS_DIR / 'severity_category_distribution.png',
    'mortality_recovery': VISUALIZATIONS_DIR / 'mortality_recovery_index.png',
    'analytics_summary': VISUALIZATIONS_DIR / 'covid_analytics_summary.png'
}

# Report file paths
REPORT_PATHS = {
    'findings': REPORTS_DIR / 'findings.md',
    'data_quality': REPORTS_DIR / 'data_quality_report.md',
    'readme': REPORTS_DIR / 'README.md'
}

# Create directories if they don't exist
def create_directories():
    """Create all project directories if they don't exist"""
    dirs = [
        DATASETS_DIR,
        RESULTS_DIR,
        TABLES_DIR,
        PARQUET_DIR,
        VISUALIZATIONS_DIR,
        NOTEBOOKS_DIR,
        REPORTS_DIR,
        CONFIG_DIR
    ]
    for directory in dirs:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"✓ Directory ready: {directory}")

# Verify all dataset files exist
def verify_datasets():
    """Check if all required dataset files exist"""
    missing = []
    for name, path in DATASET_PATHS.items():
        if not path.exists():
            missing.append(f"{name}: {path}")
    
    if missing:
        print("⚠ Missing dataset files:")
        for item in missing:
            print(f"  - {item}")
        return False
    else:
        print("✓ All dataset files found")
        return True

# Get file path by key
def get_path(category, key):
    """Get file path by category and key"""
    paths_dict = {
        'dataset': DATASET_PATHS,
        'output': OUTPUT_PATHS,
        'visualization': VISUALIZATION_PATHS,
        'report': REPORT_PATHS
    }
    
    if category in paths_dict and key in paths_dict[category]:
        return paths_dict[category][key]
    else:
        raise KeyError(f"Path not found: {category}.{key}")

# Example usage
if __name__ == "__main__":
    print("COVID-19 Analysis Project - Path Configuration")
    print("=" * 50)
    print(f"\nProject Root: {PROJECT_ROOT}")
    print(f"\nDirectory Structure:")
    print(f"  Datasets: {DATASETS_DIR}")
    print(f"  Results: {RESULTS_DIR}")
    print(f"  Visualizations: {VISUALIZATIONS_DIR}")
    print(f"  Notebooks: {NOTEBOOKS_DIR}")
    print(f"  Reports: {REPORTS_DIR}")
    print(f"\nCreating directories...")
    create_directories()
    print(f"\nVerifying datasets...")
    verify_datasets()
