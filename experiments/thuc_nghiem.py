import csv
import os
from pathlib import Path
import random
import string
import sys
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullFormatter

ROOT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from sorted_array import SortedArrayDict
from bst import BST

sys.setrecursionlimit(50000)

BST_SOURCE = "src/bst.py"
DEFAULT_DATA = ROOT_DIR / "data" / "eng_vie_dictionary.csv"

OUT = str(ROOT_DIR / "docs" / "charts")
os.makedirs(OUT, exist_ok=True)
rnd = random.Random(2024)

def load_words(path):
    words = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.reader(f):
            if not row:
                continue
            w = row[0].strip().lower()
            if not w or w.startswith("#"):
                continue
            if not words and w in ("word", "english", "từ", "tu", "eng"):
                continue                      
            words.append(w)
    return list(dict.fromkeys(words))             

def synthetic_words(n):
    """Từ giả lập, phân bố chữ cái đầu gần với tiếng Anh."""
    weights = {"a": 6, "b": 6, "c": 10, "d": 6, "e": 4, "f": 4, "g": 3, "h": 4,
               "i": 3, "j": 1, "k": 1, "l": 3, "m": 5, "n": 2, "o": 2, "p": 8,
               "q": 1, "r": 5, "s": 11, "t": 5, "u": 3, "v": 2, "w": 3, "x": 0.2,
               "y": 0.5, "z": 0.3}
    letters, w = list(weights), list(weights.values())
    seen = set()
    while len(seen) < n:
        first = rnd.choices(letters, w)[0]
        rest = "".join(rnd.choices(string.ascii_lowercase, k=rnd.randint(2, 9)))
        seen.add(first + rest)
    return list(seen)

def get_words(path, n_needed):
    if path:
        ws = load_words(path)
        print(f"Đã đọc {len(ws)} từ từ {path}")
        return ws
    print("Không có file dữ liệu -> dùng dữ liệu giả lập.")
    return synthetic_words(n_needed)

def build_bst(words):
    t = BST()
    for w in words:
        t.insert(w, w)
    return t

def avg_search_time(search, queries, repeat=3):
    """Thời gian tra trung bình 1 từ (micro-giây), lấy lần đo tốt nhất."""
    best = float("inf")
    for _ in range(repeat):
        t0 = time.perf_counter()
        for q in queries:
            search(q)
        best = min(best, time.perf_counter() - t0)
    return best / len(queries) * 1e6

def sizes_up_to(n_max, points=8, n_min=100):
    import math
    n_min = min(n_min, n_max)
    if n_max <= n_min:
        return [n_max]
    ratio = (n_max / n_min) ** (1 / (points - 1))
    xs = sorted({min(n_max, int(round(n_min * ratio ** i))) for i in range(points)})
    return xs

def exp_height(words):
    """Chiều cao BST: nạp theo thứ tự chữ cái vs nạp ngẫu nhiên."""
    cap = min(len(words), 3000)         # nạp tăng dần cho cây suy biến O(n^2)
    ns = sizes_up_to(cap, points=8, n_min=100)
    h_sorted, h_random = [], []
    for n in ns:
        sub = words[:n]
        h_sorted.append(build_bst(sorted(sub)).height())
        shuf = sub[:]
        rnd.shuffle(shuf)
        h_random.append(build_bst(shuf).height())

    plt.figure(figsize=(7, 4.5))
    plt.plot(ns, h_sorted, "o-", label="Nạp theo thứ tự chữ cái (suy biến, h = n)")
    plt.plot(ns, h_random, "s-", label="Nạp ngẫu nhiên (h ≈ O(log n))")
    plt.xlabel("Số từ n"); plt.ylabel("Chiều cao BST")
    plt.title("Chiều cao BST theo cách nạp dữ liệu")
    plt.grid(alpha=.3); plt.legend(); plt.tight_layout()
    plt.savefig(f"{OUT}/1_chieu_cao_bst.png", dpi=150); plt.close()

    # bảng số liệu
    print("\n[TN1] Chiều cao BST")
    print(f"{'n':>7} {'tăng dần':>10} {'ngẫu nhiên':>12}")
    for n, a, b in zip(ns, h_sorted, h_random):
        print(f"{n:>7} {a:>10} {b:>12}")

