"""
grid_world.py

Environment đầu tiên: một lưới ô vuông đơn giản.

    ........
    ..X.....
    ..X.....
    ..X.....
    A....G..

    A = Agent, G = Goal, X = obstacle

Đây chỉ là điểm khởi đầu. Kế hoạch tiến hóa:
    GridWorld -> ResourceWorld -> DynamicWorld -> EcosystemWorld
"""

from __future__ import annotations
import random
from typing import Any, Dict, List, Tuple

from ecosystem.environment import Environment
from ecosystem.action import Action
from ecosystem.state import State


class GridWorld(Environment):
    def __init__(self, width: int = 8, height: int = 5, num_obstacles: int = 3, seed: int | None = None):
        super().__init__()
        self.width = width
        self.height = height
        self.num_obstacles = num_obstacles
        self.rng = random.Random(seed)
        self.goal: Tuple[int, int] = (width - 2, height - 1)
        self.obstacles: List[Tuple[int, int]] = []

    def _random_free_cell(self, forbidden: set) -> Tuple[int, int]:
        while True:
            cell = (self.rng.randrange(self.width), self.rng.randrange(self.height))
            if cell not in forbidden:
                return cell

    def reset(self) -> Any:
        self.state = State(position=(0, self.height - 1), time=0)
        self.goal = (self.width - 2, self.height - 1)

        forbidden = {self.state.position, self.goal}
        self.obstacles = []
        for _ in range(self.num_obstacles):
            cell = self._random_free_cell(forbidden)
            self.obstacles.append(cell)
            forbidden.add(cell)

        return self.observe()

    def observe(self) -> Any:
        return {
            "position": self.state.position,
            "goal": self.goal,
            "obstacles": tuple(self.obstacles),
            "time": self.state.time,
        }

    def step(self, action: Action) -> Tuple[Any, float, bool, Dict[str, Any]]:
        x, y = self.state.position
        dx, dy = 0, 0
        if action == Action.UP:
            dy = -1
        elif action == Action.DOWN:
            dy = 1
        elif action == Action.LEFT:
            dx = -1
        elif action == Action.RIGHT:
            dx = 1

        new_x = min(max(x + dx, 0), self.width - 1)
        new_y = min(max(y + dy, 0), self.height - 1)
        new_pos = (new_x, new_y)

        if new_pos in self.obstacles:
            new_pos = (x, y)  # bị chặn, không di chuyển được
            reward = -0.5
        else:
            reward = -0.1  # phí thời gian, khuyến khích đi nhanh

        self.state.position = new_pos

        goal_reached = new_pos == self.goal
        if goal_reached:
            reward += 10.0

        done = goal_reached
        info = {"goal_reached": goal_reached}

        return self.observe(), reward, done, info

    def render(self) -> str:
        rows = []
        for y in range(self.height):
            row = []
            for x in range(self.width):
                cell = (x, y)
                if cell == self.state.position:
                    row.append("A")
                elif cell == self.goal:
                    row.append("G")
                elif cell in self.obstacles:
                    row.append("X")
                else:
                    row.append(".")
            rows.append("".join(row))
        return "\n".join(rows)
