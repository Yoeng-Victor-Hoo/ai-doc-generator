"""
文档生成脚本 - 直接运行即可
使用方法：python generate_docs.py
"""

import os
import yaml
from pathlib import Path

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
    
    # 生成元素表格
    elements_table = ""
    for element in config['environment']['elements']:
        elements_table += f"| **{element['name']}** | {element['symbol']} | {element['description']} |\n"
    
    # 生成计分规则
    scoring_rules = ""
    for rule in config['scoring']['rules']:
        scoring_rules += f"- **{rule['name']}**：{rule['detail']}\n"
    
    # 生成图片引用
    map_image = ""
    for img in config.get('images', []):
        if img['key'] == 'map_overview':
            map_image = f'<img src={{require(\'{img["path"]}\').default}} alt="{img["alt_text"]}" style={{{{width: \'40%\'}}}} />'
            break
    
    content = f"""---
title: 项目简介
sidebar_position: 1
sidebar_label: 项目简介
sidebar_class_name: 'bold'
---

## 任务介绍

{config['task']['description']}，最终能够**{config['task']['main_objective']}**，并在此过程中尽可能{'、'.join(config['task']['sub_objectives'])}。

<br />

{map_image}

## 场景概述

本任务使用{config['environment']['map_size'][0]}x{config['environment']['map_size'][1]}地图，场景包含起点、终点、宝箱、障碍物等核心元素。

### 元素介绍

| 元素 | 图例 | 说明 |
| :---: | :---: | --- |
{elements_table}

**其他特性**
- 观测范围：以智能体为中心{config['environment']['view_size'][0]}x{config['environment']['view_size'][1]}的视野
- 最大步数：{config['environment']['max_steps']}步
- 评估配置：在创建训练任务和评估任务时，元素配置方式有所不同，具体请查看[开发指南-环境配置](../env#环境配置)部分

<br />

### 计分规则

总积分 = {config['scoring']['total_formula']}

{scoring_rules}

**注意**：{config['scoring']['timeout_rule']}

<br />

---

*最后更新：自动生成*
*版本：{config['project']['version']}*
"""
    
    return content

def generate_env_doc(config):
    """生成环境详述文档"""
    
    # 生成配置参数表格
    config_table = ""
    for param in config['environment']['config_params']:
        config_table += f"| **{param['name']}** | {param['type']} | {param['default']} | {param['description']} |\n"
    
    # 生成观测信息表格
    observation_table = ""
    for feature in config['observation']['features']:
        observation_table += f"| **{feature['name']}** | {feature['type']} | {feature['description']} |\n"
    
    # 生成额外信息表格
    extra_info_table = ""
    for info in config['observation']['extra_info']:
        extra_info_table += f"| **{info['name']}** | {info['type']} | {info['description']} |\n"
    
    # 生成环境监控表格
    env_metrics_table = ""
    for metric in config['monitoring']['environment_metrics']:
        env_metrics_table += f"| **{metric['name']}** | {metric['description']} |\n"
    
    content = f"""---
title: 环境详述
sidebar_position: 2
sidebar_label: 环境详述
sidebar_class_name: 'bold'
---

## 环境配置

在智能体和环境的交互中，首先会调用`env.reset`方法，该方法接受一个`usr_conf`参数，这个参数通过读取配置文件的内容来实现定制化的环境配置。

```python
# usr_conf为用户传入的环境配置
obs, extra_info = env.reset(usr_conf=usr_conf)
```

配置文件中包含以下配置信息：

| 数据名 | 数据类型 | 默认值 | 数据描述 |
| :---: | :---: | :---: | :---: |
{config_table}

默认配置：
```yaml
{config['evaluation']['default_config']}
```

> **补充说明**：
> 1. **环境配置仅在训练时生效**，请按上表所述进行配置文件的配置。
> 2. **评估配置**：{config['evaluation']['config_description']}

<br />

## 环境数据

在调用`env.reset`与`env.step`接口时，会返回环境当前的状态。其中`env.reset`接口只返回`obs`和`extra_info`数据，而`env.step`接口会返回更多的环境数据。

```python
# 环境重置
obs, extra_info = env.reset(usr_conf=usr_conf)
# 环境步进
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

### 观测信息

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
{observation_table}

### 额外信息

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
{extra_info_table}

### 动作空间

{config['action_space']['description']}，动作空间大小为{config['action_space']['size']}。

- **动作范围{config['action_space']['actions'][0]['range']}**：{config['action_space']['actions'][0]['description']}
- **动作范围{config['action_space']['actions'][1]['range']}**：{config['action_space']['actions'][1]['description']}

<br />

## 环境监控信息

监控面板中包含了**env**模块，表示**环境指标**数据，详细说明如下：

| 指标名称 | 字段描述 |
| :---: | :---: |
{env_metrics_table}

<br />

---
"""
    
    return content

