import os
import yaml
from pathlib import Path
from datetime import datetime

def load_config():
    """加载项目配置"""
    with open('project_config.yaml', 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def ensure_output_dir():
    """确保输出目录存在"""
    output_dir = Path('output')
    output_dir.mkdir(exist_ok=True)
    return output_dir

def generate_intro_doc(config):
    """生成项目简介文档"""
    
    # 生成任务介绍
    task_intro = f"{config['task']['description']}，最终能够{config['task']['main_objective']}，并在此过程中尽可能{'、'.join(config['task']['sub_objectives'])}。"
    
    # 提取元素名称
    element_names = [elem['name'] for elem in config['environment']['elements']]
    elements_str = '、'.join(element_names)
    
    # 生成计分规则
    scoring_rules = []
    for rule in config['scoring']['rules']:
        scoring_rules.append(f"- **{rule['name']}**：{rule['description']}即获得**{rule['points']}**积分。{rule.get('detail', '')}")
    
    # 生成地图元素表格
    element_rows = []
    for elem in config['environment']['elements']:
        element_rows.append(f"| **{elem['name']}** | {elem['description']} |")
    
    content = f"""---
title: 项目简介
sidebar_position: 1
sidebar_label: 项目简介
sidebar_class_name: 'bold'
---

## 任务介绍

{task_intro}

<br />

<img src={{require('../static/img/地图名.png').default}} alt="地图名" style={{{{width: '40%'}}}} />

## 场景介绍

本任务使用{config['environment']['map_size'][0]}x{config['environment']['map_size'][1]}的地图，场景包含{elements_str}等核心元素。

### 地图

| 元素 | 说明 |
| :------: | -------------- |
{chr(10).join(element_rows)}

### 计分规则

总积分 = {config['scoring']['total_formula']}
{chr(10).join(scoring_rules)}

注意：{config['scoring'].get('timeout_rule', '超时任务的总积分为0')}

<br />

---
"""
    
    return content

def generate_env_doc(config):
    """生成环境详述文档"""
    
    # 生成配置参数表格
    config_rows = []
    for param in config['environment']['config_params']:
        config_rows.append(f"| **{param['name']}** | {param['type']} | {param['default']} | {param['description']} |")
    
    # 生成默认配置
    default_config_lines = []
    for param in config['environment']['config_params']:
        default_value = param['default']
        if param['type'] == 'bool':
            default_value = str(default_value).lower()
        elif param['type'] == 'string':
            default_value = f'"{default_value}"'
        default_config_lines.append(f"# {param['description']}")
        default_config_lines.append(f"{param['name']} = {default_value}")
    
    content = f"""---
title: 环境详述
sidebar_position: 2
sidebar_label: 环境详述
sidebar_class_name: 'bold'
---

## 环境配置

在智能体和环境的交互中，首先会调用`env.reset`方法，该方法接受一个`usr_conf`参数，这个参数通过读取配置文件的内容来实现定制化的环境配置。因此，用户可以通过修改配置文件中的内容来调整环境配置。

```python
# usr_conf为用户传入的环境配置
obs, extra_info = env.reset(usr_conf=usr_conf)
```

配置文件中包含以下配置信息：

| 数据名 | 数据类型 | 默认值 | 数据描述 |
| :---: | :---: | :---: | :---: |
{chr(10).join(config_rows)}

默认配置：
```toml
[env_conf]
{chr(10).join(default_config_lines)}
```

> **补充说明**：
> 1. **环境配置仅在训练时生效**，请按上表所述进行配置文件的配置。若配置错误，`env.reset`会在调用超时后返回Error，无法获取任务状态，训练不会正常进行，您可以通过监控界面查看**错误日志**进行排查。
> 2. **评估配置** 模型评估时，用户需要通过开悟平台创建评估任务并完成任务的环境配置。

<img src={{require('../static/img/地图名.png').default}} alt="地图名" style={{{{width: '40%'}}}} />

<br />

## 环境数据

在调用`env.reset`与`env.step`接口时，会返回环境当前的状态，如下所示。其中`env.reset`接口只返回`obs`和`extra_info`数据，而`env.step`接口会返回更多的环境数据。

```python
# usr_conf为用户传入的环境配置
obs, extra_info = env.reset(usr_conf=usr_conf)
# act为用户传入的动作
frame_no, _obs, terminated, truncated, _extra_info = env.step(act)
```

### 环境信息

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
| frame_no | int | 当前环境实例运行时的帧号 |
| observation | Observation | 环境实例的观测信息 |
| terminated | int | 当前环境实例是否结束 |
| truncated | int | 当前环境实例是否异常或中断 |
| extra_info | ExtraInfo | 环境实例的可选额外信息 |

其中`feature`数据的设计开发及具体描述请参考[智能体详述](./agent.md#特征处理)部分

---

### 额外信息

#### `extra_info`

为环境对训练框架和工作流提供的额外信息，作为提供给智能体的观测信息的补充。

【todo】需补充表格

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
| **【待补充】** | | |

### 动作空间

【todo】需补充内容

### 时间信息

**步**(step)和**帧**(frame)存在一定映射关系。

- **步**是强化学习环境中的一个时间单位，表示智能体在环境中执行一个动作并接收反馈的过程。
- **帧**是场景的一个时间单位，表示场景的一个完整更新周期。

【todo】需补充具体映射关系

<br />

---

## 环境监控信息

监控面板中包含了**env**模块，表示**环境指标**数据，详细说明如下。

【todo】需补充表格

| 指标名称 | 字段描述 |
| :---: | :---: |
| **【待补充】** | |

<br />

---
"""
    
    return content

def generate_agent_doc(config):
    """生成智能体详述文档"""
    
    # 生成算法列表
    algorithm_sections = []
    algorithm_limits = []
    for algo in config.get('algorithms', []):
        algorithm_sections.append(f"### {algo['name']} 算法\n\n{algo['description']}\n\n【todo】需补充算法详细说明")
        algorithm_limits.append(f"  - {algo['name']}：{algo.get('save_limit', 100)}次")
    
    content = f"""---
title: 智能体详述
sidebar_position: 3
sidebar_label: 智能体详述
sidebar_class_name: 'bold'
---

我们在代码包中提供了智能体的简单实现，本文将对该部分内容进行讲解，包括特征处理和奖励处理等。

### 观测信息与处理

#### `observation`
为环境在交互中对智能体可见的信息，区别于环境内部状态信息。可以在`observation_process`函数中对这些局部观测信息进行处理。

```python
def observation_process(self, obs, extra_info):
    feature, legal_action, reward = self.preprocessor.process([obs, extra_info], self.last_action)
```

观测信息包含了特征数据`feature`，以下是从环境中获取到的原始observation描述：

【todo】需补充表格

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
| feature | 【待补充】 | 特征数据 |
| **【待补充】** | | |

#### 合法动作

在环境中的某一时刻，不是所有的动作都可以被执行，因此我们需要向模型输入legal action，将网络结果进行掩码（masking）从而避免不符合规则的动作被输出。

【todo】需补充合法动作说明

#### 观测视野范围

智能体观测到的地图范围是有限的，我们在观测空间中提供的视野域范围是以英雄为中心的观察域（size={config['environment']['view_size'][0]}x{config['environment']['view_size'][1]}）。

### 特征处理

【todo】需补充表格

| 字段 | 字段维度 | 字段描述 |
| :---: | :---: | :---: |
| **【待补充】** | | |

### 奖励处理

【todo】需补充表格

| 字段 | 字段维度 | 字段描述 |
| :---: | :---: | :---: |
| **【待补充】** | | |

代码包仅提供了简单的智能体实现，用户可以仔细阅读[环境详述](../env)和[数据协议](../protocol)，根据自己对环境的理解，进行特征工程、奖励开发等工作，不断提升智能体的能力。

---

## 算法介绍

我们在代码包中提供了多个算法，同时还提供了一个**diy**模板算法文件夹，用户可在该文件夹中自定义算法实现。

{chr(10).join(algorithm_sections) if algorithm_sections else '【todo】需补充算法介绍'}

<br />

## 算法监控信息

监控面板中包含了**algorithm**模块，展示**算法指标**数据，以下是本环境中提供的算法指标的详细说明。

| 指标名称 | 说明 |
| :---: | :---: |
| **reward** | 最近10局平均每局的累积回报，反应了智能体的能力，正常训练情况下指标应该是震荡向上。 |
| **【待补充】** | |

<br />

---

## 模型保存限制策略

为了避免用户保存模型的频率过于频繁，开悟平台对模型保存会有安全限制，不同的任务会有不同的限制，限制规则详情如下：

- 保存模型的频率限制: 2次/分钟
- 单个任务保存模型的次数限制：（不同算法的限制不同）
{chr(10).join(algorithm_limits) if algorithm_limits else '  - 【待补充】'}

<br />

---

## 模型评估模式

在评估模式中，评估时用户需要在提交任务界面进行配置，提供的默认配置如下：

```toml
{config.get('evaluation', {}).get('default_config', '# 【todo】需补充评估配置')}
```

另外，训练模式时，用户一般使用agent.predict方法进行决策；而在评估模式时，平台会调用agent.exploit方法进行决策，一般情况下，模型在训练和评估时的决策会因算法不同和用户设计不同，而有不同的行为，这部分由用户定义和实现。

<br />

---
"""
    
    return content

def generate_protocol_doc():
    """生成数据协议文档"""
    
    content = """---
title: 数据协议
sidebar_position: 4
sidebar_label: 数据协议
sidebar_class_name: 'bold'
---

【todo】需补充数据协议内容
"""
    
    return content

def main():
    """主函数"""
    print("🚀 开始生成文档...")
    print("=" * 50)
    
    # 检查配置文件
    if not os.path.exists('project_config.yaml'):
        print("❌ 错误：找不到 project_config.yaml 文件")
        print("请确保配置文件存在且名称正确")
        return
    
    try:
        # 加载配置
        config = load_config()
        print("✅ 配置文件加载成功")
        print(f"📝 项目名称: {config.get('project', {}).get('name', '未知')}")
        print(f"📌 版本: {config.get('project', {}).get('version', 'v1.0')}")
        print("-" * 50)
        
        # 确保输出目录存在
        output_dir = ensure_output_dir()
        
        # 生成文档
        docs = {
            'intro.md': generate_intro_doc(config),
            'env.md': generate_env_doc(config), 
            'agent.md': generate_agent_doc(config),
            'protocol.md': generate_protocol_doc()
        }
        
        # 写入文件
        for filename, content in docs.items():
            filepath = output_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ 生成文档: {filename}")
        
        print("-" * 50)
        print(f"文档生成完成！")
        print(f"输出目录: {output_dir.absolute()}")
        print(f"生成文件: {', '.join(docs.keys())}")
        print(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("\n注意：文档中包含【todo】标记的部分需要手动补充完善")
        print("=" * 50)
        
    except KeyError as e:
        print(f"❌ 配置文件缺少必要字段: {e}")
        print("请检查 project_config.yaml 中的配置项是否完整")
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        print("请检查配置文件格式是否正确")

if __name__ == "__main__":
    main()