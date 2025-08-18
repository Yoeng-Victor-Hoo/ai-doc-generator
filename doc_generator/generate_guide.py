import os
import re
import argparse

def read_text_file(file_path):
    """读取txt文件或无后缀文件的内容（用utf-8编码）"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def parse_fields_from_text(text):
    """
    从文本中用正则提取【字段名】及其对应内容
    返回字典 {字段名:内容}
    """
    pattern = r'【([^】]+)】'
    matches = list(re.finditer(pattern, text))

    data = {}
    for i, match in enumerate(matches):
        key = match.group(1)
        start = match.end()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        value = text[start:end].strip()
        # 如果字段多次出现，内容合并，用换行隔开
        if key in data:
            data[key] += '\n' + value
        else:
            data[key] = value
    return data

def fill_template(template_path, data_dict):
    """读取模板文本，处理条件块和字段替换"""

    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()

    # 先处理条件块
    # 匹配 <!-- if 字段名 --> 到 <!-- endif 字段名 --> 之间的内容
    pattern_if_block = re.compile(
        r'<!-- if (.*?) -->\s*(.*?)\s*<!-- endif \1 -->',
        re.DOTALL)

    def replace_if_block(m):
        key = m.group(1)
        block_content = m.group(2)
        value = data_dict.get(key, '').strip()
        if value:
            # 字段有内容，保留块内部内容，并替换内部的【字段名】
            # 这里内部内容可能还有占位符，单独替换该字段的内容即可
            # 或者调用整体替换，简单起见，先替换该字段
            # 之后再全局替换会处理其他占位符
            # 特殊处理，把【key】替换为value
            block_content_replaced = re.sub(re.escape(f'【{key}】'), value, block_content)
            return block_content_replaced
        else:
            # 无内容，删除整个区块
            return ''

    template = pattern_if_block.sub(replace_if_block, template)

    # 再全局替换所有【字段名】
    for key, value in data_dict.items():
        pattern = re.escape(f'【{key}】')
        template = re.sub(pattern, value, template)

    # 剩余占位符替换成内容待补充
    def replace_placeholder(m):
        key = m.group(0)[1:-1]
        return f'【{key} 内容待补充】'

    template = re.sub(r'【[^】]+】', replace_placeholder, template)

    return template

def main(input_folder):
    assert os.path.isdir(input_folder), f"输入文件夹不存在：{input_folder}"

    combined_data = {}

    # 支持后缀txt或者无后缀的文件
    for fname in os.listdir(input_folder):
        if fname.lower().endswith('.txt') or '.' not in fname:
            fpath = os.path.join(input_folder, fname)
            text = read_text_file(fpath)
            data = parse_fields_from_text(text)
            print(f"更新内容：{list(data.keys())}")
            for k, v in data.items():
                if k in combined_data:
                    combined_data[k] += '\n' + v
                else:
                    combined_data[k] = v

    input_folder_name = os.path.basename(os.path.normpath(input_folder))
    output_folder = f'output-{input_folder_name}'
    os.makedirs(output_folder, exist_ok=True)

    templates = {
        'intro': './templates/intro.md',
        'env': './templates/env.md',
        'agent': './templates/agent.md',
        'protocol': './templates/protocol.md',
    }

    for name, tpl_path in templates.items():
        filled_text = fill_template(tpl_path, combined_data)
        output_file = os.path.join(output_folder, f'output_project_{name}.md')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(filled_text)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='解析输入文件夹下的txt和无后缀文件，替换模板')
    parser.add_argument('--input', type=str, required=True, help='输入文件夹路径，文件为txt或无后缀名文本文件')
    args = parser.parse_args()

    main(args.input)
    
### python generate_guide.py --input ./input-docx