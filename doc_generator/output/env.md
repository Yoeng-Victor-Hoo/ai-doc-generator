---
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
| **param1** | int | 0 | 参数描述 |
| **param2** | bool | False | 参数描述 |

默认配置：
```toml
[env_conf]
# 参数描述
param1 = 0
# 参数描述
param2 = false
```

> **补充说明**：
> 1. **环境配置仅在训练时生效**，请按上表所述进行配置文件的配置。若配置错误，`env.reset`会在调用超时后返回Error，无法获取任务状态，训练不会正常进行，您可以通过监控界面查看**错误日志**进行排查。
> 2. **评估配置** 模型评估时，用户需要通过开悟平台创建评估任务并完成任务的环境配置。

<img src={require('../static/img/地图名.png').default} alt="地图名" style={{width: '40%'}} />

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
