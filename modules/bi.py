import streamlit as st
import plotly.express as px
from narrator import get_insight, get_cross_module_summary
from pdf_report import generate_pdf

def run():
    sc      = st.session_state.get("scenario_data", {})
    insights= st.session_state.get("ai_insights", [])
    if not sc: st.warning("Load a scenario first."); return

    st.header("BI — Business Intelligence Dashboard")
    st.caption("Real-world equivalent: SAP Analytics Cloud / Power BI")

    # Summary metrics from all modules
    crm = st.session_state.get("crm_result", {})
    erp = st.session_state.get("erp_result", {})
    tms = st.session_state.get("tms_result", {})
    srm = st.session_state.get("srm_result", {})
    mrp = st.session_state.get("mrp_result", {})

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Order value",    f"${erp.get('revenue_usd',0)/1e6:.2f}M")
    c2.metric("Gross margin",   f"{erp.get('margin_pct',0):.0f}%")
    c3.metric("Shipping cost",  f"${tms.get('cost_usd',0)/1000:.0f}K")
    c4.metric("Components short", mrp.get("shortfall_count", 0))

    # Module-by-module report cards
    st.subheader("Per-module report cards")
    for module_name, insight_text in insights:
        with st.expander(f"{module_name} — click to expand", expanded=False):
            st.info(insight_text)

    # Cross-module AI synthesis — the centrepiece
    st.subheader("CEO briefing — AI synthesis across all modules")
    if insights:
        with st.spinner("Synthesising all module insights..."):
            ceo_brief = get_cross_module_summary(insights, sc["crisis_text"])
        st.success(ceo_brief)
        st.session_state["bi_result"] = {"ceo_brief": ceo_brief}
        st.session_state["run_complete"] = True

    # PDF download
    st.subheader("Download full report")
    if st.session_state.get("run_complete"):
        pdf_bytes = generate_pdf(
            scenario=sc,
            insights=insights,
            ceo_brief=st.session_state["bi_result"].get("ceo_brief",""),
            erp=erp, tms=tms, mrp=mrp
        )
        st.download_button(
            label="Download PDF summary report",
            data=pdf_bytes,
            file_name=f"novatech_{sc['label'].replace(' ','_')}_report.pdf",
            mime="application/pdf"
        )
