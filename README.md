# 🛡️ Fraud Rule Intelligence Platform
### End-to-End Fraud Detection, Rule Deployment & Performance Optimization

[![Live Dashboard](https://img.shields.io/badge/Live%20Dashboard-Streamlit-red?logo=streamlit)](https://fraud-rule-management-system-kksinaqnfhpn4euax29dke.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive%20Charts-3F4F75?logo=plotly)](https://plotly.com/)

## 🚀 Project Overview

The **Fraud Rule Intelligence Platform** is an end-to-end fraud analytics project designed to demonstrate how transaction monitoring rules can be developed, backtested, evaluated, optimized, and deployed through a simulated rule management lifecycle.

The platform focuses on identifying suspicious transaction patterns, evaluating fraud detection effectiveness, reducing false positives, and measuring the trade-off between fraud detection and customer friction.

It uses the PaySim synthetic financial transaction dataset and provides an interactive Streamlit dashboard to explore rule performance and optimization results.

**Live Dashboard:**  
https://fraud-rule-management-system-kksinaqnfhpn4euax29dke.streamlit.app/

## Project Notebook

The complete Python implementation, including dataset analysis, fraud rule development, backtesting, threshold optimization, and performance evaluation, is available here:

📓 [Fraud Rule Development & Deployment – Jupyter Notebook](https://github.com/myStudio-prog/Fraud-Rule-Management-System/blob/main/Fraud_Rule_Development_%26_Deployment.ipynb)

## 🎯 Project Objectives

- Analyze transaction data to identify suspicious patterns.
- Perform root cause analysis (RCA) on fraudulent transactions.
- Develop configurable fraud detection rules.
- Backtest rules against historical transaction data.
- Evaluate precision, recall, false positive rate, and fraud value capture.
- Optimize rule thresholds to balance fraud detection and false positives.
- Simulate rule approval, deployment, and monitoring.
- Visualize performance through an interactive dashboard.

## 🏗️ Project Architecture

```mermaid
flowchart TD
    A["PaySim Transaction Dataset"] --> B["Data Validation & Exploration"]
    B --> C["Fraud Pattern Analysis & RCA"]
    C --> D["Fraud Rule Development"]
    D --> E["Historical Backtesting"]
    E --> F["Performance Evaluation"]
    F --> G["Threshold Optimization"]
    G --> H["Simulated Rule Deployment"]
    H --> I["Development vs Holdout Evaluation"]
    I --> J["Interactive Streamlit Dashboard"]
```

## ⚙️ Project Modules

### 1. Fraud Pattern Analysis & RCA

Analyzed transaction characteristics to understand differences between fraudulent and genuine transactions.

Key investigation areas:
- Transaction amount distribution.
- Fraud distribution by transaction type.
- Sender and receiver balance movements.
- Fraudulent transaction value patterns.
- Transaction-level anomalies.

**Key observation:** In this PaySim dataset, fraudulent transactions were concentrated in TRANSFER and CASH_OUT transaction types.

### 2. Fraud Rule Development

Developed a configurable rule engine using transaction attributes and balance-related signals.

Initial rules:

| Rule ID | Rule Description |
|---|---|
| R1 | High-value transaction detection |
| R2 | High-risk transaction type detection |
| R3 | Destination balance anomaly detection |

The rules were evaluated individually and collectively to understand their detection coverage and false positive impact.

### 3. Rule Backtesting & Performance Evaluation

Evaluated detection rules against historical transaction labels using:

- True Positives (TP)
- False Positives (FP)
- False Negatives (FN)
- True Negatives (TN)
- Precision
- Recall
- False Positive Rate (FPR)
- F1 Score
- Rule Coverage
- Fraud Value Capture

### 4. Threshold Optimization

Tested multiple transaction amount and anomaly thresholds to understand their impact on detection performance.

The optimization process focused on:
- Improving precision.
- Maintaining meaningful fraud recall.
- Reducing false positive rates.
- Maximizing fraud value capture.

The selected candidate rule used a transaction amount threshold of **1,500,000**, restricted to TRANSFER and CASH_OUT transaction types.

### 5. Simulated Rule Deployment

Implemented an offline rule deployment workflow to demonstrate rule lifecycle management.

| Attribute | Configuration |
|---|---|
| Rule ID | FR-001 |
| Rule Name | HIGH_VALUE_TRANSFER_CASHOUT |
| Version | 1.0 |
| Threshold | 1,500,000 |
| Transaction Types | TRANSFER, CASH_OUT |
| Approval | APPROVED |
| Deployment Status | ACTIVE |
| Deployment Type | SIMULATED |

### 6. Development vs Holdout Evaluation

The dataset was split chronologically to evaluate the selected rule on a separate holdout period.

This helps assess performance under changing transaction and fraud distributions.

## 📊 Key Results

### Final Rule Performance

Selected rule: `HIGH_VALUE_TRANSFER_CASHOUT`

| Metric | Development | Holdout |
|---|---:|---:|
| True Positives | 920 | 1,153 |
| False Positives | 41,192 | 28,586 |
| False Negatives | 2,723 | 3,417 |
| True Negatives | 4,418,752 | 1,865,877 |
| Precision | 2.185% | 3.877% |
| Recall | 25.254% | 25.230% |
| False Positive Rate | 0.924% | 1.509% |
| F1 Score | 0.040 | 0.067 |
| Rule Coverage | 0.943% | 1.566% |
| Fraud Value Capture | 79.635% | 80.762% |

### Key Observations

- Recall remained stable at approximately 25.2% across development and holdout datasets.
- Fraud value capture remained around 80%.
- Holdout precision increased, partly reflecting the higher fraud prevalence in the holdout period.
- False positive rate increased from 0.924% to 1.509%, highlighting the importance of ongoing rule monitoring.
- The selected threshold provides a trade-off between fraud value capture and false positive reduction.

**Important:** The holdout dataset had a higher fraud prevalence than the development dataset. Therefore, the precision improvement should not be interpreted as proof that the rule itself became better.

## 📈 Interactive Dashboard

The Streamlit dashboard provides four sections:

| Dashboard Section | Functionality |
|---|---|
| Overview | Development vs holdout performance |
| Rule Performance | Individual rule metrics and confusion matrix |
| Threshold Optimization | Interactive threshold and performance analysis |
| Rule Deployment | Rule configuration and simulated deployment status |

**Explore the dashboard:**  
[Open Fraud Rule Intelligence Platform](https://fraud-rule-management-system-kksinaqnfhpn4euax29dke.streamlit.app/)

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Evaluation metrics |
| Plotly | Interactive visualizations |
| Streamlit | Interactive dashboard |
| Google Colab | Development environment |
| GitHub | Version control and portfolio |
| PaySim | Synthetic transaction dataset |

## 📂 Repository Structure

```text
Fraud-Rule-Management-System/
│
├── app.py
├── requirements.txt
│
├── rule_performance.csv
├── threshold_optimization.csv
├── combined_optimization.csv
├── development_holdout_comparison.csv
├── deployment_record.csv
├── deployment_config.json
│
└── README.md
```

## ▶️ Run Locally

Clone the repository:

```bash
git clone https://github.com/myStudio-prog/Fraud-Rule-Management-System.git
```

Navigate to the project directory:

```bash
cd Fraud-Rule-Management-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 📚 Dataset

**PaySim — Synthetic Financial Dataset**

The project uses the PaySim dataset, which simulates financial transactions and fraudulent activity.

Dataset source:  
https://www.kaggle.com/datasets/ealaxi/paysim1

The dataset contains approximately 6.36 million transactions and 8,213 fraudulent transactions.

**Dataset limitation:** PaySim is synthetic. Its fields do not provide real-world card declines, device fingerprints, OTP events, or minute-level payment timestamps. The rules in this project are therefore based on available transaction attributes and should not be interpreted as a production-ready fraud detection system.

The `isFraud` field is used as the ground-truth label for evaluation, not as an input to rule conditions.

## 🔍 Future Enhancements

- Add transaction velocity and behavioral monitoring using richer timestamp-level data.
- Introduce configurable rule version history.
- Add automated rule monitoring and performance alerts.
- Explore machine learning-based fraud scoring.
- Compare rule-based detection with machine learning models.
- Extend the dashboard with transaction-level investigation capabilities.

## 👨‍💻 Author

**Naveen Kumar**

Fraud Risk & Analytics Professional | Python | SQL | Machine Learning | Fraud Detection

This project demonstrates practical application of fraud investigation, root cause analysis, rule performance evaluation, threshold optimization, and fraud risk analytics.

---

*Disclaimer: This is an independent portfolio project built using synthetic data. Rule deployment is simulated and is not connected to any live payment processing system.*
