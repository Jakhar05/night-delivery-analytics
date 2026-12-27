# Zippto Night Owl — Night Delivery Analytics

An end-to-end data analytics project evaluating the demand, profitability, customer behaviour, operational performance and promotional effectiveness of a quick-commerce night delivery launch.

## Live Dashboard

[Launch Night Delivery Intelligence Dashboard](https://night-delivery-intelligence.streamlit.app/)

An interactive Streamlit dashboard providing business insights, financial analysis, operational performance and A/B experiment results.

## Business Objective

Determine whether Zippto should expand, modify or discontinue its night delivery operations using data-driven evidence.

The project focuses on:

- Evaluating night delivery demand and incrementality.
- Assessing unit economics and financial sustainability.
- Understanding customer behaviour and repeat purchases.
- Evaluating operational performance and service quality.
- Measuring the effectiveness of free delivery through A/B testing.
- Developing actionable business recommendations.

## Project Scope

| Parameter | Details |
|---|---|
| Pre-launch period | 3 August – 27 September 2026 |
| Post-launch period | 28 September – 22 November 2026 |
| Cities | Bengaluru, Mumbai, Hyderabad, Gurugram |
| Total stores | 28 |
| Night-enabled stores | 16 |
| Cleaned delivered orders | 316,981 |
| A/B experiment population | 42,000 customers |
| Night operating window | 12 AM – 4 AM IST |

## Key Findings

| Metric | Result |
|---|---:|
| Post-launch delivered orders | 173,726 |
| Night delivery orders | 29,343 |
| Night order share | 16.89% |
| Night GMV | ₹1.39 crore |
| Night contribution loss | ₹7.15 lakh |
| Night contribution per order | -₹24.36 |
| Day contribution per order | ₹94.88 |
| Night customer repeat rate | 85.72% |
| Night on-time delivery rate | 80.31% |
| Night demand before 2 AM | 71.83% |
| Free delivery order frequency uplift | +14.86% |
| Free delivery contribution per customer impact | -33.13% |

## Final Business Recommendation: MODIFY

Night delivery demonstrates meaningful customer demand but remains financially unsustainable under its current operating model.

### Recommended Actions

- Pilot a reduced operating window of 12 AM – 2 AM in Bengaluru and Mumbai.
- Suspend night operations in Hyderabad and Gurugram, subject to verification of avoidable costs.
- Avoid unconditional free delivery.
- Test targeted incentives and minimum basket thresholds.
- Monitor contribution, demand retention, refunds and delivery performance.

The proposed operating model could generate approximately ₹1.15 lakh in contribution over an equivalent eight-week period, assuming proportional fixed-cost savings, unchanged demand within the retained operating window and unchanged per-order economics.

This represents a scenario-based estimate rather than a guaranteed financial outcome.

## Analytical Workflow

### 1. Data Cleaning and Validation

- Exact and non-identical duplicate removal.
- Test-order exclusion.
- Timestamp normalization to IST.
- City name standardization.
- Refund reconciliation.
- Data quality and consistency checks.

### 2. Demand and Business Analysis

- Pre-launch and post-launch comparison.
- Day versus night demand analysis.
- City, store and hourly demand patterns.
- Control-adjusted incrementality analysis.
- Customer segmentation and repeat behaviour.
- Operational performance evaluation.

### 3. Financial and Profitability Analysis

- Order-level unit economics.
- Contribution margin analysis.
- Store-night profitability.
- Break-even demand estimation.
- Fixed and variable cost analysis.
- Scenario modelling and sensitivity analysis.
- Operating window optimization.

### 4. Mandatory Business Questions

Consolidated answers to all 12 mandatory analytical questions covering data quality, demand, profitability, customer behaviour and experimental performance.

### 5. A/B Experiment Analysis

- Sample ratio mismatch testing.
- Baseline balance assessment.
- Customer-level intention-to-treat analysis.
- Statistical hypothesis testing.
- 95% confidence intervals.
- Baseline-adjusted regression.
- Weekly treatment uplift analysis.
- Formal novelty effect testing.

Free delivery significantly increased order frequency but reduced contribution per customer. Treatment uplift also declined significantly over time, consistent with a fading novelty effect.

### 6. Interactive Dashboard

The analytical findings are presented through an interactive Streamlit dashboard.

### 7. Business Decision

Evidence-based recommendations supported by financial modelling, customer behaviour, operational performance and experimental results.

## Dashboard Features

The dashboard consists of four analytical sections:

| Section | Description |
|---|---|
| Executive Overview | Business KPIs, demand trends and city-level performance |
| Demand and Profitability | Unit economics, contribution analysis and profitability drill-down |
| Customer and Operations | Repeat behaviour, delivery performance and operational trends |
| Experiment Readout | A/B experiment results, treatment uplift and statistical significance |

### Interactive Capabilities

- Dynamic KPI cards.
- City-level filtering.
- Day and night filtering.
- Weekly performance filtering.
- Experiment group filtering.
- City-to-store-to-hour drill-down.
- Interactive financial and operational visualizations.
- Statistical confidence intervals.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical calculations |
| SciPy | Statistical hypothesis testing |
| Statsmodels | Regression analysis |
| Matplotlib | Analytical visualizations |
| Seaborn | Statistical visualizations |
| Plotly | Interactive dashboard charts |
| Streamlit | Dashboard development and deployment |
| Jupyter Notebook | Reproducible analytical workflow |
| GitHub | Version control and project hosting |

## Repository Structure

```text
night-delivery-analytics/
│
├── raw_data/
│   ├── orders.csv.gz
│   ├── customers.csv
│   ├── stores.csv
│   ├── riders.csv
│   ├── experiment_assignment.csv
│   ├── cost_rider_by_hour.csv
│   └── cost_sheet.json
│
├── data/
│   ├── dashboard_orders.csv.gz
│   ├── dashboard_fixed_cost.csv
│   └── dashboard_experiment.csv.gz
│
├── assignments/
│   ├── questions.md
│   └── readme.md
│
├── Zippto_Night_Owl_Analysis.ipynb
├── app.py
├── requirements.txt
└── README.md
```

### Directory Description

| File or Directory | Description |
|---|---|
| `raw_data/` | Original datasets provided for the assignment |
| `data/` | Processed datasets used by the Streamlit dashboard |
| `assignments/` | Original assignment documentation and questions |
| `Zippto_Night_Owl_Analysis.ipynb` | Complete analytical solution |
| `app.py` | Streamlit dashboard source code |
| `requirements.txt` | Dashboard dependencies |
| `README.md` | Project documentation |

## Project Architecture

```text
Original Raw Datasets
         │
         ▼
Data Cleaning and Validation
         │
         ▼
Exploratory Data Analysis
         │
         ▼
Business and Financial Analysis
         │
         ▼
A/B Experiment and Statistical Testing
         │
         ▼
Processed Dashboard Datasets
         │
         ▼
Interactive Streamlit Dashboard
         │
         ▼
Business Insights and Recommendations
```

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/Jakhar05/night-delivery-analytics.git
cd night-delivery-analytics
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the Analytical Notebook

Ensure that all original assignment datasets are available inside the `raw_data/` directory.

Install the additional notebook dependencies:

```bash
pip install jupyter statsmodels matplotlib seaborn
```

Launch the notebook:

```bash
jupyter notebook Zippto_Night_Owl_Analysis.ipynb
```

Restart the kernel and execute all cells sequentially to reproduce the complete analytical workflow.

### Step 4: Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard uses the processed datasets available in the `data/` directory and can run independently of the analytical notebook.

## Methodology and Limitations

- GMV represents gross merchandise value before refunds unless explicitly stated otherwise.
- Contribution incorporates merchandise margin, delivery fees, packaging costs, rider costs and applicable night fixed costs.
- Customer repeat rate represents customers placing at least two orders within the selected analysis period.
- A/B experiment analysis includes all assigned customers, including customers with zero orders.
- Shared fixed-cost allocation represents an accounting assumption rather than causal attribution.
- Hourly contribution excludes shared store-night fixed costs.
- Control-adjusted incrementality represents an estimate rather than definitive causal evidence.
- Declining treatment uplift is consistent with a novelty effect but does not establish its underlying mechanism.
- Scenario profitability depends on actual fixed-cost savings, demand retention and stable per-order economics.

## Data Handling

The original assignment datasets are separated from the processed dashboard datasets to preserve data integrity and analytical reproducibility.

The raw orders dataset is stored in lossless gzip format (orders.csv.gz) to accommodate GitHub's browser upload limit. Data integrity was verified against the original CSV, preserving all 340,249 rows and 15 columns.

Original datasets and assignment documentation should only be publicly distributed when authorized by the assignment organizers. Otherwise, they should be retained locally using the specified folder structure.

## Future Improvements

- Conduct a controlled pilot of the optimized night delivery model.
- Test minimum basket thresholds and targeted delivery incentives.
- Develop store-level demand forecasting models.
- Optimize rider allocation and operating costs.
- Investigate the underlying drivers of night delivery refunds.
- Implement automated profitability and operational monitoring.

## Author

**Sunny Kumar**

B.Tech — Mechanical Engineering  
Birla Institute of Technology, Mesra

Developed as part of the Data Analyst (Gen AI) — Build Assignment.
