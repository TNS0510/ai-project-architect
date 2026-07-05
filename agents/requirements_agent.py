import os
from dotenv import load_dotenv
from google import genai

# Find the root directory from inside the agents folder (one level up)
agents_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(agents_dir)
env_path = os.path.join(root_dir, '.env')

load_dotenv(dotenv_path=env_path)

def run_requirements_analyst(project_idea: str) -> str:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(f"Agent 1 Error: No API key found at absolute path: {env_path}")
        
    # Hand-deliver the key safely to the constructor
    client = genai.Client(api_key=api_key)
    
    system_instruction = (
        "You are an expert Requirements Analyst and Product Manager. "
        "Your job is to analyze a raw project idea and produce a structured analysis. "
        "Provide your output in clean Markdown with the following exact sections:\n"
        "1. Project Overview\n"
        "2. Target User Personas\n"
        "3. Core Feature List\n"
        "4. Functional Requirements"
    )
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Analyze this project idea: {project_idea}",
        config={'system_instruction': system_instruction}
    )
    return response.text