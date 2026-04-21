# dl_fixer.py
# 极简主义：零第三方框架依赖，纯净标准流处理。
# 破壁者命令行交互入口 v3.0，适配自然语言审判机制。

import os
import sys
import argparse
from main_agent import auto_fix_code

def print_banner():
    """
    极客级终端横幅，彰显破壁者系统标识。
    """
    banner = """
    ██████╗ ██╗         ███████╗██╗██╗  ██╗███████╗██╗  ██╗
    ██╔══██╗██║         ██╔════╝██║╚██╗██╔╝██╔════╝██║  ██║
    ██║  ██║██║  █████╗ █████╗  ██║ ╚███╔╝ █████╗  ███████║
    ██║  ██║██║  ╚════╝ ██╔══╝  ██║ ██╔██╗ ██╔══╝  ██╔══██║
    ██████╔╝███████╗    ██║     ██║██╔╝ ██╗███████╗██║  ██║
    ╚═════╝ ╚══════╝    ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
         [ AI Auto-Correction Sandbox Engine v3.0 ]
           架构设计: 破壁者 | 核心驱动: DeepSeek
    """
    print(banner)

def main():
    # 构建严谨的命令行参数解析器
    parser = argparse.ArgumentParser(
        description="【破壁者】AI 代码自动纠错与逻辑审判工具 v3.0 (纯 Python 标准库构建)",
        formatter_class=argparse.RawTextHelpFormatter
    )
    
    # 必填位置参数
    parser.add_argument(
        "file_path", 
        type=str, 
        help="需要修复的 Python 目标物理文件路径 (例如: ./buggy_script.py)"
    )
    
    # 必填具名参数
    parser.add_argument(
        "-k", "--key", 
        type=str, 
        required=True, 
        help="DeepSeek API 鉴权密钥 (sk-...)"
    )
    
    # 选填参数：替换为自然语言业务要求
    parser.add_argument(
        "-r", "--requirements", 
        type=str, 
        default=None, 
        help="【新增】自然语言描述的代码业务要求。若填写，代码跑通后将强制执行 AI 逻辑审判"
    )
    
    # 选填参数：最大重试次数
    parser.add_argument(
        "-m", "--max-retries", 
        type=int, 
        default=3, 
        help="物理熔断阈值，大模型最大尝试修复次数 (默认: 3)"
    )

    args = parser.parse_args()

    print_banner()

    # 防御性编程，检查目标物理文件是否存在
    target_file = args.file_path
    if not os.path.isfile(target_file):
        print(f"[!] 系统中断：无法定位目标文件。请检查路径是否正确 -> {target_file}")
        sys.exit(1)

    # 将磁盘文件加载为内存态代码字符串
    print(f"[*] 正在读取目标源码流: {target_file}")
    try:
        with open(target_file, "r", encoding="utf-8") as f:
            initial_code = f.read()
    except Exception as e:
        print(f"[!] 致命错误：读取源文件失败 - {str(e)}")
        sys.exit(1)

    # 启动底层沙盒执行器与主引擎，注入审判要求参数
    print("[*] 正在向 AI 调度中枢注入代码并启动破壁纠错进程...")
    fixed_code = auto_fix_code(
        initial_code=initial_code,
        api_key=args.key,
        max_retries=args.max_retries,
        requirements=args.requirements
    )

    # 构建无损新文件路径 (原名_fixed.py)
    base_dir, file_name = os.path.split(target_file)
    name_only, ext = os.path.splitext(file_name)
    
    if not ext:
        ext = ".py"
        
    new_file_name = f"{name_only}_fixed{ext}"
    new_file_path = os.path.join(base_dir, new_file_name)

    # 将重组后的净代码固化到磁盘
    try:
        with open(new_file_path, "w", encoding="utf-8") as f:
            f.write(fixed_code)
    except Exception as e:
        print(f"[!] 致命错误：修复完成，但文件固化阶段遭遇 I/O 异常 - {str(e)}")
        sys.exit(1)

    # 输出绝对路径，完成用户交互闭环
    absolute_path = os.path.abspath(new_file_path)
    print("\n=======================================================")
    print("[+] 破壁重构完成！底层物理隔离与逻辑法庭均已通过。")
    print(f"[+] 纯净代码物理路径: {absolute_path}")
    print("=======================================================\n")

if __name__ == "__main__":
    main()