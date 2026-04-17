import streamlit as st
import pandas as pd
from narrator import get_insight
from data.company import SUPPLIERS, BOM

def run():
    sc  = st.session_state.get("scenario_data", {})
    mrp = st.session_state.get("mrp_result", {})
    crm = st.session_state.get("crm_result", {})
    if not sc or not mrp: st.warning("Run MRP first."); return

    st.header("SRM — Supplier Relationship Management")
    st.caption("Real-world equivalent: SAP Ariba / SAP SRM / Coupa")

    overrides = sc.get("overrides", {})
    qty = crm["order_qty"]
    pos = []
    for cid, comp in BOM.items():
        required = comp["qty"] * qty
        sup_id   = comp["supplier"]
        sup      = {**SUPPLIERS[sup_id]}
        if sup_id in overrides: sup.update(overrides[sup_id])
        halted   = sup.get("status","") == "HALTED"
        pos.append({
            "PO #":       f"PO-{cid}",
            "Component":  comp["desc"],
            "Supplier":   sup["name"],
            "Qty":        required,
            "Unit cost":  f"${comp['unit_cost']}",
            "Total ($K)": round(required * comp["unit_cost"] / 1000, 1),
            "Lead (days)":sup.get("lead_days", sup["lead_days"]),
            "OTD %":      sup.get("otd_pct", sup["otd_pct"]),
            "Status":     "HALTED" if halted else "ISSUED",
        })

    df = pd.DataFrame(pos)
    st.dataframe(df.style.applymap(
        lambda v: "background-color:#FAECE7;color:#712B13" if v=="HALTED"
        else ("background-color:#EAF3DE;color:#27500A" if v=="ISSUED" else ""),
        subset=["Status"]), use_container_width=True)

    halted = df[df["Status"]=="HALTED"]
    if not halted.empty:
        st.error(f"CRITICAL: {len(halted)} PO(s) cannot be issued — supplier halted.")

    total_po_value = df["Total ($K)"].sum()
    result = {
        "total_pos":       len(pos),
        "halted_pos":      int((df["Status"]=="HALTED").sum()),
        "total_po_value_k": round(total_po_value, 1),
        "critical_path_days": int(df["Lead (days)"].max()),
    }
    with st.spinner("Generating insight..."):
        insight = get_insight("SRM", result, sc["crisis_text"])
    st.info(insight)
    st.session_state["srm_result"] = result
    st.session_state["ai_insights"].append(("SRM", insight))
