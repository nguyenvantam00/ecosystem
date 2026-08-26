"""
agent.py

Agent không được biết toàn bộ environment - chỉ nhận observation.

    o_t = O(s_t)
    a_t = π_θ(o_t)

Cấu trúc:
    observe()  - nhận observation từ environment
    decide()   - chọn action dựa trên observation (chính sách π)
    act()      - alias tiện dụng, gọi decide()
    learn()    - cập nhật policy dựa trên reward (V0.1: no-op, dùng random policy)
    remember() - lưu lại lịch sử (memory), phục vụ intelligence/ ở version sau
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, List

from .action import Action


class Agent(ABC):
    def __init__(self):
        self.memory: List[Any] = []

    @abstractmethod
    def decide(self, observation: Any) -> Action:
        """a_t = π_θ(o_t)"""
        raise NotImplementedError

    def observe(self, observation: Any) -> Any:
        return observation

    def act(self, observation: Any) -> Action:
        return self.decide(observation)

    def learn(self, observation: Any, action: Action, reward: float, next_observation: Any) -> None:
        """V0.1: không học gì cả (random policy). Đây là chỗ để cắm RL sau này."""
        pass

    def remember(self, observation: Any, action: Action, reward: float) -> None:
        self.memory.append((observation, action, reward))
