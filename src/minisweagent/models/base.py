from abc import ABC, abstractmethod
from typing import Dict, Any, List

class BaseModel(ABC):
    """
    抽象基类，定义模型通信层的统一接口。
    """
    @abstractmethod
    def query(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        调用模型并返回结构化数据，其中包含解析出的 actions 及 cost。
        """
        pass
