from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseEnvironment(ABC):
    """
    抽象基类，定义环境执行层的统一接口。
    """
    @abstractmethod
    def execute(self, command: str) -> Dict[str, Any]:
        """
        执行命令并返回结构化结果。
        """
        pass
