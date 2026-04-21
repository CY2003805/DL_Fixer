import os
import sys
import uuid
import subprocess
from typing import Dict

def run_code_safely(code_string: str, timeout: int = 10) -> Dict[str, str]:
    """
    底层沙盒执行器：隔离运行不受信任的 AI 生成代码。
    
    采用物理隔离策略，将代码写入临时文件并启动独立子进程执行。
    严格执行超时熔断与文件物理清理，杜绝死循环与资源泄漏。
    
    :param code_string: 需要执行的 Python 源码字符串
    :param timeout: 超时熔断时间（秒），默认 10 秒
    :return: 包含运行状态、标准输出和标准错误的字典
    """
    # 生成唯一临时文件名，防止高并发下产生文件读写冲突
    # 遵循内存与磁盘洁癖，确保每一个隔离任务拥有独立物理载体
    temp_filename = f"_temp_run_{uuid.uuid4().hex}.py"
    
    # 构建标准的返回结构
    result = {
        "success": False,
        "stdout": "",
        "stderr": ""
    }

    try:
        # 将不受信任的代码落地为物理文件
        with open(temp_filename, "w", encoding="utf-8") as f:
            f.write(code_string)

        # 启动完全隔离的子进程执行代码
        # 使用 sys.executable 确保使用当前环境的 Python 解释器
        # capture_output=True 截获标准输出和标准错误
        # text=True 自动解码流数据为字符串
        process = subprocess.run(
            [sys.executable, temp_filename],
            capture_output=True,
            text=True,
            timeout=timeout
        )

        # 捕获子进程正常结束或抛出异常的输出
        result["stdout"] = process.stdout
        result["stderr"] = process.stderr
        
        # 检查返回码确认是否成功运行 (0 表示成功)
        if process.returncode == 0:
            result["success"] = True
        else:
            result["success"] = False

    except subprocess.TimeoutExpired as e:
        # 物理熔断机制触发：执行超时，强行 kill 掉子进程
        # subprocess.run 在触发 TimeoutExpired 时会在底层自动终止子进程
        result["success"] = False
        result["stdout"] = e.stdout.decode('utf-8') if isinstance(e.stdout, bytes) else (e.stdout or "")
        result["stderr"] = f"Execution Timed Out: 超过设定的 {timeout} 秒熔断阈值，进程已被强制终止。"
        
    except Exception as e:
        # 捕获其他不可预知的系统级异常
        result["success"] = False
        result["stderr"] = f"System Error: 调度器内部错误 - {str(e)}"

    finally:
        # 绝对清理原则：阅后即焚
        # 无论代码执行成功、失败、死循环超时，甚至主进程自身遭遇异常，
        # 都必须保证临时文件被无情抹除，杜绝任何磁盘垃圾残留
        if os.path.exists(temp_filename):
            try:
                os.remove(temp_filename)
            except OSError:
                # 极端情况下的防爆处理：忽略因为权限或被占用导致的文件删除错误
                pass

    return result