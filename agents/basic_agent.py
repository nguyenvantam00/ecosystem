"""
basic_agent.py

V0.1: random policy, không cần neural network.

    Observation -> Random Policy -> Action

Mục đích không phải tạo AI mạnh, mà kiểm tra:
    Kernel của ecosystem có hoạt động không?
"""

from __future__ import annotations
import random
from typing import Any

from ecosystem.agent import Agent
from ecosystem.action import Action


class BasicAgent(Agent):
    def __init__(self, seed: int | None = None):
        super().__init__()
        self.rng = random.Random(seed)

    def decide(self, observation: Any) -> Action:
        return self.rng.choice(Action.all())
