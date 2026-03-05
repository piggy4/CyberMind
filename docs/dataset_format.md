# CyberMind Dataset Format

CyberMind uses a structured episode format for embodied AI training.

Each episode contains three components:

- observation
- action
- metadata

## Observation

Environment state including:

- agent pose
- sensor view
- nearby objects

## Action

Agent output command.

Example:

move_forward  
turn_left  
place_block

## Metadata

Information about task and environment.