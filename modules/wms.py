import streamlit as st
import plotly.express as px
from narrator import get_insight
from data.company import WAREHOUSE, BOM

def run():
    sc  = st.session_state.get("scenario_data", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not crm: st.warning("Run CRM first."); return

    st.header("WMS — Warehouse Management System")
    st.caption("Real-world equivalent: SAP EWM / Manhattan Associates WMS")

    qty = crm["order_qty"]
    fg_stock  = WAREHOUSE.get("NT-PRO-15-FG", 0)
    remaining = max(0, qty - fg_stock)
    allocation_rate = min(fg_stock / qty * 100, 100)

    c1, c2, c3 = st.columns(3)
    c1.metric("Finished goods on hand", f"{fg_stock} units")
    c2.metric("Allocated to order",     f"{fg_stock} units")
    c3.metric("Still to produce",       f"{remaining:,} units")

    # Component coverage chart
    labels, coverage = [], []
    for cid, comp in BOM.items():
        req = comp["qty"] * qty
        oh  = WAREHOUSE.get(cid, 0)
        labels.append(comp["desc"][:20])
        coverage.append(min(oh / req * 100 if req > 0 else 100, 100))

    fig = px.bar(x=labels, y=coverage,
                 title="Component stock coverage (%)",
                 labels={"x":"Component","y":"Coverage %"},
                 color=coverage,
                 color_continuous_scale=["#FAECE7","#FAEEDA","#EAF3DE"])
    fig.update_layout(height=300, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    result = {
        "fg_available":    fg_stock,
        "to_produce":      remaining,
        "allocation_rate": round(allocation_rate, 1),
    }
    with st.spinner("Generating insight..."):
        insight = get_insight("WMS", result, sc["crisis_text"])
    st.info(insight)
    st.session_state["wms_result"] = result
    st.session_state["ai_insights"].append(("WMS", insight))
