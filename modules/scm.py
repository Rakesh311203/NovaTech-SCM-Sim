import streamlit as st
import plotly.graph_objects as go
from narrator import get_insight

def run():
    sc  = st.session_state.get("scenario_data", {})
    if not sc: st.warning("Load a scenario first."); return

    st.header("SCM — Supply Chain Control Tower")
    st.caption("Real-world equivalent: SAP IBP Control Tower / Blue Yonder")

    # Pull results from all previous modules
    crm = st.session_state.get("crm_result", {})
    aps = st.session_state.get("aps_result", {})
    mrp = st.session_state.get("mrp_result", {})
    wms = st.session_state.get("wms_result", {})
    tms = st.session_state.get("tms_result", {})
    srm = st.session_state.get("srm_result", {})

    # Risk scoring: 0 = green, 1 = amber, 2 = red
    def risk(val, amber_threshold, red_threshold, higher_is_worse=True):
        if higher_is_worse:
            return 2 if val >= red_threshold else (1 if val >= amber_threshold else 0)
        return 2 if val <= red_threshold else (1 if val <= amber_threshold else 0)

    scores = {
        "Demand":     risk(crm.get("order_qty",0), 2000, 4000),
        "Capacity":   risk(aps.get("utilisation_pct",0), 80, 95),
        "Components": risk(mrp.get("shortfall_count",0), 1, 3),
        "Inventory":  risk(wms.get("allocation_rate",100), 80, 50, False),
        "Logistics":  risk(0 if tms.get("on_time", True) else 2, 0.5, 1.5),
        "Suppliers":  risk(srm.get("halted_pos",0), 1, 2),
    }

    color_map = {0: "#EAF3DE", 1: "#FAEEDA", 2: "#FAECE7"}
    label_map = {0: "OK", 1: "AMBER", 2: "RED"}

    cols = st.columns(len(scores))
    for col, (module, score) in zip(cols, scores.items()):
        col.markdown(
            f'<div style="background:{color_map[score]};padding:16px;'
            f'border-radius:8px;text-align:center;">'
            f'<b>{module}</b><br><span style="font-size:1.2em">{label_map[score]}</span></div>',
            unsafe_allow_html=True)

    # Chain flow diagram using plotly sankey
    st.subheader("Chain flow — volume at each stage")
    qty = crm.get("order_qty", 1)
    fig = go.Figure(go.Sankey(
        node=dict(label=["Customer","CRM","APS","ERP","MRP","WMS","TMS","SRM","Delivery"],
                  color=["#185FA5"]*9),
        link=dict(
            source=[0,1,2,3,4,5,6,7],
            target=[1,2,3,4,5,6,7,8],
            value =[qty]*8)
    ))
    fig.update_layout(height=300, title="Order volume flow through supply chain")
    st.plotly_chart(fig, use_container_width=True)

    result = {"risk_scores": scores, "overall_risk": max(scores.values())}
    with st.spinner("Generating insight..."):
        insight = get_insight("SCM Control Tower", result, sc["crisis_text"])
    st.info(insight)
    st.session_state["scm_result"] = result
    st.session_state["ai_insights"].append(("SCM", insight))
