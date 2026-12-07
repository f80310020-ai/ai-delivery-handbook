"""
向量索引参数实验：HNSW 的 efSearch 对 召回@10 与 p99 延迟 的影响

用法:
    python3 run.py                # 默认配置
    python3 run.py --n 200000     # 改数据规模

依赖:
    numpy              (必需)
    hnswlib            (可选；缺失时只跑暴力基线)
"""

import argparse
import time
import numpy as np

try:
    import hnswlib
    HAS_HNSWLIB = True
except ImportError:
    HAS_HNSWLIB = False


def make_data(n: int, dim: int, seed: int = 42):
    rng = np.random.default_rng(seed)
    x = rng.random((n, dim), dtype=np.float32)
    x /= np.linalg.norm(x, axis=1, keepdims=True)
    return x


def brute_force_knn(data: np.ndarray, queries: np.ndarray, k: int, block: int = 2048):
    """精确 kNN。分块做矩阵乘，避免一次性分配 N*nq 的距离矩阵。"""
    n, dim = data.shape
    nq = queries.shape[0]

    top_d = np.full((nq, k), 1e9, dtype=np.float32)
    top_i = np.full((nq, k), -1, dtype=np.int64)

    # cosine 距离 = 1 - 内积（向量已归一化）
    for start in range(0, n, block):
        chunk = data[start:start + block]
        sim = queries @ chunk.T                      # (nq, block)
        dist = 1.0 - sim
        cat_d = np.concatenate([top_d, dist], axis=1)
        ids = np.broadcast_to(
            np.arange(start, start + chunk.shape[0])[None, :], (nq, chunk.shape[0])
        )
        cat_i = np.concatenate([top_i, ids], axis=1)
        idx = np.argpartition(cat_d, k - 1, axis=1)[:, :k]
        top_d = np.take_along_axis(cat_d, idx, axis=1)
        top_i = np.take_along_axis(cat_i, idx, axis=1)
        order = np.argsort(top_d, axis=1)
        top_d = np.take_along_axis(top_d, order, axis=1)
        top_i = np.take_along_axis(top_i, order, axis=1)

    return top_i, top_d


def recall_at_k(approx_idx: np.ndarray, exact_idx: np.ndarray) -> float:
    """标准 Recall@k：近似结果与精确结果的重合比例，按查询平均。"""
    nq, k = exact_idx.shape
    hit = 0
    for i in range(nq):
        hit += len(set(approx_idx[i].tolist()) & set(exact_idx[i].tolist()))
    return hit / (nq * k)


def fmt_table(rows: list) -> str:
    out = [
        "| efSearch | Recall@10 | p99 延迟 (ms) | 相对暴力加速 |",
        "|---:|---:|---:|---:|",
    ]
    for ef, rec, p99, speed in rows:
        out.append(f"| {ef} | {rec:.3f} | {p99:.2f} | {speed:.1f}× |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=50000)
    ap.add_argument("--dim", type=int, default=128)
    ap.add_argument("--nq", type=int, default=100)
    ap.add_argument("--k", type=int, default=10)
    ap.add_argument("--m", type=int, default=16)
    ap.add_argument("--efc", type=int, default=200)
    args = ap.parse_args()

    print(f"数据集: N={args.n}, D={args.dim}, queries={args.nq}, k={args.k}")
    print(f"hnswlib 可用: {HAS_HNSWLIB}\n")

    data = make_data(args.n, args.dim)
    queries = data[:args.nq]

    # ---- 基线：精确检索 ----
    t0 = time.perf_counter()
    exact_idx, _ = brute_force_knn(data, queries, args.k)
    t_brute = time.perf_counter() - t0
    print(f"[基线] 精确检索总耗时 {t_brute * 1000:.1f} ms "
          f"(单条 ~{t_brute / args.nq * 1000:.2f} ms)\n")

    if not HAS_HNSWLIB:
        print("未安装 hnswlib，跳过近似检索部分。")
        print("安装后重跑: pip install hnswlib")
        return

    # ---- HNSW 建图 ----
    t0 = time.perf_counter()
    index = hnswlib.Index(space="cosine", dim=args.dim)
    index.init_index(max_elements=args.n, ef_construction=args.efc, M=args.m)
    index.add_items(data, np.arange(args.n))
    t_build = time.perf_counter() - t0
    print(f"[建图] M={args.m}, efConstruction={args.efc}, 耗时 {t_build:.1f} s\n")

    # ---- 扫 efSearch ----
    rows = []
    for ef in (16, 32, 64, 128, 256):
        index.set_ef(ef)
        lat = []
        approx_idx = None
        for q in queries:
            t0 = time.perf_counter()
            labels, _ = index.knn_query(q.reshape(1, -1), k=args.k)
            lat.append(time.perf_counter() - t0)
            if approx_idx is None:
                approx_idx = labels
            else:
                approx_idx = np.vstack([approx_idx, labels])

        rec = recall_at_k(approx_idx, exact_idx)
        p99 = float(np.percentile(lat, 99)) * 1000
        speed = (t_brute / args.nq) / (float(np.mean(lat)))
        rows.append((ef, rec, p99, speed))

    print(fmt_table(rows))
    print("\n注意：随机向量是 HNSW 最不利的分布之一（无聚类结构）。")
    print("真实业务数据通常有簇结构，同参数下召回会更高。结论请以自己的数据为准。")


if __name__ == "__main__":
    main()
