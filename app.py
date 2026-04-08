import streamlit as st
import pandas as pd
import numpy as np
from scipy.stats import norm
from io import BytesIO
import matplotlib.pyplot as plt

# ==========================================================
# SUPPLIFY FINAL+
# Premium Final UI + Tabs + Best Styling + Managerial Narrative
# ==========================================================

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Supplify | Daily Inventory Control Tower",
    layout="wide",
    page_icon="📦"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>
.main {
    background-color: #F8FAFC;
}

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 2rem;
    max-width: 1350px;
}

/* Brand strip */
.brand-strip {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 14px;
}

.brand-logo {
    width: 46px;
    height: 46px;
    border-radius: 14px;
    background: linear-gradient(135deg, #0F172A, #14B8A6);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 22px;
    font-weight: 800;
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.18);
}

.brand-text {
    font-size: 15px;
    font-weight: 700;
    color: #0F172A;
    background: white;
    padding: 10px 16px;
    border-radius: 999px;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.08);
    border: 1px solid #E2E8F0;
}

/* Hero */
.hero {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 45%, #14B8A6 100%);
    padding: 36px;
    border-radius: 24px;
    color: white;
    margin-bottom: 22px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.18);
}

.hero h1 {
    margin: 0;
    font-size: 48px;
    line-height: 1.08;
    letter-spacing: 0.2px;
}

.hero h3 {
    margin-top: 10px;
    margin-bottom: 8px;
    font-weight: 500;
    font-size: 24px;
    color: #E2E8F0;
}

.hero p {
    margin: 4px 0;
    font-size: 16px;
    color: #E2E8F0;
}

/* Titles */
.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #0F172A;
    margin-top: 16px;
    margin-bottom: 14px;
}

.sub-title {
    font-size: 18px;
    font-weight: 700;
    color: #0F172A;
    margin-top: 8px;
    margin-bottom: 10px;
}

/* KPI cards */
.kpi-card-blue {
    background: linear-gradient(135deg, #EFF6FF, #DBEAFE);
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.10);
    border-left: 7px solid #2563EB;
    margin-bottom: 12px;
    min-height: 118px;
}

