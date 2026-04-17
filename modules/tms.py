import streamlit as st
import plotly.graph_objects as go
from narrator import get_insight
from data.company import LOGISTICS

LAPTOP_WEIGHT_KG = 2.1

def run():
    sc  = st.session_state.get("scenario_data", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not crm: st.warning("Run CRM first."); return

    st.header("TMS — Transportation Management System")
    st.caption("Real-world equivalent: SAP TM / Oracle TMS / Blue Yonder")

    qty         = crm["order_qty"]
    urgency     = crm["urgency_days"]
    total_kg    = qty * LAPTOP_WEIGHT_KG
    overrides   = sc.get("overrides", {})
    logistics   = {**LOGISTICS}
    if "sea" in overrides: logistics["sea"] = {**LOGISTICS["sea"], **overrides["sea"]}

    options = {}
    for mode, spec in logistics.items():
        cost    = spec["cost_per_kg"] * total_kg
        on_time = spec["transit_days"] <= urgency
        options[mode] = {"cost": cost, "days": spec["transit_days"],
                         "on_time": on_time, "co2": spec["co2_kg_per_kg"]*total_kg}

    recommended = min([m for m,o in options.items() if o["on_time"]],
                      key=lambda m: options[m]["cost"], default="air")

    fig = go.Figure()
    for mode, opt in options.items():
        color = "#185FA5" if mode == recommended else "#B4B2A9"
        fig.add_bar(name=mode.upper(), x=[mode], y=[opt["cost"]/1000],
                    marker_color=color,
                    text=f"{opt['days']}d | {'ON TIME' if opt['on_time'] else 'LATE'}",
                    textposition="outside")
    fig.update_layout(title="Shipping cost by mode ($K) — blue = recommended",
                      height=300, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

    result = {
        "recommended_mode": recommended,
        "cost_usd":         round(options[recommended]["cost"]),
        "transit_days":     options[recommended]["days"],
        "on_time":          options[recommended]["on_time"],
        "all_options":      {m: {"cost":round(o["cost"]),"days":o["days"]} for m,o in options.items()},
    }
    with st.spinner("Generating insight..."):
        insight = get_insight("TMS", result, sc["crisis_text"])
    st.info(insight)
    st.session_state["tms_result"] = result
    st.session_state["ai_insights"].append(("TMS", insight))