def exp_time(words):
    """Thời gian tra: BST (nạp ngẫu nhiên) vs tìm kiếm nhị phân, thang log-log."""
    import os

    ns = [125 * (2 ** i) for i in range(8) if 125 * (2 ** i) <= len(words)]
    t_bst, t_bin = [], []
    all_runs = []

    for n in ns:
        sub = words[:n]
        shuf = sub[:]
        rnd.shuffle(shuf)
        tree = build_bst(shuf)
        arr = SortedArrayDict.from_pairs([(w, w) for w in sub])
        queries = [rnd.choice(sub) for _ in range(2000)]

        bst_runs = [avg_search_time(tree.search, queries) for _ in range(5)]
        bin_runs = [avg_search_time(arr.search, queries) for _ in range(5)]
        t_bst.append(min(bst_runs))
        t_bin.append(min(bin_runs))
        all_runs.append((n, bst_runs, bin_runs))

    plt.figure(figsize=(7.5, 4.5))
    plt.loglog(ns, t_bst, "o-", label="BST (nạp ngẫu nhiên)")
    plt.loglog(ns, t_bin, "s-", label="Tìm kiếm nhị phân (mảng sắp xếp)")

    ax = plt.gca()
    low, high = ax.get_ylim()
    moc = (0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1,
           1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)
    ticks = [t for t in moc if low <= t <= high]
    ax.set_yticks(ticks)
    ax.set_yticklabels([f"{t:g}" for t in ticks])
    ax.set_xticks(ns)
    ax.set_xticklabels([str(n) for n in ns], fontsize=9)
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())

    plt.xlabel("Số từ n (log)")
    plt.ylabel("Thời gian tra trung bình / từ (µs, log)")
    plt.title("Thời gian tra cứu - thang log–log")
    plt.grid(alpha=.3, which="both")
    plt.legend()
    plt.tight_layout()

    out_path = os.path.join(OUT, "2_thoi_gian_log_log.png")
    plt.savefig(out_path, dpi=150)
    plt.close()

    print("\n[TN2] Thời gian tra trung bình nhỏ nhất sau 5 lần đo (µs/từ)")
    print(f"{'n':>8} {'BST (min)':>10} {'Nhị phân (min)':>15}   Chi tiết 5 lần đo (BST | Nhị phân)")
    for (n, b_runs, a_runs), b_min, a_min in zip(all_runs, t_bst, t_bin):
        b_str = ", ".join(f"{x:.3f}" for x in b_runs)
        a_str = ", ".join(f"{x:.3f}" for x in a_runs)
        print(f"{n:>8} {b_min:>10.3f} {a_min:>15.3f}   [{b_str}] | [{a_str}]")
    print(f"--> Đã lưu ảnh tại: {os.path.abspath(out_path)}")


def exp_letters(words):
    """Số từ theo chữ cái đầu (26 cột), đếm bằng mảng, không dùng dict."""
    counts = [0] * 26
    for w in words:
        c = ord(w[0]) - ord("a")
        if 0 <= c < 26:
            counts[c] += 1

    plt.figure(figsize=(9, 4.5))
    plt.bar(list(string.ascii_uppercase), counts, color="#4C78A8")
    plt.xlabel("Chữ cái đầu"); plt.ylabel("Số từ")
    plt.title(f"Số từ theo chữ cái đầu (n = {len(words)})")
    plt.grid(axis="y", alpha=.3); plt.tight_layout()
    plt.savefig(f"{OUT}/3_so_tu_theo_chu_cai.png", dpi=150); plt.close()
    print("\n[TN3] Đã vẽ phân bố 26 chữ cái.")

def _positions(root):
    """x = thứ tự in-order, y = độ sâu. Duyệt lặp."""
    pos, edges = {}, []
    stack, cur, x = [], (root, 0), 0
    node, depth = root, 0
    stack = []
    while stack or node:
        while node:
            stack.append((node, depth))
            node, depth = node.left, depth + 1
        node, depth = stack.pop()
        pos[id(node)] = (x, -depth, node)
        x += 1
        node, depth = node.right, depth + 1
    for _, (px, py, n) in pos.items():
        for c in (n.left, n.right):
            if c is not None:
                edges.append(((px, py), pos[id(c)][:2]))
    return pos, edges

def _key(node):
    return getattr(node, "key", getattr(node, "word", "?"))

def draw_tree(ax, tree, title):
    pos, edges = _positions(tree.root)
    for (x1, y1), (x2, y2) in edges:
        ax.plot([x1, x2], [y1, y2], "-", color="gray", lw=1, zorder=1)
    for x, y, n in pos.values():
        ax.text(
            x, y, str(_key(n)),
            ha="center", va="center", fontsize=6.5,
            bbox=dict(
                boxstyle="round,pad=0.2",
                facecolor="#F2CF5B",
                edgecolor="black",
                linewidth=1,
            ),
            zorder=2,
        )
    ax.margins(0.07, 0.2); ax.set_title(title); ax.axis("off")

def balanced_order(sorted_words):
    """Thứ tự nạp (giữa trước) để BST cân bằng hoàn hảo."""
    out = []
    def rec(lo, hi):
        if lo > hi:
            return
        mid = (lo + hi) // 2
        out.append(sorted_words[mid])
        rec(lo, mid - 1); rec(mid + 1, hi)
    rec(0, len(sorted_words) - 1)
    return out

def exp_shape(words, n=31):
    sample = sorted(rnd.sample(words, n))
    shuf = sample[:]
    rnd.shuffle(shuf)
    cases = [("Nạp ngẫu nhiên", shuf),
             ("Nạp theo thứ tự chữ cái (suy biến)", sample),
             ("Nạp cân bằng (chiều cao nhỏ nhất)", balanced_order(sample))]
    fig, axes = plt.subplots(len(cases), 1, figsize=(16, 13))
    for ax, (name, order) in zip(axes, cases):
        t = build_bst(order)
        draw_tree(ax, t, f"{name} - n = {n}, chiều cao = {t.height()}")
    plt.tight_layout()
    plt.savefig(f"{OUT}/4_hinh_bst_n31.png", dpi=130); plt.close()
    print("\n[TN4] Đã vẽ hình BST với n = 31.")

def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    elif DEFAULT_DATA.exists():
        path = str(DEFAULT_DATA)
    else:
        path = None
    words = get_words(path, 20000)
    print(f"BST đang dùng: {BST_SOURCE}")
    if len(words) < 31:
        sys.exit("Cần ít nhất 31 từ để chạy thực nghiệm.")
    rnd.shuffle(words)                  # lấy mẫu con ngẫu nhiên cho từng n
    exp_height(words)
    exp_time(words)
    exp_letters(words)
    exp_shape(words)
    print(f"\nXong. Biểu đồ nằm trong thư mục '{OUT}/'.")

if __name__ == "__main__":
    main()