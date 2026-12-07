---
layout: home

hero:
  name: AI Delivery Handbook
  text: 模型之外的那一半
  tagline: 让 AI 跑得通、可验收、能维护
  actions:
    - theme: brand
      text: 从《归位》开始
      link: /00-map/index.md
    - theme: alt
      text: 我是算法工程师
      link: /01-understand/index.md
    - theme: alt
      text: 看可跑的 lab
      link: https://github.com/f80310020-ai/ai-delivery-handbook/tree/main/labs

features:
  - title: 卷 0 · 归位
    details: 二十个 AI 提法怎么放，以及怎么选。给技术负责人和售前用的坐标系。
  - title: 卷 1 · 理解
    details: 检索与多模态。召回、索引、重排、改写、分块，每个算法到参数与失效阈值。
  - title: 卷 2 · 生成
    details: 文本 · 图像 · 视频 · 语音 · 3D 五章并列，各自的物理约束与控制手段。
  - title: 卷 3 · 编排
    details: 把多步流程做成可恢复、可追踪、可回滚的流水线。
  - title: 卷 4 · 约束
    details: 权限模型、提示注入攻防、审核红线——出事之前拦住。
  - title: 卷 5 · 验收
    details: 评测集、指标、judge 可靠性，以及真实的单条成本模型。
---

## 这本书想解决什么

AI 应用真正的难点不在模型,在模型之外。

现在的信息状态是：每个提法背后都是一家公司的产品结构——做运行时的讲 Harness、做检索的讲 RAG、做客户端的讲 Agent Mode。**你拿投影去找答案，当然找不到。**

这套手册只做一件事：**把每一层拆到能跑、能调、能验的程度。**

---

## 按身份入口，不按目录

| 你是 | 从这开始 | 会得到什么 |
|---|---|---|
| 算法工程师 | [卷 1 · 理解](/01-understand/index.md) | 召回上不去的定位路径 + 索引参数表 |
| 应用开发 | [卷 2 · 生成](/02-generate/index.md) | 五模态的控制手段与一致性策略 |
| 架构师 | [卷 3 · 编排](/03-orchestrate/index.md) | 可恢复流水线的拓扑与协议 |
| 安全 / 合规 | [卷 4 · 约束](/04-constrain/index.md) | 攻击面清单与权限模型 |
| 技术负责人 | [卷 0 · 归位](/00-map/index.md) → [卷 5 · 验收](/05-verify/index.md) | 选型判据 + 验收标准 |
| 售前 / 决策 | [卷 0 · 归位](/00-map/index.md) | 该不该上、预算量级、风险点 |

---

## 每一节都长这样

```
结论    一句话，≤40 字
效果    一张图或一组前后数字
原理    一张示意图 + 公式
操作    编号步骤 + 可复制代码 + 实际输出
深度    参数表（调大调小的后果）
陷阱    三条：现象一句 + 原因一句
延伸    论文 / 实现 / 版本
```

**写不出「操作」的节，不合并。**

---

## 每章配一个可跑 lab

正文里的每个结论，都应该能在 lab 里复现。

```bash
cd labs/01-understand/vector-index
pip install -r requirements.txt
python3 run.py
```

跑出来是一张表：不同参数下的召回率与延迟。**对不上，就是写错了。**
