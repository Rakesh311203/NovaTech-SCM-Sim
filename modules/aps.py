import streamlit as st
import plotly.graph_objects as go
from narrator import get_insight
from data.company import COMPANY

def run():
    sc  = st.session_state.get("scenario_data", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not crm: st.warning("Run CRM first."); return

    st.header("APS — Advanced Planning & Scheduling")
    st.caption("Real-world equivalent: SAP APO / SAP IBP Advanced Planning")

    qty          = crm["order_qty"]
    urgency_days = crm["urgency_days"]
    factories    = COMPANY["factories"]
    total_cap    = sum(f["capacity_units_per_day"] for f in factories) * urgency_days
    utilisation  = min(qty / total_cap * 100, 100)
    feasible     = total_cap >= qty
    overtime_needed = max(0, qty - total_cap)

    result = {
        "total_capacity_units": total_cap,
        "required_units":       qty,
        "utilisation_pct":      round(utilisation, 1),
        "feasible":             feasible,
        "overtime_units":       overtime_needed,
    }

    c1, c2, c3 = st.columns(3)
    c1.metric("Total capacity",   f"{total_cap:,} units")
    c2.metric("Utilisation",      f"{utilisation:.1f}%",
              delta="FEASIBLE" if feasible else "OVER CAPACITY")
    c3.metric("Overtime needed",  f"{overtime_needed:,} units")

    # Capacity bar chart per factory
    fig = go.Figure()
    for f in factories:
        avail = f["capacity_units_per_day"] * urgency_days
        fig.add_bar(name=f["location"], x=[f["id"]], y=[avail])
    fig.add_hline(y=qty, line_dash="dash", line_color="red",
                  annotation_text=f"Required: {qty:,}")
    fig.update_layout(title="Factory capacity vs order requirement",
                      height=300, barmode="group")
    st.plotly_chart(fig, use_container_width=True)

    with st.spinner("Generating insight..."):
        insight = get_insight("APS", result, sc["crisis_text"])
    st.info(insight)

    st.session_state["aps_result"] = result
    st.session_state["ai_insights"].append(("APS", insight))
