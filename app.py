import streamlit as st
import importlib
from sim_state import init_state, reset_state
from data.scenarios import SCENARIOS

# --- 1. SETTINGS & STYLING ---
# Every app starts with the page configuration 
st.set_page_config(
    page_title="NovaTech SCM Simulation", 
    layout="wide"
)

# Initialize the global state dictionary (Mini-ERP memory) 
init_state()

# --- 2. SIDEBAR CONFIGURATION ---
st.sidebar.title("NovaTech SCM Sim")
st.sidebar.markdown("---")

# Scenario Selector [cite: 4, 31, 47]
st.sidebar.subheader("Select Crisis Scenario")
scenario_key = st.sidebar.radio(
    label="",
    options=list(SCENARIOS.keys()),
    format_func=lambda k: SCENARIOS[k]["label"]
)

# Logic to load the scenario and reset the simulation state 
if st.sidebar.button("Load Scenario", type="primary"):
    st.session_state["scenario"] = scenario_key
    st.session_state["scenario_data"] = SCENARIOS[scenario_key]
    # Wipes old calculations to prevent data bleeding 
    reset_state()

st.sidebar.markdown("---")

# Navigation Menu across 9 modules plus Overview [cite: 14, 47]
pages = ["Overview", "CRM", "APS", "ERP", "MRP", "WMS", "TMS", "SRM", "SCM", "BI"]
page = st.sidebar.radio("Navigate", pages)

# --- 3. MAIN ROUTING LOGIC ---
if page == "Overview":
    st.title("NovaTech Electronics — Supply Chain Simulation")
    
    # Check if a scenario is active to display the briefing 
    if st.session_state.get("scenario"):
        sc = st.session_state["scenario_data"]
        # Displays the "Active Crisis" warning 
        st.error(f"ACTIVE CRISIS: {sc['label']} — {sc['description']}")
    else:
        st.info("Select a crisis scenario from the sidebar to begin.")

else:
    # DYNAMIC MODULE ROUTING 
    # This imports the specific module file (e.g., modules/crm.py) based on sidebar selection
    try:
        # Convert page name to lowercase to match file naming convention [cite: 14, 47]
        module_path = f"modules.{page.lower()}"
        mod = importlib.import_module(module_path)
        
        # Every module file in the project follows a pattern and has a run() function 
        if hasattr(mod, "run"):
            mod.run()
        else:
            st.error(f"Module {module_path} is missing the run() function.")
            
    except ModuleNotFoundError:
        st.error(f"Module file 'modules/{page.lower()}.py' not found.")
        st.info("Ensure you have created the file and included an __init__.py in the modules folder.")