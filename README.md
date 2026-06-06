<h1> NovaTech SCM Simulation: Multi-Stage Crisis Navigator </h1>
📊 Replicating Enterprise ERP/SCM Ecosystems with Generative AI This project is a high-fidelity supply chain stress-test environment designed to simulate cascading disruptions across a global enterprise. It replicates the data flow of professional systems like SAP SCM and Oracle NetSuite, using Gemini 3.1 Flash Lite to act as a Virtual Chief Supply Chain Officer (CSCO) providing real-time executive briefings for every departmental decision.

🚀 Features
* 9-Module Integration: Simulates the complete end-to-end lifecycle: CRM → APS → ERP → MRP → WMS → TMS → SRM → SCM → BI.
* AI-Driven Decision Narratives: Integrates Gemini 3.1 Flash Lite Preview to translate raw departmental data (like lead times and stockouts) into 3-sentence executive "Crisis Briefs."
* Cascading Failure Logic: Demonstrates "The Bullwhip Effect"—showing how a minor delay in SRM (Supplier Relations) ripples into MRP (Materials) and ultimately impacts CRM (Customer orders).
* Digital Twin Architecture: Uses a modular Python structure where each department acts as an independent system communicating through a centralized session state.

🛠️ Tech Stack
* Language: Python 3.12
* Core LLM: Gemini 3.1 Flash Lite Preview (v1beta)
* Dashboard Framework: Streamlit
* Logic Engine: Dynamic Module Routing via importlib
* State Management: Streamlit Session State (Mini-ERP Memory)
* Version Control: GitHub

Installation & Setup
To run the NovaTech SCM Simulation locally:

1. Clone the repository: <br>
<code> git clone https://github.com/Rakesh311203/NovaTech-SCM-Sim.git </code> <br>
<code> cd NovaTech-SCM-Sim </code>

2. Install dependencies: <br>
<code> pip install streamlit google-generativeai </code>

3. Set up your API Key: <br>
* Open <code>narrator.py</code>
* Replace the placeholder string with your Gemini API key from Google AI Studio: <br>
<code> genai.configure(api_key="YOUR_KEY_HERE") </code>

4. Run the App: <br>
<code> streamlit run app.py </code>

<img width="1408" height="768" alt="Gemini_Generated_Image_xgyw5xgyw5xgyw5x" src="https://github.com/user-attachments/assets/0f93386c-2033-4012-9621-74b5d6af72e4" />


* The Outer Circle: Represents the human Subject Matter Experts (SMEs) managing real-world operations.
* The Inner Circle: Symbolizes the NovaTech simulation—a safe "sandbox" where crisis impacts are modeled.
* The Center: Represents the synergy between the CSCO and Gemini 3.1, providing the narrative "glue" that connects the data from all 9 systems into a single cohesive strategy.

SIPOC Diagram
<img width="1380" height="752" alt="Gemini_Generated_Image_qrzd7lqrzd7lqrzd" src="https://github.com/user-attachments/assets/2856e885-00b6-4682-9f2d-b59b182148f6" />



