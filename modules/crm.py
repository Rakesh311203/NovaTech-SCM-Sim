import streamlit as st
import plotly.graph_objects as go
from narrator import get_insight
from data.company import CUSTOMERS, COMPANY

def run():
    sc = st.session_state.get("scenario_data", {})
    if not sc:
        st.warning("Load a scenario first."); return

    st.header("CRM — Customer Relationship Management")
    st.caption("Real-world equivalent: Salesforce CRM / SAP CRM")

    # ── 1. CALCULATIONS ──────────────────────────
    customer   = CUSTOMERS[sc["customer"]]
    product_id = sc["product"]
    qty        = sc["order_qty"]
    price      = COMPANY["products"][product_id]["price_usd"]
    order_val  = qty * price
    credit_ok  = order_val <= customer["credit_limit"]

    result = {
        "customer_name": customer["name"],
        "tier":          customer["tier"],
        "order_qty":     qty,
        "order_value":   order_val,
        "credit_ok":     credit_ok,
        "urgency_days":  sc["urgency_days"],
    }

    # ── 2. METRICS ROW ───────────────────────────
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Customer",      customer["name"])
    c2.metric("Order qty",     f"{qty:,} units")
    c3.metric("Order value",   f"${order_val/1e6:.2f}M")
    c4.metric("Credit status", "APPROVED" if credit_ok else "REVIEW")

    # ── 3. CHART ─────────────────────────────────
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=order_val/1000,
        title={"text": "Order value vs credit limit ($K)"},
        gauge={"axis": {"range": [0, customer["credit_limit"]/1000]},
               "bar":  {"color": "#185FA5"},
               "steps":[{"range":[0, customer["credit_limit"]*0.7/1000], "color":"#EAF3DE"},
                         {"range":[customer["credit_limit"]*0.7/1000,
                                   customer["credit_limit"]/1000],   "color":"#FAEEDA"}]}
    ))
    fig.update_layout(height=260, margin=dict(t=40,b=0,l=20,r=20))
    st.plotly_chart(fig, use_container_width=True)

    # ── 4. AI INSIGHT ────────────────────────────
    st.subheader("AI Executive Insight")
    with st.spinner("Generating insight..."):
        insight = get_insight("CRM", result, sc["crisis_text"])
    st.info(insight)

    # ── 5. WRITE BACK TO STATE ───────────────────
    st.session_state["crm_result"] = result
    st.session_state["ai_insights"].append(("CRM", insight))
