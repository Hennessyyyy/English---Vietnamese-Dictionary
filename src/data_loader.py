import csv

def load_dictionary(filepath: str) -> list[tuple[str, str, str, str]]:
    entries = []
    with open(filepath, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # bỏ dòng tiêu đề (xóa dòng này nếu file không có tiêu đề)
        for row in reader:
            row = [c.strip() for c in row] + [""] * 4   # đệm cho đủ 4 cột
            if row[0]:                                   # bỏ dòng không có từ
                entries.append((row[0], row[1], row[2], row[3]))
    return entries