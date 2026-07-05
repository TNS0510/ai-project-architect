# AI Project Architect

An AI-powered system that transforms a simple project idea into a complete software development blueprint.

## Overview

AI Project Architect helps developers, students, founders, and hobbyists move from an idea to an actionable project plan. Instead of manually planning a project, the system leverages the advanced reasoning capabilities of the Google Gemini API to analyze requirements, design the technical solution, and create an execution roadmap.

This project was built as part of the **Kaggle 5-Day AI Agents: Intensive Vibe Coding Course with Google Capstone Project (2026)**.

---

# 🚀 Live Application URL
You can interact with the live deployed production environment here:
[https://ai-project-architects.streamlit.app/]

---

# Problem

Many people have great software ideas but struggle to answer questions like:
- Where do I start?
- Which technologies should I use?
- How should I structure the project layout?
- What should I build first to avoid circular dependency errors?

Planning often takes hours or days before any actual coding begins, causing many projects to stall out.

---

# Solution

AI Project Architect uses a specialized, sequential multi-agent engineering workflow that collaborates to generate a complete development plan from a single input string.

The user simply enters a basic description such as:
> "Build an online hospital management system."

The application processes this prompt and produces:
- Core Functional Requirements
- Intended Target User Roles
- Tailored Technology Recommendations
- Modular Folder Tree Directory Scaffolds
- Optimized Chronological Development Roadmaps
- Starter Documentation Frameworks

---

# Multi-Agent Architecture & Workflow

To maximize reasoning quality and avoid context dilution, the system splits responsibilities among three distinct agent personas running sequentially:

1. **Agent 1 – Requirements Analyst:** Extracts target users, functional constraints, and core feature scopes into a structured specification block.
2. **Agent 2 – Solution Architect:** Consumes the Analyst's data to design the structural directory layouts, map data patterns, and establish interface boundaries.
3. **Agent 3 – Project Planner:** Processes the structural blueprint into an incremental, safety-first chronological build sequence.

```text
  [ User Project Idea Input ]
              │
              ▼
    Requirements Analyst
              │
              ▼
      Solution Architect
              │
              ▼
       Project Planner
              │
              ▼
 [ Complete Production Blueprint ]

 
Local Installation & Setup
Clone the repository to your machine:

git clone [https://github.com/TNS0510/ai-project-architect.git]
cd ai-project-architect
Create and activate an isolated Python virtual environment:

python -m venv .venv
Activate the environment:


# On Windows:
.venv\Scripts\activate

# On macOS/Linux:
source .venv/bin/activate
Install the required library dependencies:

pip install -r requirements.txt
Launch the local development preview server:


streamlit run main.py
Open the application locally in your browser:

http://localhost:8501

Author
Built by Abubakar Jibrin for the Kaggle AI Agents: Intensive Vibe Coding Capstone Project (2026).

License
MIT License