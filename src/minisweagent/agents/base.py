from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseAgent(ABC):
    @abstractmethod
    def run(self, task: str) -> Dict[str, Any]:
        """执行任务闭环，直至命中终态"""
        pass
