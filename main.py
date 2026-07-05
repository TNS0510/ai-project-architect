import streamlit as st
import os
from dotenv import load_dotenv

# Calculate the exact directory where this main.py file lives
base_dir = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(base_dir, '.env')

# Explicitly load the .env file from its absolute location
load_dotenv(dotenv_path=env_path)

# UI-level safety check to show you instantly if the file is being read
if not os.environ.get("GEMINI_API_KEY"):
    st.error(f"❌ Configuration Error: Could not find 'GEMINI_API_KEY' inside the file at: {env_path}")
    st.stop()

from agents.requirements_agent import run_requirements_analyst
from agents.architect_agent import run_solution_architect
from agents.planner_agent import run_project_planner

# Page Setup
st.set_page_config(page_title="AI Project Architect", page_icon="🏗️", layout="wide")
st.title("🏗️ AI Project Architect")
st.markdown("Enter your project idea below. A pipeline of three specialized AI agents will build your blueprint.")

user_idea = st.text_area("What project do you want to build?", placeholder="e.g., I want to build a hospital management system.")
submit_button = st.button("Generate Project Blueprint", type="primary")

if submit_button and user_idea:
    st.divider()
    
    # --- AGENT 1: REQUIREMENTS ANALYST ---
    with st.spinner("🕵️‍♂️ Agent 1: Analyzing requirements..."):
        requirements_doc = run_requirements_analyst(user_idea)
    with st.expander("📊 Step 1: Product Requirements Document", expanded=True):
        st.markdown(requirements_doc)
        
    # --- AGENT 2: SOLUTION ARCHITECT ---
    with st.spinner("🏗️ Agent 2: Designing architecture..."):
        architecture_doc = run_solution_architect(requirements_doc)
    with st.expander("💻 Step 2: Technical Architecture Blueprint", expanded=True):
        st.markdown(architecture_doc)
        
    # --- AGENT 3: PROJECT PLANNER ---
    with st.spinner("📅 Agent 3: Generating execution roadmap..."):
        project_plan = run_project_planner(architecture_doc)
    with st.expander("🚀 Step 3: Development Roadmap & Starter README", expanded=True):
        st.markdown(project_plan)
        # --- PREPARE DOWNLOAD PAYLOAD ---
    # We combine all three markdown outputs into one single string variable.
    # The \n characters represent new lines (like hitting 'Enter' on your keyboard).
    full_blueprint = (
        f"# AI Project Architect Blueprint: {user_idea}\n\n"
        f"## 1. Product Requirements Document\n{requirements_doc}\n\n"
        f"---\n\n"
        f"## 2. Technical Architecture Blueprint\n{architecture_doc}\n\n"
        f"---\n\n"
        f"## 3. Development Roadmap & Starter README\n{project_plan}"
    )
    # --- RENDER THE DOWNLOAD BUTTON ---
    st.download_button(
        label="📥 Download Complete Blueprint (.md)",
        data=full_blueprint,
        file_name="project_blueprint.md",
        mime="text/markdown",
        use_container_width=True
    )
    st.success("🎉 Project Blueprint fully generated successfully!")
elif submit_button and not user_idea:
    st.warning("Please enter a project idea first!")