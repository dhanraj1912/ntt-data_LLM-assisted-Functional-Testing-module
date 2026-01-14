from .action_whitelist import ALLOWED_ACTIONS

def validate_scenario(text: str):
    lines = text.lower().split("\n")

    for line in lines:
        if line.startswith(("when", "and")):
            if not any(action in line for action in ALLOWED_ACTIONS):
                return False, f"Invalid action detected: {line}"

    return True, "Scenario validation passed"
