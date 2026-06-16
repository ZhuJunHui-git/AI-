🚀 AI自动化测试平台（AI-Driven Testing Platform）

基于 AI + OCR + UI自动化 + Web控制台 构建的智能测试执行平台，实现从测试用例生成 → 自动执行 → 结果分析 → 报告生成的完整闭环。

📌 项目简介

本项目是一个面向实际测试场景的 AI增强型自动化测试平台，主要用于模拟真实业务中的 UI 自动化测试流程（以抖音搜索测试为例），并通过 AI 技术提升测试生成与断言能力。

系统支持：

AI 自动生成测试用例（关键词驱动）
UI 自动化执行测试流程
OCR 识别页面关键元素
AI 智能断言测试结果
Web 实时状态监控
自动生成 HTML 测试报告

🧠 系统整体架构
用户点击测试
      ↓
Flask Web 控制层
      ↓
AI用例生成模块 (CaseGenerator)
      ↓
测试执行调度层 (run_full_test)
      ↓
UI自动化执行 (PyAutoGUI / WindowManager)
      ↓
OCR视觉识别 (PaddleOCR)
      ↓
AI断言模块 (AIAssert)
      ↓
测试结果收集
      ↓
HTML / JSON 报告生成
      ↓
Web展示


⚙️ 技术栈
🧩 后端
Python 3.10+
Flask（Web服务）
Threading（后台任务调度）
🤖 AI能力
大模型驱动测试用例生成
AI结果断言（AIAssert）
👁️ 视觉识别
PaddleOCR（中文OCR识别）
屏幕截图分析
🖱️ UI自动化
PyAutoGUI（鼠标/键盘操作）
Win32 API（窗口控制）
subprocess（应用启动）
📊 报告系统
HTML报告生成器
JSON结构化报告
🚀 核心功能模块
1️⃣ AI测试用例生成模块
输入：测试主题（如“口红试色”）
输出：结构化测试关键词

能力：

自动扩展测试场景
覆盖多种用户搜索行为
模拟真实用户输入
2️⃣ UI自动化执行引擎

负责执行真实用户行为：

启动抖音客户端
自动最大化窗口
定位搜索框
输入关键词
执行搜索操作
3️⃣ OCR视觉识别模块
自动识别UI中的“搜索框”
提取屏幕文本信息
支持坐标定位

解决问题：

👉 解决传统 UI 定位困难（无稳定 DOM）

4️⃣ AI断言模块

基于 OCR 结果进行智能判断：

判断搜索结果是否合理
判断页面是否符合预期
输出 PASS / FAIL
5️⃣ 测试报告系统

自动生成：

HTML 可视化报告
JSON 测试数据
截图回放
6️⃣ Web控制台（Flask）

提供实时控制能力：

一键生成测试用例
一键启动测试
实时状态监控
查看测试报告
📊 核心流程示意
点击“开始测试”
        ↓
AI生成测试关键词
        ↓
启动抖音客户端
        ↓
OCR定位搜索框
        ↓
输入关键词执行搜索
        ↓
截图 + OCR识别
        ↓
AI断言结果
        ↓
生成HTML测试报告
📈 项目亮点
⭐ 1. AI + 自动化测试融合

将传统 UI 自动化升级为：

AI驱动测试生成 + AI驱动断言

⭐ 2. OCR解决UI定位问题

传统方案：

XPath / UI控件定位 ❌（不稳定）

本项目方案：

OCR视觉识别 + 坐标定位 ✔
⭐ 3. 完整测试闭环系统

实现：

用例生成 → 执行 → 识别 → 判断 → 报告

真正实现闭环

⭐ 4. 实时Web控制系统

Flask + 后台线程：

非阻塞测试执行
状态实时刷新
前后端解耦
⭐ 5. 可扩展AI测试框架

可扩展方向：

接入更多App自动化
接入性能测试模块


📦 项目结构
AI测试平台/
│
├── web_app.py              # Web控制中心
├── run_full_test.py        # 测试执行核心
│
├── app/
│   ├── ai/                 # AI模块
│   ├── core/              # 自动化执行核心
│   ├── locator/           # OCR定位
│   ├── report/            # 报告系统
│   └── utils/             # 工具类
│── logs/                  # 日志
├── screenshots/           # 测试截图
├── config/                # 报告输出
└── templates/             # 前端页面
🎯 运行方式
pip install -r requirements.txt
python web_app.py

访问：

http://127.0.0.1:5000
📸 项目演示

👉 完整运行视频：

https://www.bilibili.com/video/BV1N5j36nERc/?vd_source=77d39ee511fba1d680faba33c60ef5aa

🧠 作者信息
姓名：朱俊晖
专业：计算机科学与技术
方向：测试开发
