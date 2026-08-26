import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ecosystem import Simulation
from environments.grid_world import GridWorld
from agents.basic_agent import BasicAgent


def test_episode_runs_and_returns_metrics():
    environment = GridWorld(width=6, height=4, num_obstacles=2, seed=1)
    agent = BasicAgent(seed=1)
    simulation = Simulation(environment, agent, max_steps=100)

    metrics = simulation.run_episode()

    assert "steps" in metrics
    assert "reward" in metrics
    assert "goal_reached" in metrics
    assert metrics["steps"] > 0
    assert metrics["steps"] <= 100


def test_grid_world_reset_places_agent_and_goal_apart():
    environment = GridWorld(width=6, height=4, num_obstacles=2, seed=2)
    environment.reset()
    assert environment.state.position != environment.goal


if __name__ == "__main__":
    test_episode_runs_and_returns_metrics()
    test_grid_world_reset_places_agent_and_goal_apart()
    print("All tests passed.")
