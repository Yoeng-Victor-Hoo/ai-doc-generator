---
title: 环境详述
sidebar_position: 2
sidebar_label: 环境详述
sidebar_class_name: 'bold'
---

## 环境配置

在智能体和环境的交互中，首先会调用`env.reset`方法，该方法接受一个`usr_conf`参数，这个参数通过读取`train_env_conf.toml`文件的内容来实现定制化的环境配置。因此，用户可以通过修改`train_env_conf.toml`文件中的内容来调整环境配置。

```python
# usr_conf为用户传入的环境配置
这里放具体的代码实现，如：
obs, extra_info = env.reset(usr_conf=usr_conf)
或
usr_conf = read_usr_conf("train_env_conf.toml", logger)
observation, extra_info = env.reset(usr_conf=usr_conf)
```

`train_env_conf.toml`中包含以下配置信息：

【环境配置表格】

> **💡 补充说明**：
> 1. **`train_env_conf.toml`文件中的配置仅在训练时生效**，请按上表数据描述进行配置。若配置错误，训练任务会变为“失败”状态，此时可以通过查看**env模块的错误日志**进行排查。
> 2. 若需调整模型评估任务时的配置，用户需要通过腾讯开悟平台创建评估任务并完成环境配置，详细参数见[智能体模型评估模式](../agent#模型评估模式)。

`train_env_conf.toml`采用的默认配置：

```yaml

【环境配置代码】

```

【环境图片】

<br />

## 环境信息

|   数据名    |  数据类型    |             数据描述              |
| :---------: | :---------: | :------------------------------: |
|  frame_no   |    int      |        当前环境实例运行时的帧号        |
|  observation     | Observation |      环境实例的观测信息            |
| terminated  |    int      | 当前环境实例是否结束    |
|  truncated  |    int      |     当前环境实例是否异常或中断       |
| extra_info |  ExtraInfo  |      环境实例的可选额外信息       |

### 视野范围

【视野范围】

### 观测信息（observation）

【观测信息】

### 额外信息（extra_info）

【额外信息】

## 动作空间

【动作空间】

### 合法动作

【合法动作】


<!-- if 时间信息 -->
### 时间信息（可选）

```
**步**(step)和**帧**(frame)存在一定映射关系。

**步**是强化学习环境中的一个时间单位，表示智能体(agent)在环境中执行一个动作并接收反馈的过程。在每一步中，智能体选择一个动作，环境根据该动作更新状态，并返回新的状态、奖励和终止信号。

**帧**是场景的一个时间单位，表示场景的一个完整更新周期。在每一帧中，场景的所有元素都会根据当前的状态和输入进行更新。

【时间信息】
```
<!-- endif 时间信息 -->

<br />

---

## 环境监控信息

监控面板中包含了**env**模块，表示**环境指标**数据，详细说明如下。


【环境监控信息】

<br />

---