def generate_agent_doc(config):
    """生成智能体详述文档"""
    
    # 生成特征处理表格
    features_table = ""
    for feature in config['observation']['features']:
        features_table += f"| **{feature['name']}** | {feature['type']} | {feature['description']} |\n"
    
    # 生成算法介绍
    algorithms_section = ""
    for algo in config['algorithms']:
        advantages = "、".join(algo['advantages'])
        disadvantages = "、".join(algo['disadvantages'])
        algorithms_section += f"""
### {algo['name']} 算法

{algo['description']}。

**优点**：{advantages}

**缺点**：{disadvantages}

<br />
"""
    
    # 生成算法监控表格
    algo_metrics_table = ""
    for metric in config['monitoring']['algorithm_metrics']:
        algo_metrics_table += f"| **{metric['name']}** | {metric['description']} |\n"
    
    # 生成模型保存限制
    save_limits = ""
    for algo in config['algorithms']:
        save_limits += f"  - {algo['name']}：{algo['save_limit']}次\n"
    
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

观测信息包含了特征数据，以下是从环境中获取到的原始observation描述：

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
{features_table}

#### 合法动作

在环境中的某一时刻，不是所有的动作都可以被执行，因此我们需要向模型输入legal action，将网络结果进行掩码（masking）从而避免不符合规则的动作被输出。

在默认设置里，legal_action的输入为二维，第一维代表移动方向，第二维代表超级闪现方向。
- 在超级闪现可以使用时，移动和超级闪现都被允许预测，因此我们返回 [1, 1]。
- 在超级闪现冷却时，超级闪现不被允许输出，因此我们返回[1, 0]。

#### 观测视野范围

智能体观测到的地图范围是有限的，我们在观测空间中提供的视野域范围是以英雄为中心，分别向"上、下、左、右"四个方向拓宽范围的观察域（size={config['environment']['view_size'][0]}x{config['environment']['view_size'][1]}）。

### 特征处理

代码包仅提供了简单的智能体实现，用户可以仔细阅读[环境详述](../env)，根据自己对环境的理解，进行特征工程、奖励开发等工作，不断提升智能体的能力。

---

## 算法介绍

我们在代码包中提供了{len(config['algorithms'])}个算法，同时还提供了一个**diy**模板算法文件夹，用户可在该文件夹中自定义算法实现。
{algorithms_section}

## 算法监控信息

监控面板中包含了**algorithm**模块，展示**算法指标**数据，以下是本环境中提供的算法指标的详细说明。

| 指标名称 | 说明 |
| :---: | :---: |
{algo_metrics_table}

<br />

---

## 模型保存限制策略

为了避免用户保存模型的频率过于频繁，开悟平台对模型保存会有安全限制，限制规则详情如下：

- 保存模型的频率限制: 2次/分钟
- 单个任务保存模型的次数限制：
{save_limits}

<br />

---

## 模型评估模式

在评估模式中，用户需要在提交任务界面进行环境配置，提供的默认配置如下：

```yaml
{config['evaluation']['default_config']}
```

另外，训练模式时，用户一般使用agent.predict方法进行决策；而在评估模式时，平台会调用agent.exploit方法进行决策。

<br />

---
"""
    
    return content

def main():
    """主函数"""
    print("🚀 开始生成文档...")
    
    # 检查配置文件
    if not os.path.exists('project_config.yaml'):
        print("❌ 错误：找不到 project_config.yaml 文件")
        print("请确保配置文件存在且名称正确")
        return
    
    try:
        # 加载配置
        config = load_config()
        print("✅ 配置文件加载成功")
        
        # 确保输出目录存在
        output_dir = ensure_output_dir()
        print(f"✅ 输出目录创建: {output_dir}")
        
        # 生成文档
        docs = {
            'intro.md': generate_intro_doc(config),
            'env.md': generate_env_doc(config), 
            'agent.md': generate_agent_doc(config)
        }
        
        # 写入文件
        for filename, content in docs.items():
            filepath = output_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ 生成文档: {filepath}")
        
        print(f"\n🎉 文档生成完成！")
        print(f"📁 输出目录: {output_dir.absolute()}")
        print(f"📝 生成文件: {', '.join(docs.keys())}")
        
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        print("请检查配置文件格式是否正确")

if __name__ == "__main__":
    main()