"""
Simple episode visualizer
"""

import json
from pathlib import Path

DATA_DIR = Path("../dataset/sample_episode")

def main():
    """Visualize episode data."""
    obs = json.load(open(DATA_DIR / "observation.json"))
    
    print("Agent position:", obs["agent_position"])
    print("Visible objects:", obs["visible_objects"])


if __name__ == "__main__":
    main()