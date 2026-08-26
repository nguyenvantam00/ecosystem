"""
state.py

Định nghĩa trạng thái của thế giới (world state).

    s_t ∈ S

State chỉ mô tả DỮ LIỆU, không chứa logic thay đổi trạng thái.
Logic thay đổi (s_t -> s_{t+1}) thuộc về Environment.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, Tuple


@dataclass
class State:
    position: Tuple[int, int] = (0, 0)
    resources: float = 0.0
    population: int = 1
    time: int = 0
    environmental_variables: Dict[str, Any] = field(default_factory=dict)

    def copy(self) -> "State":
        return State(
            position=self.position,
            resources=self.resources,
            population=self.population,
            time=self.time,
            environmental_variables=dict(self.environmental_variables),
        )
