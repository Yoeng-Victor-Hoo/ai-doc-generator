# 📄 AI开发文档生成器

## ⚠️ 重要声明

**本项目为个人学习项目，仅供技术演示。使用前请务必阅读此声明。**

**示例文档来源**：`templates/` 目录中的文档改编自腾讯开悟AI Arena竞赛的公开学习资料，版权归腾讯开悟平台所有，仅用于演示工具功能。

---

### 关于示例文档的版权说明

本项目 `templates/` 目录下的示例文档（intro.md、env.md、agent.md）改编自腾讯开悟AI Arena"重返秘境"竞赛的公开开发文档。

**版权声明**：
- 示例文档版权归腾讯开悟平台所有
- 本项目仅将其作为工具功能演示用途
- 如权利方认为使用不当，作者将立即删除
- 用户使用本工具时，请使用自己的文档作为输入

**联系方式**：如有版权疑问，请联系 u36126783@connect.hku.hk

## 半自动版：
1. 将
（1）templates/introdemo.md 
（2）templates/envdemo.md 
（3）templates/agentdemo.md
（4）docs/新文档
（5）examples/intro.md
（6）examples/env.md
（7）examples/agent.md 
上传给大模型
2.复制temp_prompt.txt 上传给大模型
3.将大模型的输出复制进temp_output.txt
4.运行separator.py（在终端输入python separator.py）完成切片
5.可在claude_output文件夹下找到最新的md文件

## 全自动版（模型能力欠佳）：
1.将文件按以下储存：
项目根目录/
├── script.py           # 你的主脚本
│
├── examples/                  # 示例文档目录（必需）
│   ├── intro.md              # 示例的intro文档
│   ├── env.md                # 示例的env文档
│   └── agent.md              # 示例的agent文档
│
├── templates/                 # 模板目录
│   ├── introdemo.md              # intro空白模板
│   ├── envdemo.md                # env空白模板
│   └── agentdemo.md              # agent空白模板
│
├── docs/                      # 原始文档目录（建议创建）
│   └── infinity_valley.txt   # 你要处理的原始文档
│
└── claude_output/             # 输出目录（自动创建）
    ├── 1/                     # 第一次运行输出
    │   ├── intro.md
    │   ├── env.md
    │   ├── agent.md
    │   └── _info.txt
    ├── 2/                     # 第二次运行输出
    └── ...

2. 在script.py里输入密钥（约20行左右）
```
 # ========== 在这里配置你的API密钥 ==========
        # 请确保没有多余的空格或换行
        self.secret_id = "YOUR_SECRET_ID"  # <-- 替换成你的真实ID
        self.secret_key = "YOUR_SECRET_KEY"  # <-- 替换成你的真实密钥
# ============================================
```

3. 运行script.py
使用方法: python script.py <项目名> <原始文档路径> --model <模型名>

例子：python script.py infinity_valley docs/infinity_valley.pdf --model deepseek
