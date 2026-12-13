
import random
from pathlib import Path

from tv2_claude.thuat_toan_v2 import BST
from src.data_loader import load_dictionary
from src.gui import run_gui

# Khởi tạo cây BST
bst = BST()

# Đường dẫn đến dữ liệu từ điển
filepath = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "eng_vie_dictionary.csv"
)

# Đọc dữ liệu từ file CSV
entries = load_dictionary(filepath)

# Xáo trộn dữ liệu để hạn chế cây BST suy biến
random.Random(42).shuffle(entries)

# Đưa dữ liệu vào cây BST
for word, part_of_speech, meaning, example in entries:
    bst.insert(word, meaning, part_of_speech, example)
print("So tu trong tu dien:", bst.count())

# Khởi chạy giao diện
run_gui(bst)
