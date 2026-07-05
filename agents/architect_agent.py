import os
from dotenv import load_dotenv
from google import genai

agents_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(agents_dir)
env_path = os.path.join(root_dir, '.env')

load_dotenv(dotenv_path=env_path)

def run_solution_architect(requirements_doc: str) -> str:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(f"Agent 2 Error: No API key found at absolute path: {env_path}")
        
    client = genai.Client(api_key=api_key)
    
    system_instruction = (
        "You are an expert Software Architect and Technical Director. "
        "Your job is to take a product requirements document and design a complete technical blueprint. "
        "Provide your output in clean Markdown with the following exact sections:\n"
        "1. Recommended Tech Stack with justifications\n"
        "2. Database Schema Design\n"
        "3. Recommended Project Folder Structure Layout\n"
        "4. Key Third-Party APIs or Services needed"
    )
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=f"Design a technical solution architecture based on these requirements:\n\n{requirements_doc}",
        config={'system_instruction': system_instruction}
    )
    return response.text