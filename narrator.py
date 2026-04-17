import google.generativeai as genai
import streamlit as st

# 1. Configuration
# Hardcoded key as requested
genai.configure(api_key="GEMINI_API_KEY")

# 2. THE COMPRESSED MASTER PROMPT (Token Efficient)
SYSTEM_PROMPT = """You are the NovaTech CSCO. 
Rules:
1. Max 3 sentences total.
2. Structure: [Critical Failure + $ Impact] -> [Cross-system Cause] -> [Decision Trade-off].
3. Direct executive facts only. No filler."""

# 3. FIXED INITIALIZATION FOR GEMINI 3.1
# Using the exact preview string for the 3.1 Flash Lite engine
model_ai = genai.GenerativeModel(
    model_name='gemini-3.1-flash-lite-preview', 
    system_instruction=SYSTEM_PROMPT
)

# Configuration to stop rambling and save API limits
EFFICIENT_CONFIG = genai.types.GenerationConfig(
    max_output_tokens=100,
    temperature=0.1
)

def get_insight(module_name: str, context: dict, scenario_text: str) -> str:
    """Generates high-density insights using Gemini 3.1."""
    user_prompt = f"Crisis: {scenario_text}. Module: {module_name}. Data: {context}"
    
    try:
        response = model_ai.generate_content(
            user_prompt, 
            generation_config=EFFICIENT_CONFIG
        )
        return response.text.strip()
    except Exception as e:
        # Returns the error message to the UI so you can see if the model string is rejected
        return f"AI Briefing Offline: {str(e)}"

def get_cross_module_summary(all_insights: list, scenario_text: str) -> str:
    """Synthesizes all insights into the final BI board report."""
    combined = "\n".join([f"[{m}]: {i}" for m, i in all_insights])
    user_prompt = f"Crisis: {scenario_text}. Insights: {combined}. Summarize."
    
    try:
        response = model_ai.generate_content(
            user_prompt,
            generation_config=genai.types.GenerationConfig(max_output_tokens=200)
        )
        return response.text.strip()
    except Exception as e:
        return f"Summary generation failed: {str(e)}"