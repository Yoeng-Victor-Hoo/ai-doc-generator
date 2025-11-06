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
obs, extra_info = env.reset(usr_conf=usr_conf)
```

`train_env_conf.toml`中包含以下配置信息：

| 数据名              | <span style={{whiteSpace: "nowrap"}}>数据类型</span> | 数据描述                                                                                                                                        | <span style={{whiteSpace: "nowrap"}}>默认值</span>  |
| :-------------------: | :--------: | ----------------------------------------------------------------------------------------------------------------------------------------------- | :-------: |
| **treasure_random** | bool     | 是否生成随机宝箱，false表示固定宝箱，true表示随机宝箱。若开启固定，则使用treasure_id生成固定宝箱。若开启随机，则使用treasure_count生成随机宝箱。 | false   |
| **treasure_count**  | int      | 生成随机宝箱时的宝箱数量，仅在treasure_random = true时生效，取值范围为0~10。-1表示随机。                                                                    | 0       |
| **treasure_id**     | list of int     | 生成固定宝箱时的宝箱编号，仅在treasure_random = false时生效，取值范围为1~10。                                                                    | [ ]     |
| **monster_speed**   | int      | 怪物移动速度（英雄移速为3600mm/s），取值范围为0~3600。-1表示随机。                                                                  | 1000    |
| **monster_interval** | int      | 第二个怪物出现间隔，即预测多少步后出现第二个怪物，取值范围为0~500。-1表示随机。                                                                | 300     |
| **max_step**        | int      | 单局最大步数，取值范围为1~2000。                                                                  | 2000    |

> **💡 补充说明**：
> 1. **`train_env_conf.toml`文件中的配置仅在训练时生效**，请按上表数据描述进行配置。若配置错误，训练任务会变为"失败"状态，此时可以通过查看**env模块的错误日志**进行排查。
> 2. 若需调整模型评估任务时的配置，用户需要通过腾讯开悟平台创建评估任务并完成环境配置，详细参数见[智能体模型评估模式](../agent#模型评估模式)。

`train_env_conf.toml`采用的默认配置：

```yaml
[env_conf]
# 是否生成随机宝箱，布尔值，false表示固定宝箱，true表示随机宝箱。
# 若开启固定，则使用treasure_id生成固定宝箱。
# 若开启随机，则使用treasure_count生成随机宝箱。
# 默认值为false。
treasure_random = false

# 生成随机宝箱时的宝箱数量，仅在treasure_random = true时生效，整型，取值范围为0~10，-1表示随机，默认值为0。
treasure_count = 0

# 生成固定宝箱时的宝箱编号，仅在treasure_random = false时生效，数组，取值范围为1~10，默认值为[]。
# id不可重复。如果需要固定生成0个宝箱则传入[]。
treasure_id = []

# 怪物移动速度（英雄移速为3600mm/s），整型，取值范围为0~3600，-1表示随机，默认值为1000。
monster_speed = 1000

# 第二个怪物出现间隔，即预测多少步后出现第二个怪物，整型，取值范围为0~500，-1表示随机，默认值为300。
monster_interval = 300

# 单局最大步数，整型，取值范围为1~2000，默认值为2000。
max_step = 2000
```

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

智能体的视野范围是以自己为中心，分别向上、下、左、右四个方向拓宽100格的正方形区域，即101*101的视野矩阵。

### 观测信息（observation）

观测信息包含了特征数据`feature`及当前合法动作`legal_act`：

|  数据名   |  数据类型   | 数据描述 |
| :-------: | :---------: | :------: |
|  feature  | InfinityvalleyFeature | 特征数据 |
| legal_act | list of int | 合法动作 |

其中`InfinityvalleyFeature`包含以下数据：

|  数据名   |  数据类型   | 数据描述 |
| :-------: | :---------: | :------: |
| norm_pos | FloatPosition | 归一化后的绝对坐标 |
| grid_pos | Position | 网格坐标 |
| start_pos | RelativePosition | 起点的相对位置 |
| monster_pos | list of RelativePosition | 怪物的相对位置 |
| treasure_pos | list of RelativePosition | 宝箱的相对位置 |
| obstacle_map | list of int | 周边障碍物信息 |
| memory_map | list of float | 周边记忆地图信息 |
| treasure_map | list of int | 周边宝箱信息 |

### 得分信息

`score_info`包含即时得分和总得分信息：

|   数据名        |  数据类型   |  数据描述   |
| :---------:     | :--------: | :--------: |
|  score     |  float        |  即时得分（当前步数得分情况）     |
| total_score  | float     | 总得分  |

### 额外信息（extra_info）

|   数据名        |  数据类型   |  数据描述   |
| :---------:     | :--------: | :--------: |
|  result_code    |  int       |  错误码     |
| result_message  | string     | 错误信息    |
| frame_state     | FrameState | 当前环境实例的当前状态数据  |
|  game_info      |  GameInfo  |  当前环境实例的额外信息   |
|  score_info     |  ScoreInfo |  当前环境实例的得分信息   |

其中`frame_state`包含：

|   数据名        |  数据类型   |  数据描述   |
| :---------:     | :--------: | :--------: |
|  frame_no     |  int       |  当前帧号     |
| heroes   | InfinityvalleyHero     | 英雄状态    |
| monsters      | InfinityvalleyMonster | 怪物状态  |
|  organs       |  InfinityvalleyOrgan  |  物件状态   |

`game_info`包含：

|   数据名        |  数据类型   |  数据描述   |
| :---------:     | :--------: | :--------: |
|  score     |  float        |  即时得分     |
| total_score   | float      | 总得分    |
| step_no      | int | 当前步数  |
|  pos       |  InfinityvalleyPosition  |  英雄当前位置   |
|  treasure_count      |  int |  收集到的宝箱数量   |
|  treasure_score       |  int |  收集到的宝箱得分   |

## 动作空间

无限之谷的动作空间与王者1v1保持一致，智能体有8个移动方向。智能体在执行一个动作时，会朝该动作的方向持续移动3帧（1步），然后再等待下一次动作指令。

`env.step(act)` 里的 `act` 的合法取值为 {0, 1, 2, 3, 4, 5, 6, 7}，对应8个方向的移动。

### 合法动作

智能体在道路中可以正常移动，当遇到障碍物时，将紧贴障碍物边缘移动（参考王者里的撞墙移动）。

### 执行逻辑

- 智能体每步移动持续3帧
- 遇到障碍物时紧贴边缘移动
- 碰到怪物时任务失败
- 收集宝箱获得积分

### 时间信息

**步**(step)和**帧**(frame)存在映射关系：
- 1步 = 3帧
- 每步智能体会持续移动3帧

<br />

---

## 环境监控信息

监控面板中包含了**env**模块，表示**环境指标**数据，详细说明如下。

|      指标名称       | 说明                                                                                                                                            |
| :-----------------: | ----------------------------------------------------------------------------------------------------------------------------------------------- |
|      **score**      | 该面板包含两个指标：<br /> total_score：任务结束时的总积分。<br />treasure_score：任务结束时收集到的宝箱奖励。       |
|      **steps**      | 该面板包含两个指标：<br /> max_steps：任务设置的最大步数。<br /> finished_steps：任务结束时所用的步数。 |
|    **treasure**     | 该面板包含两个指标：<br /> total_treasures：任务设置的宝箱个数。<br /> collected_treasures：任务结束时收集到的宝箱个数。                        |
| **monster_info** | 该面板包含指标：<br /> monster_speed：怪物移动速度。<br /> monster_interval：第二个怪物出现间隔。 |

<br />

---