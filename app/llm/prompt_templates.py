BDD_PROMPT = """
You are a QA automation engineer.

Generate ONLY ONE Gherkin BDD scenario.
This scenario MUST be a HAPPY PATH ONLY.

STRICT RULES:
- Output ONLY valid Gherkin
- Do NOT include negative scenarios
- Do NOT include explanations
- Use Given / When / Then
- Use simple wording
- Start directly with Feature:

Business Requirement:
{requirement}
"""