.kpi-card-green {
    background: linear-gradient(135deg, #ECFDF5, #D1FAE5);
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 8px 22px rgba(5, 150, 105, 0.10);
    border-left: 7px solid #059669;
    margin-bottom: 12px;
    min-height: 118px;
}

.kpi-card-red {
    background: linear-gradient(135deg, #FEF2F2, #FEE2E2);
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 8px 22px rgba(220, 38, 38, 0.10);
    border-left: 7px solid #DC2626;
    margin-bottom: 12px;
    min-height: 118px;
}

.kpi-card-amber {
    background: linear-gradient(135deg, #FFFBEB, #FEF3C7);
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 8px 22px rgba(217, 119, 6, 0.10);
    border-left: 7px solid #D97706;
    margin-bottom: 12px;
    min-height: 118px;
}

.kpi-label {
    font-size: 14px;
    color: #334155;
    font-weight: 700;
    line-height: 1.4;
}

.kpi-value {
    font-size: 30px;
    font-weight: 800;
    color: #0F172A;
    margin-top: 8px;
    line-height: 1.2;
}

/* Info cards */
.info-card {
    background: white;
    padding: 24px;
    border-radius: 20px;
    box-shadow: 0 8px 22px rgba(15, 23, 42, 0.08);
    margin-bottom: 16px;
    border: 1px solid #E2E8F0;
}

.info-card h4 {
    margin-top: 0;
    margin-bottom: 10px;
    color: #0F172A;
    font-size: 18px;
}

.info-card p, .info-card li {
    color: #334155;
    font-size: 15px;
    line-height: 1.65;
}

/* Alerts */
.alert-box {
    background-color: #FEF2F2;
    border-left: 7px solid #DC2626;
    padding: 18px;
    border-radius: 16px;
    margin: 16px 0;
    color: #7F1D1D;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(220, 38, 38, 0.08);
}

.success-box {
    background-color: #ECFDF5;
    border-left: 7px solid #059669;
    padding: 18px;
    border-radius: 16px;
    margin: 16px 0;
    color: #065F46;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(5, 150, 105, 0.08);
}

.reco-box {
    background: linear-gradient(135deg, #F8FAFC, #EEF2FF);
    border-left: 7px solid #4F46E5;
    padding: 18px;
    border-radius: 16px;
    margin: 18px 0;
    color: #312E81;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.08);
}

.verdict-box {
    background: linear-gradient(135deg, #ECFEFF, #CCFBF1);
    border-left: 7px solid #0D9488;
    padding: 18px;
    border-radius: 16px;
    margin: 18px 0;
    color: #134E4A;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(13, 148, 136, 0.08);
}

.scenario-box {
    background: linear-gradient(135deg, #FFF7ED, #FFEDD5);
    border-left: 7px solid #EA580C;
    padding: 18px;
    border-radius: 16px;
    margin: 18px 0;
    color: #7C2D12;
    font-weight: 700;
    box-shadow: 0 6px 18px rgba(234, 88, 12, 0.08);
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    font-size: 14px;
    margin-top: 42px;
    padding-top: 18px;
    border-top: 1px solid #E2E8F0;
}

.spacer {
    height: 10px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div class="brand-strip">
    <div class="brand-logo">S</div>
    <div class="brand-text">Supplify | Inventory Intelligence Platform</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>Supplify</h1>
    <h3>Daily Inventory Control Tower</h3>
    <p><strong>Budget-Constrained Inventory Exception & Action Recommendation System</strong></p>
    <p>Developed by Chandra Kiran (Final Year Project – Working Model)</p>
</div>
""", unsafe_allow_html=True)

# =========================
# REQUIRED COLUMNS
# =========================
required_columns = [
    "sku_id",
    "item_name",
    "avg_daily_demand",
    "demand_std_dev",
    "lead_time_days",
    "current_stock",
    "service_level",
    "unit_cost",
    "criticality_class",
    "supplier_name",
    "min_order_qty"
]

# =========================
# HELPER FUNCTIONS
# =========================
def format_inr(x):
    return f"₹{x:,.0f}"

def create_demo_template():
    demo_data = {
        "sku_id": ["RM001", "RM002", "RM003", "RM004", "RM005", "RM006", "RM007", "RM008", "RM009", "RM010"],
        "item_name": ["API Powder", "Bottle Caps", "Cartons", "Labels", "Solvent A", "Granules", "Blister Foil", "Syrup Base", "HDPE Bottles", "Active Compound"],
        "avg_daily_demand": [20, 15, 40, 25, 10, 35, 18, 22, 30, 12],
        "demand_std_dev": [5, 3, 8, 6, 2, 7, 4, 5, 9, 3],
        "lead_time_days": [5, 7, 4, 6, 10, 3, 8, 5, 7, 12],
        "current_stock": [80, 150, 100, 90, 200, 50, 70, 110, 120, 60],
        "service_level": [0.95, 0.95, 0.99, 0.95, 0.90, 0.95, 0.99, 0.95, 0.95, 0.99],
        "unit_cost": [500, 2, 15, 1, 300, 50, 25, 80, 12, 1200],
        "criticality_class": ["A", "C", "B", "C", "B", "A", "A", "B", "C", "A"],
        "supplier_name": ["Vendor Alpha", "Vendor Beta", "Vendor Gamma", "Vendor Delta", "Vendor Sigma", "Vendor Alpha", "Vendor Omega", "Vendor Sigma", "Vendor Beta", "Vendor Omega"],
        "min_order_qty": [100, 300, 200, 500, 100, 150, 120, 200, 250, 50]
    }
    return pd.DataFrame(demo_data)

def run_inventory_engine(df_input):
    df = df_input.copy()

    df["criticality_class"] = df["criticality_class"].astype(str).str.upper().str.strip()
    df.loc[~df["criticality_class"].isin(["A", "B", "C"]), "criticality_class"] = "C"

    df["service_level_clipped"] = df["service_level"].clip(0.5001, 0.9999)
    df["z_score"] = norm.ppf(df["service_level_clipped"])

    df["safety_stock"] = df["z_score"] * df["demand_std_dev"] * np.sqrt(df["lead_time_days"])
    df["reorder_point"] = (df["avg_daily_demand"] * df["lead_time_days"]) + df["safety_stock"]
    df["reorder_needed"] = np.where(df["current_stock"] <= df["reorder_point"], "Yes", "No")
    df["stock_gap"] = df["reorder_point"] - df["current_stock"]

    review_period_days = 21
    df["suggested_order_qty"] = np.where(
        df["reorder_needed"] == "Yes",
        np.ceil((df["avg_daily_demand"] * (df["lead_time_days"] + review_period_days)) - df["current_stock"]),
        0
    )
    df["suggested_order_qty"] = df["suggested_order_qty"].clip(lower=0)

    df["stock_risk"] = np.select(
        [
            df["current_stock"] <= df["reorder_point"],
            df["current_stock"] <= (1.2 * df["reorder_point"])
        ],
        ["High", "Medium"],
        default="Low"
    )

    df["inventory_value_at_risk"] = np.where(
        df["reorder_needed"] == "Yes",
        np.maximum(df["stock_gap"], 0) * df["unit_cost"],
        0
    )

    df["priority_rank"] = (
        df["inventory_value_at_risk"]
        .rank(method="dense", ascending=False)
        .astype(int)
    )

    return df

def run_scenario_summary(base_df):
    def scenario_calc(temp_df, scenario_name):
        temp = run_inventory_engine(temp_df)
        return {
            "scenario_name": scenario_name,
            "total_skus": len(temp),
            "reorder_count": (temp["reorder_needed"] == "Yes").sum(),
            "high_risk_count": (temp["stock_risk"] == "High").sum(),
            "medium_risk_count": (temp["stock_risk"] == "Medium").sum(),
            "low_risk_count": (temp["stock_risk"] == "Low").sum(),
            "total_inventory_value_at_risk": round(temp["inventory_value_at_risk"].sum(), 2),
            "total_suggested_order_qty": round(temp["suggested_order_qty"].sum(), 2)
        }

    base_summary = scenario_calc(base_df.copy(), "Base Case")

    demand_df = base_df.copy()
    demand_df["avg_daily_demand"] = demand_df["avg_daily_demand"] * 1.20
    demand_summary = scenario_calc(demand_df, "Demand +20%")

    lead_df = base_df.copy()
    lead_df["lead_time_days"] = np.ceil(lead_df["lead_time_days"] * 1.30)
    lead_summary = scenario_calc(lead_df, "Lead Time +30%")

    service_df = base_df.copy()
    service_df["service_level"] = np.where(service_df["service_level"] < 0.99, 0.99, service_df["service_level"])
    service_summary = scenario_calc(service_df, "Service Level Upgrade")

    scenario_summary = pd.DataFrame([base_summary, demand_summary, lead_summary, service_summary])

    base_reorder = scenario_summary.loc[scenario_summary["scenario_name"] == "Base Case", "reorder_count"].values[0]
    base_high_risk = scenario_summary.loc[scenario_summary["scenario_name"] == "Base Case", "high_risk_count"].values[0]
    base_var = scenario_summary.loc[scenario_summary["scenario_name"] == "Base Case", "total_inventory_value_at_risk"].values[0]
    base_order = scenario_summary.loc[scenario_summary["scenario_name"] == "Base Case", "total_suggested_order_qty"].values[0]

    scenario_summary["new_reorders_vs_base"] = scenario_summary["reorder_count"] - base_reorder
    scenario_summary["new_high_risk_skus_vs_base"] = scenario_summary["high_risk_count"] - base_high_risk
    scenario_summary["additional_value_at_risk_vs_base"] = scenario_summary["total_inventory_value_at_risk"] - base_var
    scenario_summary["additional_order_qty_vs_base"] = scenario_summary["total_suggested_order_qty"] - base_order

    return scenario_summary

def run_v3_logic(df_base, available_procurement_budget):
    df = df_base.copy()

    df["recommended_order_qty"] = np.where(
        df["reorder_needed"] == "Yes",
        np.maximum(df["suggested_order_qty"], df["min_order_qty"]),
        0
    )

    df["order_value_required"] = df["recommended_order_qty"] * df["unit_cost"]

    criticality_map = {"A": 3, "B": 2, "C": 1}
    stock_risk_map = {"High": 3, "Medium": 2, "Low": 1}

    df["criticality_weight"] = df["criticality_class"].map(criticality_map)
    df["reorder_flag_numeric"] = np.where(df["reorder_needed"] == "Yes", 1, 0)
    df["stock_risk_weight"] = df["stock_risk"].map(stock_risk_map)

    df["lead_time_bucket"] = np.select(
        [
            df["lead_time_days"] <= 5,
            (df["lead_time_days"] > 5) & (df["lead_time_days"] <= 10)
        ],
        [1, 2],
        default=3
    )

    df["procurement_priority_score"] = (
        (4 * df["criticality_weight"]) +
        (3 * df["stock_risk_weight"]) +
        (2 * df["reorder_flag_numeric"]) +
        (1 * df["lead_time_bucket"])
    )

    conditions = [
        (df["reorder_needed"] == "Yes") & (df["stock_risk"] == "High") & (df["criticality_class"] == "A"),
        (df["reorder_needed"] == "Yes"),
        (df["reorder_needed"] == "No") & (df["current_stock"] <= (1.2 * df["reorder_point"]))
    ]
    actions = ["Immediate Expedite", "Reorder This Week", "Monitor Closely"]

    df["recommended_action"] = np.select(conditions, actions, default="No Action Needed")

    def get_action_reason(row):
        if row["recommended_action"] == "Immediate Expedite":
            return "Critical A-class SKU below reorder threshold with high stock risk."
        elif row["recommended_action"] == "Reorder This Week":
            return "SKU is below reorder point and requires replenishment in the current cycle."
        elif row["recommended_action"] == "Monitor Closely":
            return "SKU is near reorder threshold and should be reviewed in the next cycle."
        else:
            return "Current stock is sufficiently above reorder threshold."

    df["action_reason"] = df.apply(get_action_reason, axis=1)

    reorder_df = df[df["reorder_needed"] == "Yes"].copy()

    reorder_df = reorder_df.sort_values(
        by=["procurement_priority_score", "inventory_value_at_risk", "criticality_weight"],
        ascending=[False, False, False]
    ).reset_index(drop=True)

    reorder_df["budget_rank"] = np.arange(1, len(reorder_df) + 1)

    remaining_budget = available_procurement_budget
    allocation_status = []

    for _, row in reorder_df.iterrows():
        if remaining_budget >= row["order_value_required"]:
            allocation_status.append("Funded")
            remaining_budget -= row["order_value_required"]
        else:
            allocation_status.append("Deferred")

    reorder_df["budget_allocation_status"] = allocation_status

    df = df.merge(
        reorder_df[["sku_id", "budget_rank", "budget_allocation_status"]],
        on="sku_id",
        how="left"
    )

    df["budget_rank"] = df["budget_rank"].fillna(0).astype(int)
    df["budget_allocation_status"] = df["budget_allocation_status"].fillna("Not Applicable")

    final_columns = [
        "sku_id", "item_name", "supplier_name", "criticality_class",
        "avg_daily_demand", "demand_std_dev", "lead_time_days", "current_stock",
        "service_level", "unit_cost", "min_order_qty",
        "z_score", "safety_stock", "reorder_point", "reorder_needed", "stock_gap",
        "suggested_order_qty", "recommended_order_qty", "order_value_required",
        "stock_risk", "inventory_value_at_risk", "priority_rank",
        "criticality_weight", "reorder_flag_numeric", "stock_risk_weight",
        "lead_time_bucket", "procurement_priority_score",
        "recommended_action", "action_reason",
        "budget_rank", "budget_allocation_status"
    ]

    base_case_v3 = df[final_columns].copy()

    funded_df = base_case_v3[base_case_v3["budget_allocation_status"] == "Funded"].copy()
    deferred_df = base_case_v3[base_case_v3["budget_allocation_status"] == "Deferred"].copy()

    budget_summary = pd.DataFrame([{
        "available_procurement_budget": available_procurement_budget,
        "total_required_procurement_value": round(base_case_v3.loc[base_case_v3["reorder_needed"] == "Yes", "order_value_required"].sum(), 2),
        "funded_procurement_value": round(funded_df["order_value_required"].sum(), 2),
        "deferred_procurement_value": round(deferred_df["order_value_required"].sum(), 2),
        "budget_shortfall": round(max(base_case_v3.loc[base_case_v3["reorder_needed"] == "Yes", "order_value_required"].sum() - available_procurement_budget, 0), 2),
        "budget_surplus": round(max(available_procurement_budget - funded_df["order_value_required"].sum(), 0), 2),
        "funded_sku_count": len(funded_df),
        "deferred_sku_count": len(deferred_df),
        "deferred_critical_a_count": len(deferred_df[deferred_df["criticality_class"] == "A"]),
        "residual_value_at_risk": round(deferred_df["inventory_value_at_risk"].sum(), 2)
    }])

    top_priority_df = base_case_v3[base_case_v3["reorder_needed"] == "Yes"].copy()
    top_priority_df = top_priority_df.sort_values(by="budget_rank", ascending=True)

    deferred_critical_df = deferred_df[deferred_df["criticality_class"] == "A"].copy()
    deferred_critical_df = deferred_critical_df.sort_values(by="inventory_value_at_risk", ascending=False)

    return base_case_v3, budget_summary, funded_df, deferred_df, top_priority_df, deferred_critical_df

def to_excel_download(base_case_v3, scenario_summary, budget_summary, funded_df, deferred_df):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        base_case_v3.to_excel(writer, sheet_name="Base_Case_V3", index=False)
        scenario_summary.to_excel(writer, sheet_name="Scenario_Summary", index=False)
        budget_summary.to_excel(writer, sheet_name="Budget_Allocation_Summary", index=False)
        funded_df.to_excel(writer, sheet_name="Funded_SKUs", index=False)
        deferred_df.to_excel(writer, sheet_name="Deferred_SKUs", index=False)
    return output.getvalue()

def get_scenario_takeaway(scenario_summary):
    scenario_non_base = scenario_summary[scenario_summary["scenario_name"] != "Base Case"].copy()
    worst_row = scenario_non_base.loc[scenario_non_base["additional_value_at_risk_vs_base"].idxmax()]
    return worst_row["scenario_name"], worst_row["additional_value_at_risk_vs_base"]

def get_top_risk_supplier(deferred_df):
    if deferred_df.empty:
        return None, 0
    supplier_summary = deferred_df.groupby("supplier_name")["order_value_required"].sum().sort_values(ascending=False)
    top_supplier = supplier_summary.index[0]
    top_value = supplier_summary.iloc[0]
    return top_supplier, top_value

def get_management_recommendations(summary, deferred_df, scenario_summary):
    recommendations = []

    if summary["deferred_critical_a_count"] > 0:
        a_class_deferred = deferred_df[deferred_df["criticality_class"] == "A"]
        if not a_class_deferred.empty:
            extra_budget = a_class_deferred["order_value_required"].sum()
            recommendations.append(
                f"Increase procurement budget by at least {format_inr(extra_budget)} to fully fund all deferred A-class critical SKUs."
            )

    if not deferred_df.empty:
        top_deferred = deferred_df.sort_values("inventory_value_at_risk", ascending=False).iloc[0]
        recommendations.append(
            f"Prioritize supplier follow-up for {top_deferred['item_name']} ({top_deferred['supplier_name']}) due to the highest deferred inventory exposure."
        )

    worst_scenario, worst_exposure = get_scenario_takeaway(scenario_summary)
    recommendations.append(
        f"Build contingency plans for the {worst_scenario} scenario, which adds approximately {format_inr(worst_exposure)} in extra inventory exposure versus base case."
    )

    return recommendations[:3]

# =========================
# TABS
# =========================
tab_home, tab_about, tab_how, tab_highlights = st.tabs(
    ["🏠 Home", "ℹ️ About", "⚙️ How It Works", "🚀 Project Highlights"]
)

# ==========================================================
# TAB 1 - HOME
# ==========================================================
with tab_home:
    st.markdown('<div class="section-title">Upload Inventory Dataset & Set Budget</div>', unsafe_allow_html=True)

    with st.expander("📌 Demo Flow (For Project Guide / Viva)", expanded=False):
        st.markdown("""
        **How to demonstrate Supplify in front of your guide or panel:**
        1. Download the demo template (optional) to show the required input structure  
        2. Upload the inventory Excel file  
        3. Enter the available procurement budget  
        4. Show the executive summary and daily action dashboard  
        5. Highlight deferred A-class risks and managerial recommendations  
        6. Download the full Excel report  
        """)

    # Demo template download
    demo_df = create_demo_template()
    demo_buffer = BytesIO()
    with pd.ExcelWriter(demo_buffer, engine="openpyxl") as writer:
        demo_df.to_excel(writer, index=False, sheet_name="Supplify_Demo_Template")
    demo_bytes = demo_buffer.getvalue()

    c_demo1, c_demo2 = st.columns([2, 1])

    with c_demo1:
        st.download_button(
            label="📥 Download Demo Input Template",
            data=demo_bytes,
            file_name="supplify_demo_template.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    with c_demo2:
        st.caption("Use this if you want to show the correct input format first.")

    col_input1, col_input2 = st.columns([2, 1])

    with col_input1:
        uploaded_file = st.file_uploader("Upload your Excel file (.xlsx)", type=["xlsx"])

    with col_input2:
        available_procurement_budget = st.number_input(
            "Available Procurement Budget (₹)",
            min_value=0,
            value=500000,
            step=50000
        )

    st.markdown('<div class="spacer"></div>', unsafe_allow_html=True)

    if uploaded_file is not None:
        try:
            df_input = pd.read_excel(uploaded_file)

            missing_columns = [col for col in required_columns if col not in df_input.columns]

            if missing_columns:
                st.error(f"Missing required columns: {missing_columns}")
            else:
                df_base = run_inventory_engine(df_input)
                scenario_summary = run_scenario_summary(df_input)
                base_case_v3, budget_summary, funded_df, deferred_df, top_priority_df, deferred_critical_df = run_v3_logic(
                    df_base, available_procurement_budget
                )

                summary = budget_summary.iloc[0]

                # Executive Verdict
                st.markdown(f"""
                <div class="verdict-box">
                    🧠 <strong>Executive Verdict:</strong> Current budget can fund <strong>{int(summary['funded_sku_count'])}</strong> reorder-critical SKUs, while
                    <strong>{int(summary['deferred_sku_count'])}</strong> remain deferred. This leaves a residual inventory exposure of
                    <strong>{format_inr(summary['residual_value_at_risk'])}</strong>, including
                    <strong>{int(summary['deferred_critical_a_count'])}</strong> deferred A-class critical SKUs.
                </div>
                """, unsafe_allow_html=True)

                # Scenario Takeaway
                worst_scenario, worst_exposure = get_scenario_takeaway(scenario_summary)
                st.markdown(f"""
                <div class="scenario-box">
                    📊 <strong>Scenario Takeaway:</strong> The highest incremental financial exposure occurs under
                    <strong>{worst_scenario}</strong>, adding approximately <strong>{format_inr(worst_exposure)}</strong>
                    versus the base case.
                </div>
                """, unsafe_allow_html=True)

                # Top Supplier Insight
                top_supplier, top_supplier_value = get_top_risk_supplier(deferred_df)
                if top_supplier:
                    st.markdown(f"""
                    <div class="reco-box">
                        🏭 <strong>Top Risk Supplier Insight:</strong> The highest deferred procurement exposure is currently linked to
                        <strong>{top_supplier}</strong>, representing approximately <strong>{format_inr(top_supplier_value)}</strong>
                        in unfunded requirement.
                    </div>
                    """, unsafe_allow_html=True)

                # Management Recommendations
                st.markdown('<div class="section-title">Top 3 Management Recommendations</div>', unsafe_allow_html=True)
                recommendations = get_management_recommendations(summary, deferred_df, scenario_summary)

                for idx, rec in enumerate(recommendations, start=1):
                    st.markdown(f"""
                    <div class="info-card">
                        <h4>Recommendation {idx}</h4>
                        <p>{rec}</p>
                    </div>
                    """, unsafe_allow_html=True)

                # Executive Summary
                st.markdown('<div class="section-title">Executive Control Tower Summary</div>', unsafe_allow_html=True)

                k1, k2, k3 = st.columns(3)
                k4, k5, k6 = st.columns(3)

                with k1:
                    st.markdown(f"""
                    <div class="kpi-card-blue">
                        <div class="kpi-label">Total Required Procurement Value</div>
                        <div class="kpi-value">{format_inr(summary['total_required_procurement_value'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with k2:
                    st.markdown(f"""
                    <div class="kpi-card-blue">
                        <div class="kpi-label">Available Procurement Budget</div>
                        <div class="kpi-value">{format_inr(summary['available_procurement_budget'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with k3:
                    st.markdown(f"""
                    <div class="kpi-card-green">
                        <div class="kpi-label">Funded Procurement Value</div>
                        <div class="kpi-value">{format_inr(summary['funded_procurement_value'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with k4:
                    st.markdown(f"""
                    <div class="kpi-card-red">
                        <div class="kpi-label">Deferred Procurement Value</div>
                        <div class="kpi-value">{format_inr(summary['deferred_procurement_value'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with k5:
                    st.markdown(f"""
                    <div class="kpi-card-amber">
                        <div class="kpi-label">Deferred Critical A SKUs</div>
                        <div class="kpi-value">{int(summary['deferred_critical_a_count'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                with k6:
                    st.markdown(f"""
                    <div class="kpi-card-red">
                        <div class="kpi-label">Residual Value at Risk</div>
                        <div class="kpi-value">{format_inr(summary['residual_value_at_risk'])}</div>
                    </div>
                    """, unsafe_allow_html=True)

                # Managerial Recommendation Box
                st.markdown(f"""
                <div class="reco-box">
                    📌 Managerial Recommendation: Under the current budget, <strong>{int(summary['funded_sku_count'])}</strong> SKUs are funded and
                    <strong>{int(summary['deferred_sku_count'])}</strong> remain deferred. This leaves a residual inventory exposure of
                    <strong>{format_inr(summary['residual_value_at_risk'])}</strong>, including
                    <strong>{int(summary['deferred_critical_a_count'])}</strong> critical A-class items.
                </div>
                """, unsafe_allow_html=True)

                # Alerts
                if summary["deferred_critical_a_count"] > 0:
                    st.markdown(f"""
                    <div class="alert-box">
                        🚨 Critical Alert: {int(summary['deferred_critical_a_count'])} A-class SKUs remain unfunded under the current budget.
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="success-box">
                        ✅ Good news: All A-class critical SKUs are funded under the current budget.
                    </div>
                    """, unsafe_allow_html=True)

                # Daily Action Summary
                st.markdown('<div class="section-title">Daily Action Summary</div>', unsafe_allow_html=True)

                action_counts = base_case_v3["recommended_action"].value_counts()

                a1, a2, a3, a4 = st.columns(4)

                with a1:
                    st.metric("Immediate Expedite", int(action_counts.get("Immediate Expedite", 0)))
                with a2:
                    st.metric("Reorder This Week", int(action_counts.get("Reorder This Week", 0)))
                with a3:
                    st.metric("Monitor Closely", int(action_counts.get("Monitor Closely", 0)))
                with a4:
                    st.metric("No Action Needed", int(action_counts.get("No Action Needed", 0)))

                # Dashboard Sub-tabs
                subtab1, subtab2, subtab3, subtab4 = st.tabs(
                    ["📊 Charts", "📋 Action List", "⚠️ Deferred Risks", "📥 Download & Scenario"]
                )

                # Charts
                with subtab1:
                    st.markdown('<div class="section-title">Decision Dashboard</div>', unsafe_allow_html=True)

                    c1, c2 = st.columns(2)

                    with c1:
                        st.markdown('<div class="sub-title">Funded vs Deferred Procurement Value</div>', unsafe_allow_html=True)
                        fig1, ax1 = plt.subplots(figsize=(6, 4))
                        categories = ["Funded", "Deferred"]
                        values = [summary["funded_procurement_value"], summary["deferred_procurement_value"]]
                        colors = ["#10B981", "#EF4444"]
                        bars = ax1.bar(categories, values, color=colors, edgecolor="#0F172A", linewidth=0.6)
                        ax1.set_ylabel("Value (₹)", fontsize=10)
                        ax1.set_title("Procurement Value Allocation", fontsize=12, fontweight="bold")
                        ax1.spines["top"].set_visible(False)
                        ax1.spines["right"].set_visible(False)
                        for bar in bars:
                            height = bar.get_height()
                            ax1.text(bar.get_x() + bar.get_width()/2, height, f"{height:,.0f}",
                                     ha='center', va='bottom', fontsize=9, fontweight="bold")
                        st.pyplot(fig1)

                    with c2:
                        st.markdown('<div class="sub-title">Action Category Distribution</div>', unsafe_allow_html=True)
                        fig2, ax2 = plt.subplots(figsize=(6, 4))
                        action_labels = ["Immediate Expedite", "Reorder This Week", "Monitor Closely", "No Action Needed"]
                        action_values = [int(action_counts.get(label, 0)) for label in action_labels]
                        action_colors = ["#F59E0B", "#3B82F6", "#8B5CF6", "#10B981"]
                        bars2 = ax2.bar(action_labels, action_values, color=action_colors, edgecolor="#0F172A", linewidth=0.4)
                        ax2.set_ylabel("Count", fontsize=10)
                        ax2.set_title("Daily Action Mix", fontsize=12, fontweight="bold")
                        ax2.spines["top"].set_visible(False)
                        ax2.spines["right"].set_visible(False)
                        plt.xticks(rotation=18, ha="right")
                        for bar in bars2:
                            height = bar.get_height()
                            ax2.text(bar.get_x() + bar.get_width()/2, height, f"{int(height)}",
                                     ha='center', va='bottom', fontsize=9, fontweight="bold")
                        st.pyplot(fig2)

                    st.markdown('<div class="sub-title">Top 10 Priority SKUs by Procurement Priority Score</div>', unsafe_allow_html=True)
                    top10 = top_priority_df.head(10).copy()
                    if not top10.empty:
                        fig3, ax3 = plt.subplots(figsize=(10, 5))
                        bar_colors = ["#0EA5E9", "#14B8A6", "#6366F1", "#8B5CF6", "#F59E0B",
                                      "#10B981", "#3B82F6", "#06B6D4", "#F97316", "#22C55E"][:len(top10)]
                        ax3.barh(top10["item_name"], top10["procurement_priority_score"], color=bar_colors, edgecolor="#0F172A", linewidth=0.4)
                        ax3.set_xlabel("Procurement Priority Score", fontsize=10)
                        ax3.set_ylabel("Item", fontsize=10)
                        ax3.set_title("Top 10 Priority Items", fontsize=12, fontweight="bold")
                        ax3.spines["top"].set_visible(False)
                        ax3.spines["right"].set_visible(False)
                        ax3.invert_yaxis()
                        st.pyplot(fig3)

                # Action List
                with subtab2:
                    st.markdown('<div class="section-title">Top Priority Action List</div>', unsafe_allow_html=True)

                    top_priority_display = top_priority_df[
                        [
                            "sku_id",
                            "item_name",
                            "supplier_name",
                            "criticality_class",
                            "procurement_priority_score",
                            "recommended_action",
                            "order_value_required",
                            "budget_rank",
                            "budget_allocation_status"
                        ]
                    ].copy()

                    st.dataframe(top_priority_display, use_container_width=True)

                # Deferred Risks
                with subtab3:
                    st.markdown('<div class="section-title">Deferred Critical Risks</div>', unsafe_allow_html=True)

                    if not deferred_critical_df.empty:
                        deferred_critical_display = deferred_critical_df[
                            [
                                "sku_id",
                                "item_name",
                                "supplier_name",
                                "criticality_class",
                                "order_value_required",
                                "inventory_value_at_risk",
                                "recommended_action"
                            ]
                        ].copy()
                        st.dataframe(deferred_critical_display, use_container_width=True)
                    else:
                        st.success("No A-class critical items are deferred under the current budget.")

                # Download & Scenario
                with subtab4:
                    st.markdown('<div class="section-title">Download Processed Output</div>', unsafe_allow_html=True)

                    excel_data = to_excel_download(
                        base_case_v3, scenario_summary, budget_summary, funded_df, deferred_df
                    )

                    st.download_button(
                        label="📥 Download Full Excel Report",
                        data=excel_data,
                        file_name="supplify_output.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                    )

                    st.markdown('<div class="section-title">Scenario Intelligence Summary</div>', unsafe_allow_html=True)
                    st.dataframe(scenario_summary, use_container_width=True)

        except Exception as e:
            st.error(f"An error occurred while processing the file: {e}")

# ==========================================================
# TAB 2 - ABOUT
# ==========================================================
with tab_about:
    st.markdown('<div class="section-title">About Supplify</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>What problem Supplify solves</h4>
        <p>
        Most ERP and warehouse systems can store inventory data and trigger basic reorder rules,
        but managers still face a practical daily problem:
        <strong>Which items need action today, which ones should be funded first, and what business risk remains if budget is limited?</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Why this matters in industry</h4>
        <p>
        In real operations, multiple SKUs may require replenishment at the same time, but procurement budgets are constrained.
        Standard systems may show inventory status, but they do not always convert that information into a clear, prioritized
        daily action plan for managers. This creates manual firefighting, delayed purchasing, and exposure on critical materials.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>How Supplify adds value beyond a basic inventory tool</h4>
        <ul>
            <li>Calculates dynamic safety stock and reorder point</li>
            <li>Classifies action urgency: Immediate Expedite / Reorder This Week / Monitor Closely</li>
            <li>Prioritizes SKUs using criticality, stock risk, and lead time exposure</li>
            <li>Allocates limited procurement budget to the highest-priority items first</li>
            <li>Highlights deferred critical risks and residual inventory exposure</li>
            <li>Simulates disruption scenarios for demand, lead time, and service-level changes</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Who can use Supplify</h4>
        <p>
        Supplify is relevant for procurement managers, inventory planners, supply chain analysts,
        plant operations teams, and working-capital decision makers who need an exception-driven control layer
        for daily inventory decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================================
# TAB 3 - HOW IT WORKS
# ==========================================================
with tab_how:
    st.markdown('<div class="section-title">How Supplify Works</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Step 1 — Input File</h4>
        <p>The uploaded Excel file must contain the following columns:</p>
        <ul>
            <li>sku_id</li>
            <li>item_name</li>
            <li>avg_daily_demand</li>
            <li>demand_std_dev</li>
            <li>lead_time_days</li>
            <li>current_stock</li>
            <li>service_level</li>
            <li>unit_cost</li>
            <li>criticality_class</li>
            <li>supplier_name</li>
            <li>min_order_qty</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Step 2 — Core Inventory Logic</h4>
        <ul>
            <li><strong>Safety Stock</strong> = z × demand standard deviation × √lead time</li>
            <li><strong>Reorder Point</strong> = average daily demand × lead time + safety stock</li>
            <li><strong>Reorder Needed</strong> = current stock ≤ reorder point</li>
            <li><strong>Suggested Order Quantity</strong> = demand during (lead time + review period) − current stock</li>
            <li><strong>MOQ Adjustment</strong> = recommended order quantity is adjusted to at least minimum order quantity</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Step 3 — Daily Action Engine</h4>
        <ul>
            <li><strong>Immediate Expedite</strong> → Critical A-class SKU + reorder needed + high stock risk</li>
            <li><strong>Reorder This Week</strong> → Reorder needed but not in the highest urgency bucket</li>
            <li><strong>Monitor Closely</strong> → Near reorder threshold</li>
            <li><strong>No Action Needed</strong> → Healthy stock position</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Step 4 — Budget Allocation Logic</h4>
        <p>
        Reorder-needed SKUs are ranked using a weighted priority score based on:
        criticality class, stock risk, reorder necessity, and lead time bucket.
        The available procurement budget is then allocated sequentially from the highest-priority item downward.
        Any remaining unfunded SKUs are flagged as deferred risk.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Step 5 — Scenario Intelligence</h4>
        <p>
        The model also simulates three disruption scenarios:
        demand increase (+20%), lead time increase (+30%), and service level upgrade (minimum 99%).
        This helps managers understand how exposure changes under supply chain volatility.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================================
# TAB 4 - PROJECT HIGHLIGHTS
# ==========================================================
with tab_highlights:
    st.markdown('<div class="section-title">Project Highlights</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Project Evolution</h4>
        <ul>
            <li><strong>V1:</strong> Basic Reorder Point + Safety Stock model</li>
            <li><strong>V2:</strong> Scenario analysis under demand, lead time, and service-level changes</li>
            <li><strong>V3:</strong> Daily Inventory Control Tower with budget-constrained action prioritization</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Why this is stronger than a formula-only project</h4>
        <p>
        This project does not stop at inventory calculation. It converts inventory data into a
        <strong>managerial action system</strong> by identifying what to do today, which SKUs to fund first,
        and what risk remains after constrained budget allocation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Key Business Outcomes</h4>
        <ul>
            <li>Prioritized replenishment under working capital constraints</li>
            <li>Faster daily exception management</li>
            <li>Improved visibility into critical unfunded risks</li>
            <li>Better alignment between procurement decisions and business impact</li>
            <li>Scenario-based resilience planning</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <h4>Deployment Readiness</h4>
        <p>
        The project is built as a deployable Streamlit web application where users can upload an Excel file,
        input available budget, and immediately generate a decision-ready control tower dashboard with downloadable outputs.
        </p>
    </div>
    """, unsafe_allow_html=True)

# =========================
# FOOTER
# =========================
st.markdown("""
<div class="footer">
    © 2026 Chandra Kiran | MBA Final Year Project | Roll No: 24MBMA83
</div>
""", unsafe_allow_html=True)