import yaml
from datetime import datetime

def approve_scenario(scenario_name: str, approver: str):
    approval = {
        "scenario": scenario_name,
        "approved_by": approver,
        "approved_at": datetime.utcnow().isoformat(),
        "status": "APPROVED"
    }

    with open("approval.yaml", "w") as f:
        yaml.dump(approval, f)

    return approval
