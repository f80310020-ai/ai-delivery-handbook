# Labs

每章配一个可跑实验。**正文里的数字，应该能在这里复现。**

## 目录

| Lab | 对应章节 | 验证什么 |
|---|---|---|
| `01-understand/vector-index` | [卷 1 · 04 向量索引](https://github.com/f80310020-ai/ai-delivery-handbook/blob/main/docs/01-understand/04-vector-index.md) | efSearch 对召回与延迟的影响 |

## 跑法

```bash
cd 01-understand/vector-index
pip install -r requirements.txt
python3 run.py --n 50000
```

`hnswlib` 装不上也能跑，脚本会降级为只输出精确检索基线。

## 约定

- 每个 lab 必须固定随机种子，结果可复现
- 参数从命令行传入，不要写死在代码里
- 输出要能直接贴进正文
