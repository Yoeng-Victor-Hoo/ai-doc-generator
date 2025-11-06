---
title: 智能体详述  
sidebar_position: 3
sidebar_label: 智能体详述
sidebar_class_name: 'bold'
---

## 智能体属性

### 基本属性
- **阵容**：鲁班七号
- **数量**：1
- **移动速度**：3600mm/s
- **英雄技能**：无
- **召唤师技能**：无

### 感知能力
- **视野域**：以智能体为中心，101×101的正方形区域（向上下左右各拓展100格）
- **动作空间**：8个方向（建议提高动作空间的连续性）

## 训练框架

### 支持算法
- DQN
- Policy Gradient (PG)  
- Actor-Critic (AC)
- PPO
- 自定义算法 (DIY)

### 训练模式
- 分布式训练
- 业务框架：KaiwuDRL 小规模

### 代码开发要求
- 按课程内容进行代码简配
- 从特征、神经网络、算法优化器、奖励、超参等维度简配
- 接入算法库、模型组件库
- 特征不可与场景数据耦合
- 支持用户自定义特征、奖励、算法、神经网络和workflow

## 模型管理

### 模型保存
- 默认提供合理的模型保存代码（如每30分钟保存一个模型）
- 支持用户自行实现模型保存逻辑

### 模型检测配置
```yaml
model_manage_configs:
  max_step: 500
  model_size_limit: -1
```

## 评估配置

### 评估规则
```yaml
model_assess_configs:
  assess_rule: "direct"
  abs: false
  quick_review: true
  max_quota_battle_round: -1
  max_concurrent_battle_round: -1
```

### 评估指标
- **得分**：所有任务的总得分 ÷ 任务数
- **步数**：所有任务的总步数 ÷ 任务数  
- **宝箱收集数**：所有任务的总宝箱数 ÷ 任务数

所有平均数统一保留两位小数。