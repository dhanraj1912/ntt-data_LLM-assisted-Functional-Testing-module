from app.llm.scenario_generator import generate_scenarios
from app.llm.feature_writer import save_feature
from app.validation.scenario_validator import validate_scenario
from app.approval.approval_manager import approve_scenario
from app.execution.executor import run_behave

requirement = """
A user should be able to log in successfully.
"""

print("Generating happy-path scenario...")
scenario = generate_scenarios(requirement)
print(scenario)

valid, message = validate_scenario(scenario)
print(message)

if not valid:
    print("Validation failed. Stopping.")
    exit(1)

feature_path = save_feature(scenario, "login_happy_path")
print(f"Feature saved at: {feature_path}")

approve_scenario("Login Happy Path", "QA Lead")
print("Approved. Running tests...")

run_behave()
