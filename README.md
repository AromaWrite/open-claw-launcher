# OpenClaw Launcher 🚀

一个基于 **PySide6 (Qt)** 的 OpenClaw 图形化命令启动器，让你点点鼠标就能执行 OpenClaw 的各种指令，再也不用背命令了喵～

## ✨ 功能特点

- 📂 **分类命令树** — 命令按功能分组展示，一目了然
- 🔍 **搜索过滤** — 输入关键词就能快速找到想要的命令
- 👁 **命令预览** — 点击命令即可查看完整命令文本
- 📋 **一键复制** — 选中命令后直接复制到剪贴板
- ▶ **直接执行** — 选好命令点击执行，控制台实时输出结果

## 🖥 界面预览

```
┌─────────────────────────────────────────────────────┐
│  🔍 搜索命令...                                     │
│  ┌──────────────┬────────────┐  ┌──────────────────┐ │
│  │ 🚀 设置与初始 │            │  │ 命令             │ │
│  │   ▶ setup    │ 初始化配置  │  │                  │ │
│  │   • onboard  │ 首次引导    │  │ openclaw config  │ │
│  │   ⚙ configure│ 修改配置    │  │ get              │ │
│  │   ...        │            │  │                  │ │
│  │              │            │  │ [📋复制] [▶执行]  │ │
│  ├──────────────┤            │  ├──────────────────┤ │
│  │ 🔌 Gateway   │            │  │ Console          │ │
│  │   ▶ start    │            │  │ > openclaw ...   │ │
│  │   ■ stop     │            │  │ ✔ 执行完成        │ │
│  │   ...        │            │  │                  │ │
│  └──────────────┴────────────┘  └──────────────────┘ │
└─────────────────────────────────────────────────────┘
```

## 📦 环境要求

- **Python** 3.10+（推荐 3.10）
- **PySide6** — Qt for Python 绑定

## 🔧 安装

### 1. 安装 PySide6

```bash
pip install PySide6
```

### 2. 下载项目

直接把整个 `open claw GUI` 文件夹放到桌面就行了，开箱即用～

### 3. 启动

双击 **`main.pyw`** 即可运行（Python 脚本，没有控制台窗口）

或者用命令行：

```bash
python main.pyw
```

## 📁 项目结构

```
open claw GUI/
├── main.pyw              # 入口文件（双击运行）
├── launcher.py            # 主窗口 UI
├── command_tree.py        # 命令树加载和分类显示
├── command_executor.py    # 命令执行器（子进程运行）
├── data/
│   └── commands.json      # 命令数据（可自行增删改）
├── README.md              # 就是这个文件啦～
└── __pycache__/           # Python 缓存（忽略）
```

## 📝 自定义命令

想加自己的命令？打开 `data/commands.json`，按这个格式加就行了：

```json
{
  "📂 分组名称": [
    {
      "name": "命令名",
      "title": "命令说明",
      "command": "openclaw xxxx"
    }
  ]
}
```

## 🐛 可能遇到的问题

| 问题 | 解决方法 |
|------|---------|
| 双击没反应 | 试试在终端用 `python main.pyw` 运行，看报错 |
| 提示 `No module named PySide6` | 运行 `pip install PySide6` 安装 |
| 命令执行后控制台乱码 | 检查系统编码，程序已默认使用 utf-8 |

## 🎯 目前支持的命令分类

- 🚀 **设置与初始化** — setup, onboard, configure, init, doctor
- 🔌 **Gateway** — start, stop, restart, status, logs, dashboard
- 📊 **状态与诊断** — status, health, sessions, security audit
- 📨 **Channels** — list, add, remove, login, logout
- 🤖 **Agents** — agent, list, add, delete
- 🧩 **Skills & Plugins** — 技能和插件管理
- 🧠 **Models** — 模型状态、推理、生成
- 🧠 **Memory** — 记忆状态、索引、搜索
- 🌐 **Browser** — 浏览器控制
- ⚙️ **Config** — 配置管理

---

*Made with ❤️ for OpenClaw users who prefer clicking over typing~*
