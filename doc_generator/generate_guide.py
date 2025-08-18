import re
import os

def parse_input_txt(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 匹配字段名部分，形如【字段名】
    pattern = r'【([^】]+)】'
    keys_pos = [(m.group(1), m.start()) for m in re.finditer(pattern, content)]

    data = {}
    for i in range(len(keys_pos)):
        key, start = keys_pos[i]
        end = keys_pos[i+1][1] if i+1 < len(keys_pos) else len(content)
        value = content[start:end].strip()
        # 去掉开头字段名【字段名】
        value = re.sub(rf'^【{re.escape(key)}】', '', value).strip()
        data[key] = value

    return data


def fill_template(template_path, data_dict, output_path):
    with open(template_path, 'r', encoding='utf-8') as f:
        template = f.read()

    # 处理可选区块
    # 匹配示例：
    # <!-- if key -->
    # ... some content ...
    # <!-- endif key -->

    pattern = r'<!-- if (\w+) -->(.*?)<!-- endif \1 -->'
    def replacer(m):
        key = m.group(1)
        block_content = m.group(2)
        value = data_dict.get(key, '').strip()
        if not value:
            # 无内容，删除整个区块
            return ''
        else:
            # 有内容，替换区块内所有【字段】占位符（仅替换key对应的，也可以替换所有）
            # 这里为了完整，替换所有有对应key的字段
            def inner_replace(match):
                k = match.group(0)[1:-1]  # 去除 【和】
                return data_dict.get(k, '【内容待补充】')
            return re.sub(r'【[^】]+】', inner_replace, block_content)

    # 先处理所有可选区块
    template = re.sub(pattern, replacer, template, flags=re.S)

    # 再替换普通占位符
    for key, val in data_dict.items():
        placeholder = f'【{key}】'
        template = template.replace(placeholder, val)

    # 替换剩余没被替换的占位符
    template = re.sub(r'【[^】]+】', '【内容待补充】', template)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(template)

    print(f"生成完成，输出文件：{output_path}")

if __name__ == '__main__':
    os.makedirs('./output', exist_ok=True)
    fill_template('./templates/intro.md', parse_input_txt('./input/intro.txt'), './output/output_project_intro.md')
    print(parse_input_txt('./input/env.txt').keys())
    fill_template('./templates/env.md', parse_input_txt('./input/env.txt'), './output/output_project_env.md')