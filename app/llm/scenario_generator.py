from openai import OpenAI
import os
from dotenv import load_dotenv
from .prompt_templates import BDD_PROMPT

load_dotenv()

# Create client only if API key present; otherwise provide a local fallback
_OPENAI_KEY = os.getenv("OPENAI_API_KEY")
client = None
if _OPENAI_KEY:
    try:
        client = OpenAI(api_key=_OPENAI_KEY)
    except Exception:
        client = None

def _local_fallback(requirement: str) -> str:
    # Minimal, valid Gherkin happy-path scenario used when OpenAI isn't configured
    return (
        "Feature: Login\\n"
        "  Scenario: Successful login\\n"
        "    Given the user is on the login page\\n"
        "    When the user enters valid credentials and clicks login\\n"
        "    Then the user should be redirected to the dashboard"
    )

def generate_scenarios(requirement: str) -> str:
    prompt = BDD_PROMPT.format(requirement=requirement)

    if not client:
        return _local_fallback(requirement)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
