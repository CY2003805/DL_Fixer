import json
import re
import requests
from typing import Optional

def chat_with_deepseek(system_prompt: str, user_prompt: str, api_key: str) -> str:
    """
    极简底层通信模块：使用原生 requests 库直连大语言模型。
    绝不引入臃肿的第三方 SDK，降低系统依赖树复杂度，彻底规避 SDK 版本黑洞。
    
    :param system_prompt: 系统级指令，用于设定 Agent 行为边界
    :param user_prompt: 用户输入/当前需要分析的代码错误上下文
    :param api_key: DeepSeek API 鉴权密钥
    :return: LLM 返回的原始文本流（发生网络熔断或异常时返回空字符串）
    """
    url = "https://api.deepseek.com/chat/completions"
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.2  # 降低生成随机性，确保纠错代码的收敛性与稳定性
    }
    
    try:
        # 网络请求强制物理熔断：15秒无响应直接抛出异常，杜绝请求挂起导致的主线程假死（API 资金跑飞防线 1）
        response = requests.post(
            url, 
            headers=headers, 
            data=json.dumps(payload), 
            timeout=15
        )
        
        # 拦截非 200 级 HTTP 状态码（如 401 鉴权失败，429 限流等）
        response.raise_for_status()
        
        response_data = response.json()
        return response_data.get("choices", [])[0].get("message", {}).get("content", "")
        
    except requests.exceptions.Timeout:
        # 捕获超时熔断
        print("[!] 架构师系统警告：大模型 API 请求触发物理熔断 (Timeout >= 15s)")
        return ""
    except requests.exceptions.RequestException as e:
        # 捕获其他网络级异常（如 DNS 解析失败、TCP 连接被重置等）
        print(f"[!] 架构师系统警告：底层网络通信发生致命异常 - {str(e)}")
        return ""


def extract_python_code(full_text: str) -> str:
    """
    精准提取大模型回复中的纯代码部分。
    兼容 ```python ... ```，通用的 ``` ... ```，以及不带代码块的纯文本。
    """
    # 尝试匹配 ```python 格式的代码块 (re.DOTALL 让 . 匹配换行符)
    match = re.search(r"```python\s*(.*?)\s*```", full_text, re.DOTALL | re.IGNORECASE)
    if match:
        return match.group(1).strip()
    
    # 尝试匹配普通的 ``` 格式代码块
    match_generic = re.search(r"```\s*(.*?)\s*```", full_text, re.DOTALL)
    if match_generic:
        return match_generic.group(1).strip()
    
    # 如果都没有，大模型可能直接给出了纯代码，原样返回
    return full_text.strip()