"""
simulation.py

Vòng đời của một episode:

    Environment -> Observation -> Agent -> Action -> Environment -> Reward
    -> Agent learning -> repeat

    s_t -> o_t -> a_t -> (r_t, s_{t+1})
"""

from __future__ import annotations
from typing import Any, Dict, List

from .environment import Environment
from .agent import Agent


class Simulation:
    def __init__(self, environment: Environment, agent: Agent, max_steps: int = 100):
        self.environment = environment
        self.agent = agent
        self.max_steps = max_steps

    def run_episode(self) -> Dict[str, Any]:
        observation = self.environment.reset()
        total_reward = 0.0
        steps = 0
        done = False
        goal_reached = False

        while not done and steps < self.max_steps:
            action = self.agent.act(observation)
            next_observation, reward, done, info = self.environment.step(action)

            self.agent.learn(observation, action, reward, next_observation)
            self.agent.remember(observation, action, reward)

            observation = next_observation
            total_reward += reward
            steps += 1

            self.environment.update()

            if info.get("goal_reached"):
                goal_reached = True

        return {
            "steps": steps,
            "reward": total_reward,
            "goal_reached": goal_reached,
        }
