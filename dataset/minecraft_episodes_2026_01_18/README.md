# Minecraft Agent Episodes (2026-01-18)

This dataset contains a collection of Minecraft agent gameplay recordings from January 18, 2026. These videos demonstrate various agent behaviors, from atomic tasks to complex environmental interactions.

## 📂 Dataset Structure

```
dataset/minecraft_episodes_2026_01_18/
├── atomic_tasks/
│   ├── mine_iron_ore.mp4
│   └── chop_tree_and_craft_chain.mp4
└── environmental_interaction/
    ├── place_block_scaffold.mp4
    ├── lava_avoidance_success.mp4
    ├── lava_avoidance_fail.mp4
    ├── sense_darkness_place_torch.mp4
    ├── build_bridge.mp4
    └── gravity_awareness_fail.mp4
```

## 📝 Content Description

### Atomic Tasks

This category includes recordings of agents performing fundamental, single-objective tasks.

- **`mine_iron_ore.mp4`**: Agent successfully locates and mines iron ore.
- **`chop_tree_and_craft_chain.mp4`**: A complex sequence where the agent chops down a tree, collects wood, and crafts items.

### Environmental Interaction

This category showcases the agent's ability to perceive and react to its environment.

- **`place_block_scaffold.mp4`**: Agent places blocks to build a scaffold for reaching higher places.
- **`lava_avoidance_success.mp4`**: Agent correctly identifies and navigates around a lava pit.
- **`lava_avoidance_fail.mp4`**: Agent fails to recognize a lava pit, resulting in an unsuccessful attempt.
- **`sense_darkness_place_torch.mp4`**: Agent perceives a dark area and places a torch to illuminate it.
- **`build_bridge.mp4`**: Agent constructs a bridge to cross a gap.
- **`gravity_awareness_fail.mp4`**: Agent fails to account for gravity, leading to a fall.

## 💡 Usage

This dataset is intended for:

- **Behavioral Cloning**: Training models to imitate the observed agent behaviors.
- **Reinforcement Learning**: Designing reward functions based on successful task completion.
- **Agent Evaluation**: Assessing the capabilities and failure modes of embodied AI agents.
- **Qualitative Analysis**: Studying agent decision-making in various scenarios.

## 🛠️ Technical Details

- **Format**: MP4 Video
- **Resolution**: Varies (typically 1920x1080)
- **Source**: Minecraft gameplay recordings

This dataset provides valuable insights into agent performance and is a key resource for developing more robust and intelligent embodied agents.