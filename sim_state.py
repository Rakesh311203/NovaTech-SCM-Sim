import streamlit as st

def init_state():
    """Call once at app startup to initialise all keys."""
    defaults = {
        "scenario":        None,   # active scenario key
        "scenario_data":   {},     # full scenario dict
        "crm_result":      {},     # output of CRM module
        "aps_result":      {},     # output of APS module
        "erp_result":      {},     # output of ERP module
        "mrp_result":      {},     # output of MRP module
        "wms_result":      {},     # output of WMS module
        "tms_result":      {},     # output of TMS module
        "srm_result":      {},     # output of SRM module
        "scm_result":      {},     # output of SCM module
        "bi_result":       {},     # output of BI module
        "run_complete":    False,  # True when all modules have run
        "ai_insights":     [],     # list of all AI outputs for PDF
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def reset_state():
    """Clear all module results but keep scenario."""
    keys = ["crm_result","aps_result","erp_result","mrp_result",
            "wms_result","tms_result","srm_result","scm_result",
            "bi_result","run_complete","ai_insights"]
    for k in keys:
        st.session_state[k] = {} if k != "run_complete" else False
        if k == "ai_insights": st.session_state[k] = []
