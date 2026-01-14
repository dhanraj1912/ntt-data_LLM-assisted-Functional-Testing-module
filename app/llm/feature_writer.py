import os
from datetime import datetime

FEATURE_DIR = "features/generated"

def save_feature(feature_text: str, feature_name: str):
    os.makedirs(FEATURE_DIR, exist_ok=True)

    # 🔥 REMOVE markdown fences if present
    cleaned = (
        feature_text
        .replace("```gherkin", "")
        .replace("```", "")
        .strip()
    )

    filename = f"{feature_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.feature"
    path = os.path.join(FEATURE_DIR, filename)

    with open(path, "w") as f:
        f.write(cleaned)

    return path
