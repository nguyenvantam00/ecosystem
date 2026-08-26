"""
action.py

V0.1 chỉ cần 4 hành động di chuyển cơ bản.
Sau này mở rộng: EAT, COLLECT, BUILD, COMMUNICATE, REST...
"""

from enum import Enum


class Action(Enum):
    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"

    @classmethod
    def all(cls):
        return list(cls)
