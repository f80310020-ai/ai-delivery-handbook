# AI Delivery Handbook

### 模型之外的那一半 —— 让 AI 跑得通、可验收、能维护

> The engineering half of AI — retrieval, multimodal generation, orchestration, guardrails, evaluation. **Every chapter ships with a runnable lab.**

AI 应用真正的难点不在模型，在模型之外：怎么把该知道的找出来、怎么把多模态生成控住、怎么让多步流程可恢复、怎么拦住越界、怎么证明它做对了。

---

## 六卷

| 卷 | 主题 | 讲什么 | 主读者 |
|---|---|---|---|
| **0** | [归位](docs/00-map/) | 二十个 AI 提法怎么放，以及怎么选 | 技术负责人 / 售前 |
| **1** | [理解](docs/01-understand/) | 检索与多模态：把该知道的找出来 | 算法 / 后端 |
| **2** | [生成](docs/02-generate/) | 五模态：文本 · 图像 · 视频 · 语音 · 3D 怎么控 | 应用开发 |
| **3** | [编排](docs/03-orchestrate/) | 把多步流程做成可恢复、可追踪的流水线 | 架构师 |
| **4** | [约束](docs/04-constrain/) | 权限、提示注入攻防、审核红线 | 安全 / 架构 |
| **5** | [验收](docs/05-verify/) | 评测集、指标与真实交付成本 | 技术负责人 / QA |

---

## 怎么读

不按目录读，按身份读：

| 你是 | 从这开始 |
|---|---|
| 算法工程师 | [卷 1 · 检索召回](docs/01-understand/) |
| 应用开发 | [卷 2 · 生成](docs/02-generate/) |
| 架构师 | [卷 3 · 编排](docs/03-orchestrate/) |
| 技术负责人 | [卷 0 · 归位](docs/00-map/) → 卷 5 · 验收 |
| 售前 / 决策 | [卷 0 · 归位](docs/00-map/) 的选型判据 |

---

## 每页的固定结构

每一节都长这样，不许变：

```
结论    一句话，≤40 字
效果    一张图或一组前后数字
原理    一张示意图 + 公式
操作    编号步骤 + 可复制代码 + 实际输出
深度    参数表（调大调小的后果）
陷阱    三条：现象一句 + 原因一句
延伸    论文 / 实现 / 版本
```

**写不出「操作」这一段的节，不许合并。**

---

## 跑 lab

每一章配一个可跑实验，用来验证正文里的数字。

```bash
cd labs/01-understand/vector-index
pip install -r requirements.txt
python3 run.py
```

输出是一张表格：不同参数下的召回率与延迟。**正文里的结论，应该和这张表对得上。**

---

## 在线预览

```bash
npm install
npm run docs:dev     # 本地 http://localhost:5173
npm run docs:build   # 构建静态站
```

部署：push 到 `main` 后 GitHub Actions 自动发布到 GitHub Pages。

---

## 贡献

- 只收**能跑出数字**的内容
- 每个技术点必须答完四问：最小示例在哪、参数怎么调、什么规模失效、换实现差多少
- 新增一节必须配 lab

详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 许可

- 代码（`labs/`）：Apache-2.0
- 正文（`docs/`）：CC BY-NC-SA 4.0

---

## 状态

| 卷 | 状态 |
|---|---|
| 0 归位 | ✅ 已上线 |
| 1 理解 | 🚧 进行中（索引章已完成） |
| 2 生成 | 🚧 待写 |
| 3 编排 | 🚧 待写 |
| 4 约束 | 🚧 待写 |
| 5 验收 | 🚧 待写 |
