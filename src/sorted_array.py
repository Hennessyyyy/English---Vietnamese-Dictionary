"""
Mảng sắp xếp + tìm kiếm nhị phân TỰ CÀI ĐẶT (không dùng sorted/bisect/dict).
Khóa là từ, không phân biệt hoa thường (chuẩn hóa bằng lower()).
"""


def merge_sort(a, key=lambda x: x):
    """Sắp xếp trộn (ổn định), O(n log n). Trả về list mới."""
    n = len(a)
    if n <= 1:
        return list(a)
    mid = n // 2
    left = merge_sort(a[:mid], key)
    right = merge_sort(a[mid:], key)
    res, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            res.append(left[i])
            i += 1
        else:
            res.append(right[j])
            j += 1
    res.extend(left[i:])
    res.extend(right[j:])
    return res


class SortedArrayDict:
    """Từ điển lưu bằng hai mảng song song đã sắp xếp: keys[] và entries[]."""

    def __init__(self):
        self.keys = []      # từ (chữ thường), tăng dần
        self.entries = []   # entries[i] ứng với keys[i] (nghĩa, loại từ, ví dụ...)
        self.comparisons = 0  # đếm số phép so sánh của lần tìm gần nhất

    # ---------- xây dựng ----------
    @classmethod
    def from_pairs(cls, pairs):
        """Dựng từ danh sách (word, entry): sắp xếp 1 lần O(n log n),
        từ trùng thì giữ bản ghi xuất hiện SAU cùng."""
        d = cls()
        items = merge_sort([(w.strip().lower(), e) for w, e in pairs],
                           key=lambda t: t[0])
        for w, e in items:
            if d.keys and d.keys[-1] == w:
                d.entries[-1] = e
            else:
                d.keys.append(w)
                d.entries.append(e)
        return d

    def __len__(self):
        return len(self.keys)

    def count(self):
        return len(self.keys)

    # ---------- tìm kiếm nhị phân ----------
    def lower_bound(self, word):
        """Vị trí đầu tiên i sao cho keys[i] >= word (như bisect_left), O(log n)."""
        lo, hi = 0, len(self.keys)
        while lo < hi:
            mid = (lo + hi) // 2
            self.comparisons += 1
            if self.keys[mid] < word:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def binary_search(self, word):
        """Trả về chỉ số của word hoặc -1. Không phân biệt hoa thường. O(log n)."""
        word = word.strip().lower()
        self.comparisons = 0
        lo, hi = 0, len(self.keys) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            self.comparisons += 1
            if self.keys[mid] == word:
                return mid
            if self.keys[mid] < word:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1

    def search(self, word):
        i = self.binary_search(word)
        return self.entries[i] if i != -1 else None

    # ---------- thêm / sửa / xóa ----------
    def insert(self, word, entry):
        """Thêm (hoặc ghi đè nếu trùng). Tìm vị trí O(log n) nhưng dịch mảng O(n)."""
        word = word.strip().lower()
        self.comparisons = 0
        i = self.lower_bound(word)
        if i < len(self.keys) and self.keys[i] == word:
            self.entries[i] = entry
            return False            # từ trùng -> cập nhật
        self.keys.insert(i, word)
        self.entries.insert(i, entry)
        return True

    def update(self, word, entry):
        i = self.binary_search(word)
        if i == -1:
            return False
        self.entries[i] = entry
        return True

    def delete(self, word):
        i = self.binary_search(word)
        if i == -1:
            return False
        del self.keys[i]
        del self.entries[i]
        return True

    # ---------- liệt kê theo tiền tố ----------
    def prefix_search(self, prefix, limit=None):
        """Liệt kê các từ bắt đầu bằng prefix: lower_bound + quét liên tiếp,
        O(log n + m) với m là số từ tìm được."""
        prefix = prefix.strip().lower()
        if not prefix:
            return []
        self.comparisons = 0
        i = self.lower_bound(prefix)
        res = []
        while i < len(self.keys) and self.keys[i].startswith(prefix):
            res.append(self.keys[i])
            i += 1
            if limit is not None and len(res) >= limit:
                break
        return res

    def search_prefix(self, prefix, limit=None):
        """Liệt kê các entry có từ bắt đầu bằng prefix (tương thích giao diện BST)."""
        prefix = prefix.strip().lower()
        if not prefix:
            return []
        self.comparisons = 0
        i = self.lower_bound(prefix)
        res = []
        while i < len(self.keys) and self.keys[i].startswith(prefix):
            res.append(self.entries[i])
            i += 1
            if limit is not None and len(res) >= limit:
                break
        return res

    def min_word(self):
        return self.keys[0] if self.keys else None

    def max_word(self):
        return self.keys[-1] if self.keys else None


SortedArray = SortedArrayDict


# ---------- tự kiểm tra bằng sorted/bisect/dict (chỉ để ĐỐI CHỨNG) ----------
def _self_test():
    import bisect
    import random
    import string

    rnd = random.Random(1)
    words = ["".join(rnd.choices(string.ascii_lowercase, k=rnd.randint(1, 6)))
             for _ in range(3000)]
    words += [w.upper() for w in words[:200]]          # trùng khác hoa/thường
    pairs = [(w, "nghĩa của " + w) for w in words]

    d = SortedArrayDict.from_pairs(pairs)
    ref_keys = sorted(set(w.lower() for w in words))
    assert d.keys == ref_keys, "merge_sort/from_pairs sai"

    for _ in range(2000):
        q = "".join(rnd.choices(string.ascii_lowercase, k=rnd.randint(1, 6)))
        idx = d.binary_search(q.upper())
        j = bisect.bisect_left(ref_keys, q)
        expect = j if j < len(ref_keys) and ref_keys[j] == q else -1
        assert idx == expect, "binary_search sai"

    for p in ["a", "ab", "zz", "q", "bcd"]:
        expect = [w for w in ref_keys if w.startswith(p)]
        assert d.prefix_search(p) == expect, "prefix_search sai"

    d.insert("Zebra", "x"); assert d.search("zebra") == "x"
    d.insert("zebra", "y"); assert d.search("ZEBRA") == "y" and d.keys.count("zebra") == 1
    assert d.delete("zebra") and d.search("zebra") is None
    assert d.keys == sorted(d.keys)
    print("sorted_array: tất cả test đạt.")


if __name__ == "__main__":
    _self_test()
