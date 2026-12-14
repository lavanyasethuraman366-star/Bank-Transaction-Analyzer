from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from sklearn.ensemble import IsolationForest

st.set_page_config(
    page_title="Bank Transaction Analyzer",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent
REQUIRED = [
    "transaction_id", "customer_id", "transaction_date", "transaction_type",
    "amount_inr", "account_type", "transaction_channel",
    "merchant_category", "transaction_status", "city"
]

COLORS = {
    "bg": "#07121F",
    "panel": "#0E1B2B",
    "panel_2": "#11243A",
    "card": "#12283F",
    "border": "rgba(255,255,255,0.08)",
    "text": "#E8F0F8",
    "muted": "#99AABD",
    "accent": "#13C2C2",
    "accent_2": "#4F8CFF",
    "accent_3": "#F59E0B",
    "danger": "#F43F5E",
    "success": "#10B981",
    "purple": "#8B5CF6"
}

PALETTE = [
    COLORS["accent"], COLORS["accent_2"], COLORS["accent_3"],
    COLORS["danger"], COLORS["purple"], COLORS["success"]
]

st.markdown(f"""
<style>
    .stApp {{
        background: radial-gradient(circle at top left, #102842 0%, {COLORS['bg']} 45%, #050C15 100%);
        color: {COLORS['text']};
    }}
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0B1726 0%, #091321 100%);
        border-right: 1px solid {COLORS['border']};
    }}
    [data-testid="stSidebar"] * {{
        color: {COLORS['text']};
    }}
    .block-container {{
        padding-top: 1.4rem;
        padding-bottom: 1.5rem;
    }}
    h1, h2, h3 {{ color: {COLORS['text']}; }}
    .hero {{
        background: linear-gradient(120deg, #0D2340 0%, #0F5E74 55%, #16A4A8 100%);
        border-radius: 24px;
        padding: 32px 34px;
        color: white;
        border: 1px solid rgba(255,255,255,0.12);
        box-shadow: 0 18px 50px rgba(0,0,0,0.28);
        margin-bottom: 18px;
    }}
    .hero h1 {{
        margin: 0;
        font-size: 2.45rem;
        font-weight: 800;
        color: white;
        letter-spacing: -0.02em;
    }}
    .hero p {{
        margin: 0.55rem 0 0 0;
        font-size: 1rem;
        color: rgba(255,255,255,0.88);
    }}
    .section-title {{
        font-size: 1.08rem;
        font-weight: 700;
        color: {COLORS['text']};
        margin: 0.3rem 0 0.7rem 0;
    }}
    .metric-card {{
        background: linear-gradient(180deg, #10233A 0%, #0F1E31 100%);
        border: 1px solid {COLORS['border']};
        border-radius: 18px;
        padding: 18px 18px 16px 18px;
        box-shadow: 0 10px 24px rgba(0,0,0,0.18);
        min-height: 118px;
    }}
    .metric-label {{
        color: {COLORS['muted']};
        font-size: 0.94rem;
        margin-bottom: 10px;
        font-weight: 600;
    }}
    .metric-value {{
        color: white;
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.05;
        margin-bottom: 6px;
    }}
    .metric-sub {{
        color: #82E8DF;
        font-size: 0.82rem;
    }}
    .panel {{
        background: linear-gradient(180deg, #0E1A29 0%, #0B1624 100%);
        border: 1px solid {COLORS['border']};
        border-radius: 20px;
        padding: 12px 12px 4px 12px;
        box-shadow: 0 10px 24px rgba(0,0,0,0.18);
    }}
    .info-strip {{
        background: rgba(19,194,194,0.12);
        border: 1px solid rgba(19,194,194,0.18);
        border-radius: 16px;
        padding: 11px 14px;
        color: #D8F6F3;
        margin-bottom: 12px;
        font-size: 0.92rem;
    }}
    .small-note {{
        color: {COLORS['muted']};
        font-size: 0.86rem;
    }}
    [data-testid="stMetric"] {{
        background: transparent;
        border: none;
        padding: 0;
    }}
    div[data-baseweb="select"] > div,
    div[data-baseweb="popover"] > div,
    .stDateInput > div > div,
    .stMultiSelect > div > div,
    .stSelectbox > div > div {{
        background-color: #0F1B2B !important;
        border: 1px solid {COLORS['border']} !important;
        border-radius: 12px !important;
        color: white !important;
    }}
    .stDownloadButton button, .stButton button {{
        background: linear-gradient(90deg, #0EA5A5, #2563EB);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 700;
    }}
    .stDataFrame, [data-testid="stDataFrame"] {{
        border-radius: 14px;
        overflow: hidden;
    }}
    div[role="radiogroup"] {{
        gap: 0.35rem;
    }}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(path_str, modified_time):
    df = pd.read_csv(path_str)
    missing = set(REQUIRED) - set(df.columns)
    if missing:
        raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
    df = df.copy()
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
    df["amount_inr"] = pd.to_numeric(df["amount_inr"], errors="coerce")
    df = df.dropna(subset=["transaction_date", "amount_inr", "transaction_id", "customer_id"])
    df = df[df["amount_inr"] > 0].copy()
    df["transaction_id"] = df["transaction_id"].astype(str)
    df["customer_id"] = df["customer_id"].astype(str)
    for col in ["transaction_type", "account_type", "transaction_channel", "merchant_category", "transaction_status", "city"]:
        df[col] = df[col].astype(str).str.strip()
    df = df.sort_values("transaction_date").reset_index(drop=True)
    return df


def resolve_dataset():
    paths = [
        ROOT / "Bank_Transaction_Analyzer_Final_Dataset.csv",
        ROOT / "Bank_Transaction_Analyzer_Cleaned_Dataset.csv",
        ROOT / "Bank_Transaction_Analyzer_Raw_Dataset.csv",
    ]
    return next((p for p in paths if p.is_file()), None)


def themed_chart(fig, height=360):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#0D1724",
        font=dict(color=COLORS["text"]),
        margin=dict(l=20, r=20, t=55, b=20),
        height=height,
        legend_title_text="",
        colorway=PALETTE,
    )
    fig.update_xaxes(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zeroline=False)
    st.plotly_chart(fig, use_container_width=True)


def panel_start(title):
    st.markdown(f"<div class='panel'><div class='section-title'>{title}</div>", unsafe_allow_html=True)


def panel_end():
    st.markdown("</div>", unsafe_allow_html=True)


def metric_card(label, value, sub=""):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def make_rfm(success_df):
    ref = success_df["transaction_date"].max() + pd.Timedelta(days=1)
    rfm = success_df.groupby("customer_id").agg(
        Recency=("transaction_date", lambda x: (ref - x.max()).days),
        Frequency=("transaction_id", "nunique"),
        Monetary=("amount_inr", "sum")
    ).reset_index()

    rfm["R_Score"] = pd.qcut(rfm["Recency"].rank(method="first", ascending=False), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["F_Score"] = pd.qcut(rfm["Frequency"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
    rfm["M_Score"] = pd.qcut(rfm["Monetary"].rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)

    a, b, c = rfm["R_Score"], rfm["F_Score"], rfm["M_Score"]
    rfm["Segment"] = np.select(
        [
            (a >= 4) & (b >= 4) & (c >= 4),
            (a >= 3) & (b >= 4),
            (a <= 2) & (b >= 3),
            (a >= 4) & (b <= 2),
            (a <= 2) & (b <= 2),
        ],
        ["Champions", "Loyal Customers", "At Risk", "Recently Active", "Low Activity"],
        default="Regular Customers"
    )
    return rfm


def safe_cr(amount):
    return f"₹{amount/1e7:,.2f} Cr"


dataset_path = resolve_dataset()
if dataset_path is None:
    st.error("Keep Bank_Transaction_Analyzer_Final_Dataset.csv or Bank_Transaction_Analyzer_Cleaned_Dataset.csv in the same folder as app.py.")
    st.stop()

try:
    data = load_data(str(dataset_path), dataset_path.stat().st_mtime_ns)
except Exception as exc:
    st.error(f"Unable to load project dataset: {exc}")
    st.stop()

if data.empty:
    st.warning("The dataset is empty after loading.")
    st.stop()

st.markdown(
    """
    <div class="hero">
        <h1>Bank Transaction Analyzer</h1>
        <p>Financial intelligence · Customer behaviour · Operational performance · Interactive banking dashboard</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown("## 🏦 Dashboard controls")
st.sidebar.caption(f"Auto-loaded dataset: **{dataset_path.name}**")
st.sidebar.caption(f"Available records: **{len(data):,}**")

start_date = data["transaction_date"].min().date()
end_date = data["transaction_date"].max().date()
period = st.sidebar.date_input("Date range", value=(start_date, end_date))
if len(period) != 2:
    st.warning("Please choose both a start date and an end date.")
    st.stop()

filtered = data[data["transaction_date"].between(pd.Timestamp(period[0]), pd.Timestamp(period[1]))].copy()

for col, label in [
    ("city", "City"),
    ("transaction_type", "Transaction type"),
    ("transaction_channel", "Banking channel"),
    ("account_type", "Account type"),
    ("transaction_status", "Status")
]:
    choices = sorted(filtered[col].dropna().astype(str).unique().tolist())
    selected = st.sidebar.multiselect(label, choices)
    if selected:
        filtered = filtered[filtered[col].isin(selected)]

if filtered.empty:
    st.warning("No transactions match the current filters.")
    st.stop()

successful = filtered[filtered["transaction_status"].eq("Success")].copy()

st.markdown("<div class='info-strip'>The dashboard now loads your project dataset automatically and uses a redesigned high-contrast theme for a more professional look.</div>", unsafe_allow_html=True)

nav = st.radio(
    "Navigation",
    [
        "Executive Overview",
        "Financial Trends",
        "Channel & City Performance",
        "Customer Analytics",
        "Anomaly Analysis",
        "Data Explorer",
    ],
    horizontal=True,
    label_visibility="collapsed"
)

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    metric_card("Transactions", f"{len(filtered):,}", "Filtered transaction records")
with k2:
    metric_card("Unique customers", f"{filtered['customer_id'].nunique():,}", "Distinct customer IDs")
with k3:
    metric_card("Successful value", safe_cr(successful['amount_inr'].sum()) if len(successful) else "₹0.00 Cr", "Sum of successful amounts")
with k4:
    success_rate = (len(successful) / len(filtered) * 100) if len(filtered) else 0
    metric_card("Success rate", f"{success_rate:,.2f}%", "Successful transactions share")
with k5:
    avg_success = successful['amount_inr'].mean() if len(successful) else np.nan
    metric_card("Avg. successful value", f"₹{avg_success:,.0f}" if pd.notna(avg_success) else "—", "Average successful amount")

st.markdown("<div class='small-note'>All KPI cards reflect the current filters. Transaction value represents observed transaction amount, not bank revenue or profit.</div>", unsafe_allow_html=True)

if nav == "Executive Overview":
    c1, c2 = st.columns(2)
    with c1:
        panel_start("Transaction volume by type")
        type_counts = filtered["transaction_type"].value_counts().sort_values(ascending=True).reset_index()
        type_counts.columns = ["transaction_type", "Transactions"]
        fig = px.bar(type_counts, x="Transactions", y="transaction_type", orientation="h", color_discrete_sequence=[COLORS["accent"]])
        themed_chart(fig, 380)
        panel_end()
    with c2:
        panel_start("Transaction status")
        status_counts = filtered["transaction_status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]
        fig = px.pie(status_counts, names="Status", values="Count", hole=0.58)
        fig.update_traces(textinfo="percent+label")
        themed_chart(fig, 380)
        panel_end()

    c3, c4 = st.columns(2)
    with c3:
        panel_start("Monthly transaction volume")
        monthly = filtered.resample("MS", on="transaction_date").size().reset_index(name="Transactions")
        fig = px.line(monthly, x="transaction_date", y="Transactions", markers=True)
        fig.update_traces(line=dict(width=3, color=COLORS["accent"]), marker=dict(size=8))
        themed_chart(fig, 360)
        panel_end()
    with c4:
        panel_start("Account type mix")
        acc = filtered["account_type"].value_counts().reset_index()
        acc.columns = ["Account Type", "Transactions"]
        fig = px.bar(acc, x="Account Type", y="Transactions", color="Account Type")
        themed_chart(fig, 360)
        panel_end()

elif nav == "Financial Trends":
    if successful.empty:
        st.info("No successful transactions in the selected filters.")
        st.stop()

    c1, c2 = st.columns(2)
    with c1:
        panel_start("Monthly successful transaction value")
        monthly_value = successful.resample("MS", on="transaction_date")["amount_inr"].sum().reset_index()
        fig = px.area(monthly_value, x="transaction_date", y="amount_inr")
        fig.update_traces(line_color=COLORS["accent"], fillcolor="rgba(19,194,194,0.28)")
        themed_chart(fig, 360)
        panel_end()

    with c2:
        panel_start("Deposits vs withdrawals")
        flow = successful[successful["transaction_type"].isin(["Deposit", "Withdrawal"])].copy()
        if flow.empty:
            st.info("No deposit or withdrawal records in the current selection.")
        else:
            flow["Month"] = flow["transaction_date"].dt.to_period("M").astype(str)
            flow = flow.groupby(["Month", "transaction_type"], as_index=False)["amount_inr"].sum()
            fig = px.bar(flow, x="Month", y="amount_inr", color="transaction_type", barmode="group")
            themed_chart(fig, 360)
        panel_end()

    c3, c4 = st.columns(2)
    with c3:
        panel_start("Transaction amount distribution")
        fig = px.box(successful, x="transaction_type", y="amount_inr", color="transaction_type")
        themed_chart(fig, 360)
        panel_end()
    with c4:
        panel_start("Payment value by merchant category")
        payments = successful[successful["transaction_type"].eq("Payment")].groupby("merchant_category", as_index=False)["amount_inr"].sum()
        payments = payments.sort_values("amount_inr")
        fig = px.bar(payments, x="amount_inr", y="merchant_category", orientation="h", color_discrete_sequence=[COLORS["accent_3"]])
        themed_chart(fig, 360)
        panel_end()

    panel_start("Daily value and moving averages")
    daily = successful.resample("D", on="transaction_date")["amount_inr"].sum().to_frame("Daily Amount")
    daily["7-Day Average"] = daily["Daily Amount"].rolling(7).mean()
    daily["30-Day Average"] = daily["Daily Amount"].rolling(30).mean()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=daily.index, y=daily["Daily Amount"], name="Daily Amount", mode="lines", line=dict(color="rgba(255,255,255,0.35)", width=1.6)))
    fig.add_trace(go.Scatter(x=daily.index, y=daily["7-Day Average"], name="7-Day Average", mode="lines", line=dict(color=COLORS["accent"], width=3)))
    fig.add_trace(go.Scatter(x=daily.index, y=daily["30-Day Average"], name="30-Day Average", mode="lines", line=dict(color=COLORS["accent_3"], width=3)))
    themed_chart(fig, 390)
    panel_end()

elif nav == "Channel & City Performance":
    c1, c2 = st.columns(2)
    with c1:
        panel_start("Banking channel usage")
        channel = filtered["transaction_channel"].value_counts().sort_values(ascending=True).reset_index()
        channel.columns = ["Channel", "Transactions"]
        fig = px.bar(channel, x="Transactions", y="Channel", orientation="h", color_discrete_sequence=[COLORS["accent_2"]])
        themed_chart(fig, 360)
        panel_end()
    with c2:
        panel_start("Top cities by transaction volume")
        city = filtered["city"].value_counts().head(10).sort_values(ascending=True).reset_index()
        city.columns = ["City", "Transactions"]
        fig = px.bar(city, x="Transactions", y="City", orientation="h", color_discrete_sequence=[COLORS["success"]])
        themed_chart(fig, 360)
        panel_end()

    c3, c4 = st.columns(2)
    with c3:
        panel_start("Channel status breakdown (%)")
        channel_status = pd.crosstab(filtered["transaction_channel"], filtered["transaction_status"], normalize="index") * 100
        fig = px.bar(channel_status, barmode="stack")
        themed_chart(fig, 360)
        panel_end()
    with c4:
        panel_start("Successful value by city")
        city_value = successful.groupby("city", as_index=False)["amount_inr"].sum().sort_values("amount_inr", ascending=False).head(10)
        fig = px.bar(city_value, x="amount_inr", y="city", orientation="h", color_discrete_sequence=[COLORS["purple"]])
        themed_chart(fig, 360)
        panel_end()

    panel_start("City performance summary")
    report = filtered.assign(
        success=filtered["transaction_status"].eq("Success"),
        failed=filtered["transaction_status"].eq("Failed")
    ).groupby("city").agg(
        Transactions=("transaction_id", "size"),
        Customers=("customer_id", "nunique"),
        Success_Rate=("success", "mean"),
        Failure_Rate=("failed", "mean")
    )
    report[["Success_Rate", "Failure_Rate"]] = report[["Success_Rate", "Failure_Rate"]] * 100
    report["Successful_Value_INR"] = successful.groupby("city")["amount_inr"].sum().reindex(report.index, fill_value=0)
    st.dataframe(report.sort_values("Successful_Value_INR", ascending=False).round(2), use_container_width=True)
    panel_end()

elif nav == "Customer Analytics":
    if successful.empty:
        st.info("No successful transactions in the selected filters.")
        st.stop()

    rfm = make_rfm(successful)
    c1, c2 = st.columns(2)
    with c1:
        panel_start("RFM customer segments")
        seg = rfm["Segment"].value_counts().sort_values(ascending=True).reset_index()
        seg.columns = ["Segment", "Customers"]
        fig = px.bar(seg, x="Customers", y="Segment", orientation="h", color_discrete_sequence=[COLORS["accent"]])
        themed_chart(fig, 370)
        panel_end()
    with c2:
        panel_start("Customer frequency vs value")
        fig = px.scatter(rfm, x="Frequency", y="Monetary", color="Segment", hover_name="customer_id", opacity=0.75)
        themed_chart(fig, 370)
        panel_end()

    c3, c4 = st.columns(2)
    with c3:
        panel_start("Monthly active customers")
        active = successful.resample("MS", on="transaction_date")["customer_id"].nunique().reset_index(name="Active Customers")
        fig = px.line(active, x="transaction_date", y="Active Customers", markers=True)
        fig.update_traces(line=dict(width=3, color=COLORS["accent"]), marker=dict(size=8))
        themed_chart(fig, 350)
        panel_end()
    with c4:
        panel_start("Customer value concentration (Pareto)")
        vals = rfm["Monetary"].sort_values(ascending=False).reset_index(drop=True)
        pareto = pd.DataFrame({
            "Customers (%)": np.arange(1, len(vals)+1) / len(vals) * 100,
            "Value (%)": vals.cumsum() / vals.sum() * 100
        })
        fig = px.line(pareto, x="Customers (%)", y="Value (%)")
        fig.update_traces(line=dict(width=3, color=COLORS["accent_3"]))
        fig.add_hline(y=80, line_dash="dash", line_color=COLORS["danger"])
        fig.add_vline(x=20, line_dash="dash", line_color=COLORS["danger"])
        themed_chart(fig, 350)
        panel_end()

    panel_start("Segment summary")
    segment_summary = rfm.groupby("Segment").agg(
        Customers=("customer_id", "size"),
        Mean_Recency=("Recency", "mean"),
        Mean_Frequency=("Frequency", "mean"),
        Total_Value_INR=("Monetary", "sum")
    ).round(2).sort_values("Total_Value_INR", ascending=False)
    st.dataframe(segment_summary, use_container_width=True)
    st.download_button("Download RFM report", rfm.to_csv(index=False), "RFM_Customer_Analysis.csv", "text/csv")
    panel_end()

elif nav == "Anomaly Analysis":
    st.markdown("<div class='small-note'>Exploratory amount-based anomaly detection using Isolation Forest. Flagged records are not confirmed fraud.</div>", unsafe_allow_html=True)
    if len(successful) < 20 or successful["amount_inr"].nunique() < 2:
        st.warning("Select at least 20 successful transactions with varying amounts.")
        st.stop()

    threshold = st.slider("Assumed anomaly proportion (%)", min_value=1, max_value=10, value=2) / 100
    risk_df = successful.copy()
    model = IsolationForest(contamination=threshold, random_state=42)
    risk_df["Flag"] = np.where(model.fit_predict(risk_df[["amount_inr"]]) == -1, "Unusual", "Normal")

    c1, c2 = st.columns([1, 3])
    with c1:
        metric_card("Flagged records", f"{int(risk_df['Flag'].eq('Unusual').sum()):,}", f"{threshold*100:.0f}% assumed anomaly share")
    with c2:
        panel_start("Amount anomaly screening")
        fig = px.scatter(
            risk_df,
            x="transaction_date",
            y="amount_inr",
            color="Flag",
            hover_name="transaction_id",
            color_discrete_map={"Normal": COLORS["accent_2"], "Unusual": COLORS["danger"]},
            log_y=True,
        )
        themed_chart(fig, 420)
        panel_end()

    panel_start("Flagged transactions")
    flagged = risk_df[risk_df["Flag"].eq("Unusual")].copy()
    st.dataframe(flagged, use_container_width=True)
    st.download_button("Download flagged transactions", flagged.to_csv(index=False), "Transaction_Anomaly_Report.csv", "text/csv")
    panel_end()

else:
    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card("Loaded rows", f"{len(data):,}", dataset_path.name)
    with c2:
        metric_card("Filtered rows", f"{len(filtered):,}", "Rows after sidebar filters")
    with c3:
        metric_card("Columns", f"{data.shape[1]:,}", "Dataset fields available")

    panel_start("Dataset preview")
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.download_button("Download filtered transactions", filtered.to_csv(index=False), "Filtered_Transactions.csv", "text/csv")
    st.download_button("Download full dataset", data.to_csv(index=False), dataset_path.name, "text/csv")
    panel_end()

st.divider()
st.caption("Bank Transaction Analyzer | Python portfolio dashboard | Synthetic banking dataset | Design refreshed for improved visual contrast")
