"""Điểm khởi chạy chính của ứng dụng Từ điển Anh - Việt."""

import random
import sys
import time
from pathlib import Path

if __package__:
    from .bst import BST, WordEntry
    from .data_loader import load_dictionary
    from .gui import run_gui
    from .sorted_array import SortedArrayDict
else:
    from bst import BST, WordEntry
    from data_loader import load_dictionary
    from gui import run_gui
    from sorted_array import SortedArrayDict


DEFAULT_DATA_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "eng_vie_dictionary.csv"
)


def build_structures(filepath: Path):
    """Đọc dữ liệu từ CSV và dựng cả BST lẫn SortedArrayDict để đối chiếu."""
    entries = load_dictionary(str(filepath))

    # Nạp BST theo thứ tự ngẫu nhiên để tránh cây suy biến khi dữ liệu đã sắp sẵn
    shuffled = list(entries)
    random.Random(42).shuffle(shuffled)

    t0 = time.perf_counter()
    bst = BST()
    for word, part_of_speech, meaning, example in shuffled:
        bst.insert(word, meaning, part_of_speech, example, on_duplicate="merge")
    bst_ms = (time.perf_counter() - t0) * 1000

    t1 = time.perf_counter()
    pairs = [
        (word, WordEntry(word, meaning, part_of_speech, example))
        for word, part_of_speech, meaning, example in entries
    ]
    sorted_array = SortedArrayDict.from_pairs(pairs)
    arr_ms = (time.perf_counter() - t1) * 1000

    return bst, sorted_array, bst_ms, arr_ms


def main():
    sys.setrecursionlimit(50000)

    filepath = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DATA_PATH
    if not filepath.exists():
        print(f"Không tìm thấy tệp dữ liệu: {filepath}", file=sys.stderr)
        sys.exit(1)

    bst, sorted_array, bst_ms, arr_ms = build_structures(filepath)
    print(
        f"Đã nạp {bst.count()} từ | Chiều cao BST: {bst.height()} | "
        f"BST: {bst_ms:.1f} ms | SortedArray: {arr_ms:.1f} ms"
    )

    run_gui(bst, sorted_array=sorted_array)


if __name__ == "__main__":
    main()
