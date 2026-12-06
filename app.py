
import streamlit as st
import pandas as pd
import plotly.express as px
import json
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Fraud Rule Intelligence Platform",
    page_icon="🛡️",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "fraud_dashboard_data"

# --------------------------------------------------
# LOAD PROJECT DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    performance = pd.read_csv(DATA_DIR / "rule_performance.csv")
    comparison = pd.read_csv(
        DATA_DIR / "development_holdout_comparison.csv"
    )
    threshold = pd.read_csv(
        DATA_DIR / "threshold_optimization.csv"
    )
    combined = pd.read_csv(
        DATA_DIR / "combined_optimization.csv"
    )
    deployment = pd.read_csv(
        DATA_DIR / "deployment_record.csv"
    )

    with open(DATA_DIR / "deployment_config.json") as f:
        config = json.load(f)

    # Normalize comparison table
    comparison = comparison.rename(
        columns={comparison.columns[0]: "Metric"}
    )

    return (
        performance,
        comparison,
        threshold,
        combined,
        deployment,
        config
    )


try:
    (
        performance,
        comparison,
        threshold,
        combined,
        deployment,
        config
    ) = load_data()

except Exception as e:
    st.error(f"Unable to load dashboard data: {e}")
    st.info("Make sure the fraud_dashboard_data folder is beside app.py.")
    st.stop()


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🛡️ Fraud Rule Intelligence Platform")

st.caption(
    "End-to-End Fraud Detection, Rule Deployment "
    "& Performance Optimization"
)

st.divider()

# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Rule Performance",
        "Threshold Optimization",
        "Rule Deployment"
    ]
)


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.subheader("Fraud Detection Overview")

    holdout = comparison.set_index("Metric")["Holdout"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Holdout Precision",
        f"{holdout['Precision (%)']:.2f}%"
    )

    col2.metric(
        "Holdout Recall",
        f"{holdout['Recall (%)']:.2f}%"
    )

    col3.metric(
        "Fraud Value Capture",
        f"{holdout['Fraud Value Capture (%)']:.2f}%"
    )

    col4.metric(
        "False Positive Rate",
        f"{holdout['FPR (%)']:.2f}%"
    )

    st.divider()

    st.subheader("Development vs Holdout Performance")

    selected_metrics = st.multiselect(
        "Select metrics",
        [
            "Precision (%)",
            "Recall (%)",
            "FPR (%)",
            "Rule Coverage (%)",
            "Fraud Value Capture (%)"
        ],
        default=[
            "Precision (%)",
            "Recall (%)",
            "Fraud Value Capture (%)"
        ]
    )

    chart_data = comparison[
        comparison["Metric"].isin(selected_metrics)
    ].melt(
        id_vars="Metric",
        var_name="Dataset",
        value_name="Performance"
    )

    fig = px.bar(
        chart_data,
        x="Metric",
        y="Performance",
        color="Dataset",
        barmode="group",
        title="Development vs Holdout"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Confusion Matrix Counts")

    confusion = comparison[
        comparison["Metric"].isin(["TP", "FP", "FN", "TN"])
    ].melt(
        id_vars="Metric",
        var_name="Dataset",
        value_name="Count"
    )

    fig2 = px.bar(
        confusion,
        x="Metric",
        y="Count",
        color="Dataset",
        barmode="group"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "The holdout set has a higher fraud prevalence than the "
        "development set. Interpret precision changes in that context."
    )


# --------------------------------------------------
# RULE PERFORMANCE
# --------------------------------------------------

elif page == "Rule Performance":

    st.subheader("Individual Rule Performance")

    st.write(
        "Evaluate each rule using precision, recall, "
        "false positive rate and fraud value capture."
    )

    selected_rule = st.selectbox(
        "Select a rule",
        performance["Rule"].tolist()
    )

    rule = performance[
        performance["Rule"] == selected_rule
    ].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Precision", f"{rule['Precision (%)']:.2f}%")
    col2.metric("Recall", f"{rule['Recall (%)']:.2f}%")
    col3.metric("FPR", f"{rule['FPR (%)']:.2f}%")
    col4.metric(
        "Value Capture",
        f"{rule['Fraud Value Capture (%)']:.2f}%"
    )

    st.divider()

    st.subheader("Confusion Matrix")

    confusion_data = pd.DataFrame({
        "Outcome": ["True Positive", "False Positive",
                    "False Negative", "True Negative"],
        "Count": [
            rule["TP"],
            rule["FP"],
            rule["FN"],
            rule["TN"]
        ]
    })

    fig = px.bar(
        confusion_data,
        x="Outcome",
        y="Count",
        title=f"Classification Results — {selected_rule}"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("All Rules Comparison")

    st.dataframe(
        performance,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# THRESHOLD OPTIMIZATION
# --------------------------------------------------

elif page == "Threshold Optimization":

    st.subheader("Rule Threshold Optimization")

    st.write(
        "Explore how changing thresholds affects fraud detection "
        "performance and false positive rates."
    )

    selected_rule = st.selectbox(
        "Choose rule",
        threshold["Rule"].unique()
    )

    filtered = threshold[
        threshold["Rule"] == selected_rule
    ].sort_values("Threshold")

    metric = st.selectbox(
        "Choose performance metric",
        [
            "Precision (%)",
            "Recall (%)",
            "FPR (%)",
            "F1 Score",
            "Value Capture (%)"
        ]
    )

    fig = px.line(
        filtered,
        x="Threshold",
        y=metric,
        markers=True,
        title=f"{metric} vs Threshold"
    )

    fig.update_layout(
        xaxis_title="Transaction Amount Threshold",
        yaxis_title=metric
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Threshold Results")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Combined Rule Optimization")

    st.dataframe(
        combined,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# RULE DEPLOYMENT
# --------------------------------------------------

elif page == "Rule Deployment":

    st.subheader("Rule Deployment Management")

    st.write(
        "Simulated deployment record for the selected fraud rule."
    )

    st.dataframe(
        deployment,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Active Rule Configuration")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Amount Threshold", f"{config['threshold']:,}")

        st.write("**Transaction Types**")

        for transaction_type in config["transaction_types"]:
            st.write(f"- {transaction_type}")

    with col2:
        st.write("**Rule Configuration**")
        st.json(config)

    st.success(
        "Rule FR-001 has an APPROVED status and is marked ACTIVE "
        "in this simulated deployment."
    )

    st.caption(
        "This is an offline portfolio simulation, "
        "not a live payment gateway deployment."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Fraud Rule Intelligence Platform | "
    "Built with Python, Pandas, Plotly and Streamlit | "
    "Dataset: PaySim (Synthetic)"
)
