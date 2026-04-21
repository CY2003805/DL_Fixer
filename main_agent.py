# main_agent.py
# 极简主义：零第三方框架依赖，纯净标准流处理。
# 破壁者架构 v3.0：引入 LLM 逻辑审判环节，物理阻断“无脑跑通但逻辑跑偏”的代码。

from core_runner import run_code_safely
from llm_api import chat_with_deepseek, extract_python_code
from agent_prompts import SYSTEM_PROMPT, ERROR_FIX_PROMPT, JUDGE_PROMPT

def auto_fix_code(initial_code: str, api_key: str, max_retries: int = 5, requirements: str = None) -> str:
    """
    破壁者主引擎 v3.0：AI 自动纠错调度中枢与逻辑法庭。
    
    :param initial_code: 初始（可能存在 Bug 的）原始代码
    :param api_key: LLM API 鉴权密钥
    :param max_retries: 物理熔断阈值（最大重试次数），默认 5 次
    :param requirements: 自然语言编写的代码业务要求（可选），用于触发审判环节
    :return: 修复成功并审判通过的代码，或触发熔断时的最后一次代码
    """
    current_code = initial_code
    
    # 强制物理熔断防线：有限次尝试，杜绝审判与纠错的无限死锁递归
    for attempt in range(1, max_retries + 1):
        print(f"[*] 架构师主引擎：正在执行隔离沙盒测试 (第 {attempt}/{max_retries} 次尝试)...")
        
        # 步骤 1：物理沙盒隔离执行
        result = run_code_safely(current_code)
        is_success = result.get("success", False)
        stdout = result.get("stdout", "")
        stderr = result.get("stderr", "")
        
        error_log = ""
        
        # 步骤 2：执行状态与智能审判分支
        if is_success:
            if requirements:
                print("[*] 沙盒运行通过，正在唤醒大模型进行逻辑审判...")
                # 注入变量至审判提示词（假设 JUDGE_PROMPT 接收这三个变量）
                judge_prompt = JUDGE_PROMPT.format(
                    code=current_code, 
                    requirements=requirements, 
                    stdout=stdout
                )
                
                judge_result = chat_with_deepseek(SYSTEM_PROMPT, judge_prompt, api_key)
                
                # 严格判定：是否包含 FAIL 信号
                if judge_result and "FAIL" in judge_result.upper():
                    # 精准提取 FAIL 后面的原因
                    fail_reason = judge_result.upper().split("FAIL", 1)[-1].strip()
                    if not fail_reason:
                        fail_reason = judge_result # 兜底获取全量结果
                        
                    # 强行构建逻辑报错日志，打回重新修复
                    error_log = f"[逻辑驳回] 代码未报错，但未能通过业务要求审判！\n目标要求: {requirements}\n审判拒绝原因: {fail_reason}"
                    print(f"[-] 逻辑审判未通过 (第 {attempt} 次)：\n{error_log}")
                else:
                    # 不包含 FAIL 或明确 PASS，视为终极成功
                    print("[+] 破壁且审判成功：代码执行无异常，且完全符合自然语言业务要求！")
                    return current_code
            else:
                print("[+] 破壁成功：代码隔离运行通过，无异常抛出 (未配置审判要求)。")
                return current_code
        else:
            # 原生标准错误流捕获
            error_log = stderr if stderr else "Unknown Runtime Error"
            print(f"[-] 捕获到运行时异常 (第 {attempt} 次)：\n{error_log}")
            
        # 步骤 3：物理熔断拦截
        if attempt == max_retries:
            print(f"[!] 物理熔断触发：已达到最大重试上限 {max_retries} 次，修复彻底失败。")
            break
            
        # 步骤 4：调用 DeepSeek 进行代码重构
        print("[*] 正在跨端调用 DeepSeek 进行错误溯源与代码重组...")
        fix_prompt = ERROR_FIX_PROMPT.format(
            code=current_code, 
            error_log=error_log
        )
        
        llm_response = chat_with_deepseek(SYSTEM_PROMPT, fix_prompt, api_key)
        
        if not llm_response:
            print("[!] 系统级异常：大模型通信链路崩溃或超时，强制中断主引擎。")
            break
            
        # 步骤 5：精准剥离 Markdown 外壳，覆盖进入下一计算周期
        current_code = extract_python_code(llm_response)

    return current_code