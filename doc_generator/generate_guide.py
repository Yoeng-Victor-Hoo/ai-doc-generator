import re

def parse_input_txt(file_path):
    """
    解析输入txt，将内容按照字段名存入字典
    假设每个字段以'字段名:'开头，内容直到下一个字段名
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 找所有字段名（中文或英文，结尾为冒号）
    pattern = r'([\u4e00-\u9fa5a-zA-Z0-9_]+):'
    keys_pos = [(m.group(1), m.start()) for m in re.finditer(pattern, content)]

    data = {}
    for i in range(len(keys_pos)):
        key, start = keys_pos[i]
        end = keys_pos[i+1][1] if i+1 < len(keys_pos) else len(content)
        value = content[start:end].strip()
        # 去掉 "字段名:" 行只保留内容
        value = re.sub(rf'^{re.escape(key)}:', '', value).strip()
        data[key] = value

    return data


def fill_template(template_path, data_dict, output_path):
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()

    # 替换所有 【字段】 占位符
    for key, val in data_dict.items():
        placeholder = f'【{key}】'
        template = template.replace(placeholder, val)

    # 如果模板里还有未替换的【xxx】，替换为“内容待补充”
    template = re.sub(r'【[^】]+】', '【内容待补充】', template)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(template)

    print(f"生成完成，输出文件：{output_path}")


if __name__ == '__main__':
    data = parse_input_txt('./input/intro.txt')
    fill_template('./templates/intro.md', data, 'output_project_intro.md')