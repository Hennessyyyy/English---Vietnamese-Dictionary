import zipfile
import random
import re

JAR_PATH = "DictionaryForMIDsEngVie.jar"

def parse_entry(raw_def: str):
    text = raw_def.replace("\t", " ").replace("\\n", "\n").strip()
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    loai_tu = "chưa rõ"
    nghia_list = []
    vi_du_list = []

    for line in lines:
        if line.startswith("@"):
            continue
        elif line.startswith("*"):
            loai_tu = line.lstrip("* ").strip()
        elif line.startswith("="):
            vi_du_list.append(line.lstrip("= ").strip())
        elif line.startswith("-"):
            nghia_list.append(line.lstrip("- ").strip())
        elif not (line.startswith("/") and line.endswith("/")):
            nghia_list.append(line)

    nghia = "; ".join(nghia_list) if nghia_list else text.replace("\n", " ")
    vi_du = "; ".join(vi_du_list) if vi_du_list else "Không có ví dụ"
    return loai_tu, nghia, vi_du

entries = []
with zipfile.ZipFile(JAR_PATH, "r") as zf:
    # 1. Đọc ký tự phân tách cột và bảng mã từ file .properties
    sep = "\t"
    encoding = "utf-8"
    for name in zf.namelist():
        if name.endswith("DictionaryForMIDs.properties"):
            props = zf.read(name).decode("utf-8", errors="ignore")
            m_sep = re.search(r"dictionaryFileSeparationCharacter\s*=\s*(.+)", props)
            if m_sep:
                raw_sep = m_sep.group(1).strip().strip("'\"")
                sep = "\t" if raw_sep == "\\t" else raw_sep
            m_enc = re.search(r"dictionaryGenerationInputCharEncoding\s*=\s*(.+)", props)
            if m_enc:
                encoding = m_enc.group(1).strip().strip("'\"")

    # 2. Lọc đúng các file dữ liệu dictionary*.csv (bỏ qua index và searchlist)
    data_files = sorted(
        f for f in zf.namelist()
        if f.startswith("dictionary/")
        and f.endswith(".csv")
        and not f.split("/")[-1].startswith(("index", "searchlist"))
    )
    print(f"Tìm thấy {len(data_files)} file dữ liệu, ký tự phân tách: {repr(sep)}, bảng mã: {encoding}")

    for fname in data_files:
        content = zf.read(fname).decode(encoding, errors="ignore")
        for line in content.splitlines():
            if sep not in line:
                continue
            word, raw_def = line.split(sep, 1)
            word = word.strip()
            if not word:
                continue
            loai_tu, nghia, vi_du = parse_entry(raw_def)
            entries.append((word, loai_tu, nghia, vi_du))

print(f"Tổng số mục từ trích xuất được: {len(entries)}")

def save_tsv(filepath, rows):
    with open(filepath, "w", encoding="utf-8") as f:
        for w, lt, ng, vd in rows:
            f.write(f"{w}\t{lt}\t{ng}\t{vd}\n")

save_tsv("data/dictionary.txt", entries)

random.seed(42)
shuffled = entries.copy()
random.shuffle(shuffled)

save_tsv("data/dict_1k.txt", shuffled[:1000])
save_tsv("data/dict_10k.txt", shuffled[:10000])
save_tsv("data/dict_100k.txt", shuffled[:min(100000, len(shuffled))])

sample_31 = shuffled[:29] + [
    ("Algorithm", "danh từ", "thuật toán (bản test trùng)", "Binary search algorithm"),
    ("algorithm", "danh từ", "thuật toán (bản viết thường)", "Sorting algorithm"),
]
save_tsv("data/dict_31.txt", sample_31)
print("Đã xuất xong toàn bộ file dữ liệu vào thư mục data/!")