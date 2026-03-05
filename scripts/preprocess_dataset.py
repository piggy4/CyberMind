"""
CyberMind Dataset Preprocessing Script (Example)
"""

import json
from pathlib import Path

DATA_DIR = Path("../dataset/sample_episode")

def load_episode():
    """Load sample episode data from JSON files."""
    obs = json.load(open(DATA_DIR / "observation.json"))
    act = json.load(open(DATA_DIR / "action.json"))
    
    return obs, act


def main():
    """Main preprocessing function."""
    obs, act = load_episode()
    
    print("Observation:", obs)
    print("Action:", act)


if __name__ == "__main__":
    main()