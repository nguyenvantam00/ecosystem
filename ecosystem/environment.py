"""
environment.py

Trái tim của ecosystem.

    (s_{t+1}, r_t) = E(s_t, a_t)

Environment chịu trách nhiệm:
    - reset()   : khởi tạo lại trạng thái ban đầu
    - observe() : trả về observation cho agent (o_t = O(s_t))
    - step()    : nhận action, trả về (state mới, reward, done, info)
    - update()  : cập nhật các biến nội tại không phụ thuộc agent (thời tiết, thời gian...)
    - change()  : thay đổi "luật chơi" của environment (dùng ở các version sau, V0.7+)

Đây là lớp trừu tượng (base class). Các environment cụ thể
(GridWorld, ResourceWorld, DynamicWorld...) kế thừa từ đây.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, Dict, Tuple

from .state import State
from .action import Action


class Environment(ABC):
    def __init__(self):
        self.state: State = State()

    @abstractmethod
    def reset(self) -> Any:
        """Khởi tạo lại environment, trả về observation ban đầu o_0."""
        raise NotImplementedError

    @abstractmethod
    def observe(self) -> Any:
        """o_t = O(s_t) - những gì agent được phép nhìn thấy."""
        raise NotImplementedError

    @abstractmethod
    def step(self, action: Action) -> Tuple[Any, float, bool, Dict[str, Any]]:
        """
        (s_{t+1}, r_t) = E(s_t, a_t)

        Trả về: (observation, reward, done, info)
        """
        raise NotImplementedError

    def update(self) -> None:
        """Cập nhật nội tại của environment, độc lập với agent (mặc định: không làm gì)."""
        self.state.time += 1

    def change(self) -> None:
        """
        Thay đổi luật chơi của environment.
        V0.1 chưa dùng - để sẵn chỗ cho V0.7+ (Environment modifies agents / rules change).
        """
        pass
