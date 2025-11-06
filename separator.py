#!/usr/bin/env python3
import os
import re
import sys
from datetime import datetime

def get_next_folder_number(base_dir='claude_output'):
    """
    获取下一个可用的文件夹编号
    """
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)
        return 1
    
    # 查找已存在的编号文件夹
    existing_numbers = []
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path) and item.isdigit():
            existing_numbers.append(int(item))
    
    # 返回下一个编号
    if existing_numbers:
        return max(existing_numbers) + 1
    else:
        return 1

def split_claude_output(input_file='temp_output.txt', base_dir='claude_output'):
    """
    从temp_output.txt中提取三个md文件并保存到编号文件夹
    """
    print("脚本开始运行...")
    print(f"当前工作目录: {os.getcwd()}")
    
    # 获取下一个文件夹编号
    folder_number = get_next_folder_number(base_dir)
    output_dir = os.path.join(base_dir, str(folder_number))
    
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    print(f"创建目录: {output_dir}")
    
    # 读取输入文件
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"成功读取文件，长度: {len(content)} 字符")
    except FileNotFoundError:
        print(f"错误: 找不到文件 {input_file}")
        print(f"当前目录下的文件: {os.listdir('.')}")
        return False
    except Exception as e:
        print(f"读取文件错误: {e}")
        return False
    
    # 定义要提取的文件
    files_to_extract = ['intro.md', 'env.md', 'agent.md']
    
    # 提取每个文件
    extracted_count = 0
    for filename in files_to_extract:
        print(f"\n正在处理: {filename}")
        # 构建正则表达式模式 - 修改这里以匹配实际格式
        pattern = rf'===\s*{re.escape(filename)}\s*开始\s*===\s*\n```markdown\n(.*?)\n```\s*\n===\s*{re.escape(filename)}\s*结束\s*==='
        
        # 搜索匹配
        match = re.search(pattern, content, re.DOTALL)
        
        if match:
            # 提取内容
            file_content = match.group(1).strip()
            print(f"  找到内容，长度: {len(file_content)} 字符")
            
            # 写入文件
            output_path = os.path.join(output_dir, filename)
            try:
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(file_content)
                print(f"  ✓ 成功生成: {output_path}")
                extracted_count += 1
            except Exception as e:
                print(f"  ✗ 写入 {filename} 失败: {e}")
        else:
            print(f"  ✗ 未找到 {filename} 的内容")
            # 调试：显示前200个字符
            print(f"  调试信息 - 文件开头内容:")
            print(content[:200])
    
    # 创建一个信息文件记录生成时间
    if extracted_count > 0:
        info_file = os.path.join(output_dir, '_info.txt')
        with open(info_file, 'w', encoding='utf-8') as f:
            f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"提取文件数: {extracted_count}/{len(files_to_extract)}\n")
            f.write(f"文件夹编号: {folder_number}\n")
        print(f"\n创建信息文件: {info_file}")
    
    # 输出总结
    print(f"\n总结: 成功提取 {extracted_count}/{len(files_to_extract)} 个文件")
    print(f"文件保存在: {output_dir}/")
    
    return extracted_count == len(files_to_extract)

if __name__ == "__main__":
    print("Python版本:", sys.version)
    
    # 执行分割
    success = split_claude_output()
    
    print("\n按Enter键退出...")
    input()
    
    # 返回状态码
    exit(0 if success else 1)
    