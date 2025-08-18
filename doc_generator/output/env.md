---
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
| **treasure_id** | list of int | [] | 宝箱id，数组，id取值范围：0~9 |
| **treasure_count** | int | 0 | 生成随机宝箱时的宝箱数量，取值范围为0~10 |
| **treasure_random** | bool | False | 是否生成随机宝箱，false表示固定宝箱，true表示随机宝箱 |
| **max_step** | int | 1000 | 最大步数，取值范围1~2000 |


默认配置：
```yaml
[env_conf]
# 宝箱id，数组，id取值范围：0~9
treasure_id = []
# 生成随机宝箱时的宝箱数量
treasure_count = 0  
# 是否生成随机宝箱
treasure_random = false
# 最大步数
max_step = 1000

```

> **补充说明**：
> 1. **环境配置仅在训练时生效**，请按上表所述进行配置文件的配置。
> 2. **评估配置**：评估时用户需要在提交任务界面进行宝箱配置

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
| **map_info** | array[51][51] | 以英雄为中心的局部地图信息 |
| **position** | array[2] | 智能体当前位置坐标[x, y] |
| **legal_action** | array[2] | 合法动作掩码，[移动方向, 超级闪现方向] |
| **super_flash_cd** | int | 超级闪现冷却时间 |


### 额外信息

| 数据名 | 数据类型 | 数据描述 |
| :---: | :---: | :---: |
| **frame_no** | int | 当前环境实例运行时的帧号 |
| **terminated** | int | 当前环境实例是否结束 |
| **truncated** | int | 当前环境实例是否异常或中断 |


### 动作空间

16维离散动作空间，动作空间大小为16。

- **动作范围0-7**：8个移动方向（上下左右及4个斜角方向）
- **动作范围8-15**：8个超级闪现方向（需要检查冷却时间）

<br />

## 环境监控信息

监控面板中包含了**env**模块，表示**环境指标**数据，详细说明如下：

| 指标名称 | 字段描述 |
| :---: | :---: |
| **episode_length** | 每局游戏步数 |
| **success_rate** | 成功到达终点的比例 |
| **treasure_collected** | 每局收集的宝箱数量 |


<br />

---
