import os
import subprocess
from typing import Dict, Any, Optional
from .base import BaseEnvironment

class LocalEnvironment(BaseEnvironment):
    """
    本地命令执行环境，基于 subprocess 实现。
    符合宪法原则：支持输出截断和结构化返回。
    """
    
    TRUNCATION_LIMIT = 10000
    KEEP_CHARS = 5000

    def __init__(self, cwd: Optional[str] = None, timeout: int = 300):
        self.cwd = cwd or os.getcwd()
        self.timeout = timeout

    def execute(self, command: str) -> Dict[str, Any]:
        """
        执行 Shell 命令并捕获输出。
        """
        try:
            # 执行命令
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.cwd,
                text=True,
                capture_output=True,
                timeout=self.timeout
            )
            
            stdout = result.stdout or ""
            stderr = result.stderr or ""
            
            # 合并输出并按宪法规则截断
            combined_output = self._process_output(stdout, stderr)
            
            return {
                "output": combined_output,
                "returncode": result.returncode,
                "status": "success" if result.returncode == 0 else "error"
            }
            
        except subprocess.TimeoutExpired as e:
            # 处理超时
            stdout = (e.stdout or b"").decode("utf-8", errors="replace")
            stderr = (e.stderr or b"").decode("utf-8", errors="replace")
            return {
                "output": self._process_output(stdout, stderr) + "\n[ERROR]: Command timed out.",
                "returncode": -1,
                "status": "timeout"
            }
        except Exception as e:
            # 处理其他非预期异常
            return {
                "output": f"[FATAL ERROR]: {str(e)}",
                "returncode": -1,
                "status": "fatal"
            }

    def _process_output(self, stdout: str, stderr: str) -> str:
        """
        根据宪法原则对输出进行合并与截断：
        如果总长度 > 10000，则保留头 5000 和尾 5000。
        """
        # 合并标准输出和错误输出
        full_output = stdout
        if stderr:
            full_output += f"\n[STDERR]\n{stderr}"
        
        full_output = full_output.strip()
        
        if len(full_output) <= self.TRUNCATION_LIMIT:
            return full_output
        
        # 触发截断逻辑
        elided_count = len(full_output) - (self.KEEP_CHARS * 2)
        truncated_output = (
            full_output[:self.KEEP_CHARS] +
            f"\n\n... [省略 {elided_count} 字符] ...\n\n" +
            full_output[-self.KEEP_CHARS:]
        )
        return truncated_output
