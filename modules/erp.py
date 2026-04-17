import streamlit as st
import plotly.graph_objects as go
from narrator import get_insight
from data.company import COMPANY, BOM

def run():
    sc  = st.session_state.get("scenario_data", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not crm: st.warning("Run CRM first."); return

    st.header("ERP — Enterprise Resource Planning")
    st.caption("Real-world equivalent: SAP S/4HANA / Oracle ERP Cloud")

    qty      = crm["order_qty"]
    product  = sc["product"]
    price    = COMPANY["products"][product]["price_usd"]
    margin   = COMPANY["products"][product]["margin_pct"]
    revenue  = qty * price
    cogs     = revenue * (1 - margin)
    gp       = revenue - cogs

    result = {
        "order_id":     f"SO-{sc['customer'][-2:]}-{qty}",
        "revenue_usd":  revenue,
        "cogs_usd":     cogs,
        "gross_profit": gp,
        "margin_pct":   margin * 100,
    }

    c1, c2, c3 = st.columns(3)
    c1.metric("Revenue",      f"${revenue/1e6:.2f}M")
    c2.metric("COGS",         f"${cogs/1e6:.2f}M")
    c3.metric("Gross profit", f"${gp/1e6:.2f}M", delta=f"{margin*100:.0f}% margin")

    fig = go.Figure(go.Waterfall(
        orientation="v",
        measure=["relative","relative","total"],
        x=["Revenue","COGS","Gross Profit"],
        y=[revenue/1e6, -cogs/1e6, 0],
        connector={"line":{"color":"#888"}},
        increasing={"marker":{"color":"#185FA5"}},
        decreasing={"marker":{"color":"#993C1D"}},
        totals={"marker":{"color":"#0F6E56"}},
    ))
    fig.update_layout(title="P&L waterfall ($M)", height=300)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Journal Entry (ERP posting)")
    st.dataframe({
        "Account":     ["Accounts Receivable","Revenue","COGS","Inventory"],
        "Debit ($M)":  [f"{revenue/1e6:.2f}", "-",   f"{cogs/1e6:.2f}", "-"],
        "Credit ($M)": ["-", f"{revenue/1e6:.2f}", "-",   f"{cogs/1e6:.2f}"],
    }, use_container_width=True)

    with st.spinner("Generating insight..."):
        insight = get_insight("ERP", result, sc["crisis_text"])
    st.info(insight)

    st.session_state["erp_result"] = result
    st.session_state["ai_insights"].append(("ERP", insight))
