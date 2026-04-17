import streamlit as st
import pandas as pd
import plotly.express as px
from narrator import get_insight
from data.company import BOM, WAREHOUSE, SUPPLIERS

def run():
    sc  = st.session_state.get("scenario_data", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not crm: st.warning("Run CRM first."); return

    st.header("MRP — Material Requirements Planning")
    st.caption("Real-world equivalent: SAP MRP / Oracle MRP Cloud")

    qty = crm["order_qty"]
    overrides = sc.get("overrides", {})

    rows = []
    critical_component = None
    max_lead = 0
    for comp_id, comp in BOM.items():
        required   = comp["qty"] * qty
        on_hand    = WAREHOUSE.get(comp_id, 0)
        shortfall  = max(0, required - on_hand)
        sup        = SUPPLIERS[comp["supplier"]]
        # apply scenario overrides (e.g. supplier halted)
        if comp["supplier"] in overrides:
            sup = {**sup, **overrides[comp["supplier"]]}
        lead       = sup.get("lead_days", sup["lead_days"])
        halted     = sup.get("status", "") == "HALTED"
        status     = "HALTED" if halted else ("SHORTFALL" if shortfall > 0 else "OK")
        if lead > max_lead and shortfall > 0:
            max_lead = lead
            critical_component = comp_id
        rows.append({
            "Component": comp["desc"], "Required": required,
            "On Hand": on_hand, "Shortfall": shortfall,
            "Supplier": sup["name"], "Lead (days)": lead, "Status": status
        })

    df = pd.DataFrame(rows)
    st.dataframe(df.style.applymap(
        lambda v: "background-color:#FAECE7;color:#712B13" if v in ["SHORTFALL","HALTED"]
        else ("background-color:#EAF3DE;color:#27500A" if v == "OK" else ""),
        subset=["Status"]), use_container_width=True)

    fig = px.bar(df, x="Component", y=["Required","On Hand"],
                 barmode="group", title="Required vs on-hand stock",
                 color_discrete_map={"Required":"#185FA5","On Hand":"#0F6E56"})
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)

    result = {
        "total_components": len(BOM),
        "shortfall_count":  int((df["Shortfall"] > 0).sum()),
        "critical_component": critical_component,
        "max_lead_days":    max_lead,
        "halted_suppliers": [k for k in overrides if overrides[k].get("status")=="HALTED"],
    }

    with st.spinner("Generating insight..."):
        insight = get_insight("MRP", result, sc["crisis_text"])
    st.info(insight)

    st.session_state["mrp_result"] = result
    st.session_state["ai_insights"].append(("MRP", insight))
