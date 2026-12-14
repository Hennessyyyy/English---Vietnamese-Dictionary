import csv
import random

SRC = "data/eng_vie_dictionary.csv"
OUTPUTS = {
    "data/dict_1k.csv": 1000,
    "data/dict_10k.csv": 10000,
    "data/dict_18347.csv": 18347,
    "data/dict_31.csv": 31,
}

random.seed(42)  # cố định để ai chạy cũng ra cùng kết quả

# Đọc file gốc, giữ dòng tiêu đề
with open(SRC, "r", encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows = [r for r in reader if r and r[0].strip()]

# Bỏ từ trùng (không phân biệt hoa thường), giữ dòng đầu tiên
seen, unique = set(), []
for r in rows:
    key = r[0].strip().lower()
    if key not in seen:
        seen.add(key)
        unique.append(r)

print("Tổng số từ không trùng:", len(unique))

# Lấy ngẫu nhiên, giữ nguyên thứ tự gốc của file
for path, n in OUTPUTS.items():
    idx = sorted(random.sample(range(len(unique)), min(n, len(unique))))
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(unique[i] for i in idx)
    print(path, "->", len(idx), "từ")