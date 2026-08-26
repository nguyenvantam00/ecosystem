"""
main.py

    Create Environment
          |
    Create Agent
          |
    Create Simulation
          |
    Run Episode
          |
    Collect Metrics
"""

from ecosystem import Simulation
from environments.grid_world import GridWorld
from agents.basic_agent import BasicAgent


def main():
    environment = GridWorld(width=8, height=5, num_obstacles=3, seed=42)
    agent = BasicAgent(seed=42)
    simulation = Simulation(environment, agent, max_steps=200)

    metrics = simulation.run_episode()

    print("Episode 1")
    print(f"Steps: {metrics['steps']}")
    print(f"Reward: {metrics['reward']:.1f}")
    print(f"Goal reached: {metrics['goal_reached']}")


if __name__ == "__main__":
    main()
