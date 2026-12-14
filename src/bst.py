"""
Module BST cho tu dien Anh - Viet (TV2).

Quy uoc:
- Khoa cua cay la tu da chuan hoa: strip() + casefold() -> khong phan biet hoa thuong.
- Chieu cao: cay rong = 0, cay 1 nut = 1.
- n = so tu trong cay, h = chieu cao, k = so ket qua tra ve.

Do phuc tap (can bang -> suy bien):
    search / insert / update / delete : O(log n) -> O(n)
    find_min / find_max               : O(log n) -> O(n)
    search_prefix (cat nhanh)         : O(log n + k) -> O(n)
    inorder / preorder / height       : O(n)
    count                             : O(1)

Luu y: cac ham de quy (inorder, preorder, min, max, prefix) co the bi
RecursionError khi cay suy bien voi n lon (vd nap theo thu tu chu cai).
Trong main.py hay goi sys.setrecursionlimit(...) hoac dung inorder_iter().
"""


class WordEntry:
    """Thong tin cua mot tu tieng Anh."""

    def __init__(self, word, meaning, part_of_speech="", example=""):
        self.word = word.strip()
        self.meaning = meaning
        self.part_of_speech = part_of_speech
        self.example = example

    def __str__(self):
        return (
            f"Tu: {self.word}\n"
            f"Nghia: {self.meaning}\n"
            f"Tu loai: {self.part_of_speech}\n"
            f"Vi du: {self.example}"
        )

    def __repr__(self):
        return f"WordEntry({self.word!r})"


class Node:
    """Nut cua cay BST."""

    __slots__ = ("entry", "key", "left", "right")

    def __init__(self, entry, key):
        self.entry = entry
        self.key = key
        self.left = None
        self.right = None


class BST:
    """Cay tim kiem nhi phan, khoa la tu (khong phan biet hoa thuong)."""

    def __init__(self):
        self.root = None
        self.size = 0

    @staticmethod
    def _normalize(word):
        return word.strip().casefold()

    # ------------------------------------------------------------------
    # 1. THEM TU                                  O(log n) -> O(n)
    # ------------------------------------------------------------------
    def insert(self, word, meaning, part_of_speech="", example="",
               on_duplicate="reject"):
        """
        Them tu moi. Tra ve True neu cay co thay doi, False neu khong.

        on_duplicate quyet dinh cach xu ly tu trung:
            "reject"    : tu choi, giu nguyen tu cu (mac dinh)
            "overwrite" : ghi de toan bo thong tin bang tu moi
            "merge"     : giu tu cu, noi them nghia moi (vd tu nhieu loai tu)
        """
        if not word or not word.strip():
            raise ValueError("Tu khong duoc de trong.")
        if on_duplicate not in ("reject", "overwrite", "merge"):
            raise ValueError("on_duplicate phai la reject/overwrite/merge.")

        key = self._normalize(word)
        parent, current = None, self.root

        while current is not None:
            if key == current.key:
                return self._handle_duplicate(
                    current.entry, meaning, part_of_speech,
                    example, on_duplicate)
            parent = current
            current = current.left if key < current.key else current.right

        # Chi tao WordEntry khi chac chan khong trung
        node = Node(WordEntry(word, meaning, part_of_speech, example), key)
        if parent is None:
            self.root = node
        elif key < parent.key:
            parent.left = node
        else:
            parent.right = node

        self.size += 1
        return True

    @staticmethod
    def _handle_duplicate(entry, meaning, part_of_speech, example, mode):
        if mode == "reject":
            return False

        if mode == "overwrite":
            entry.meaning = meaning
            entry.part_of_speech = part_of_speech
            entry.example = example
            return True

        # merge: chi noi them phan chua co
        changed = False
        if meaning and meaning not in entry.meaning:
            entry.meaning = f"{entry.meaning}; {meaning}"
            changed = True
        if part_of_speech and part_of_speech not in entry.part_of_speech:
            entry.part_of_speech = (
                f"{entry.part_of_speech}, {part_of_speech}"
                if entry.part_of_speech else part_of_speech)
            changed = True
        if example and not entry.example:
            entry.example = example
            changed = True
        return changed

    # ------------------------------------------------------------------
    # 2. TRA TU                                   O(log n) -> O(n)
    # ------------------------------------------------------------------
    def _find_node(self, word):
        key = self._normalize(word)
        current = self.root

        while current is not None:
            if key == current.key:
                return current
            current = current.left if key < current.key else current.right

        return None

    def search(self, word):
        node = self._find_node(word)
        return node.entry if node else None

    def __contains__(self, word):
        return self._find_node(word) is not None

    # ------------------------------------------------------------------
    # 3. SUA TU                                   O(log n) -> O(n)
    # ------------------------------------------------------------------
    def update(self, word, meaning=None, part_of_speech=None, example=None):
        """Sua thong tin tu. Khong doi khoa nen khong anh huong cau truc cay."""
        entry = self.search(word)
        if entry is None:
            return False

        if meaning is not None:
            entry.meaning = meaning
        if part_of_speech is not None:
            entry.part_of_speech = part_of_speech
        if example is not None:
            entry.example = example
        return True

    # ------------------------------------------------------------------
    # 4. TIM TU NHO NHAT (de quy)                 O(log n) -> O(n)
    # ------------------------------------------------------------------
    def _find_min(self, node):
        if node is None or node.left is None:
            return node
        return self._find_min(node.left)

    def find_min(self):
        node = self._find_min(self.root)
        return node.entry if node else None

    def min_word(self):
        return self.find_min()

    # ------------------------------------------------------------------
    # 5. TIM TU LON NHAT (de quy)                 O(log n) -> O(n)
    # ------------------------------------------------------------------
    def _find_max(self, node):
        if node is None or node.right is None:
            return node
        return self._find_max(node.right)

    def find_max(self):
        node = self._find_max(self.root)
        return node.entry if node else None

    def max_word(self):
        return self.find_max()

    # ------------------------------------------------------------------
    # 6. XOA TU (vong lap, khong lo RecursionError)  O(log n) -> O(n)
    # ------------------------------------------------------------------
    def delete(self, word):
        key = self._normalize(word)

        # Tim nut can xoa va nut cha
        parent, node = None, self.root
        while node is not None and node.key != key:
            parent = node
            node = node.left if key < node.key else node.right

        if node is None:
            return False

        # Truong hop 2 con: thay bang successor (nho nhat cay con phai),
        # sau do chuyen sang xoa successor (chi co toi da 1 con phai)
        if node.left is not None and node.right is not None:
            succ_parent, succ = node, node.right
            while succ.left is not None:
                succ_parent, succ = succ, succ.left
            node.entry, node.key = succ.entry, succ.key
            parent, node = succ_parent, succ

        # Truong hop nut la hoac 1 con: noi cha voi con (co the la None)
        child = node.left if node.left is not None else node.right

        if parent is None:
            self.root = child
        elif parent.left is node:
            parent.left = child
        else:
            parent.right = child

        self.size -= 1
        return True

    # ------------------------------------------------------------------
    # 7. DUYET IN-ORDER (de quy)                  O(n)
    # ------------------------------------------------------------------
    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.entry)
            self._inorder(node.right, result)

    def inorder(self):
        """Danh sach tu theo thu tu chu cai."""
        result = []
        self._inorder(self.root, result)
        return result

    def inorder_iter(self):
        """Ban dung ngan xep, an toan voi cay suy bien n lon."""
        result, stack, current = [], [], self.root
        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.entry)
            current = current.right
        return result

    # ------------------------------------------------------------------
    # 8. DUYET PRE-ORDER (de quy)                 O(n)
    # ------------------------------------------------------------------
    def _preorder(self, node, result):
        if node is not None:
            result.append(node.entry)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    # ------------------------------------------------------------------
    # 9. CHIEU CAO (duyet theo tang, khong de quy)  O(n)
    # ------------------------------------------------------------------
    def height(self):
        level = [self.root] if self.root else []
        h = 0
        while level:
            h += 1
            level = [child for n in level
                     for child in (n.left, n.right) if child is not None]
        return h

    # ------------------------------------------------------------------
    # 10. TIM THEO TIEN TO (de quy, cat nhanh)    O(log n + k) -> O(n)
    # ------------------------------------------------------------------
    def _search_prefix(self, node, prefix, result, limit):
        if node is None:
            return
        if limit is not None and len(result) >= limit:
            return

        head = node.key[:len(prefix)]

        # head > prefix: nut nay lon hon moi tu co tien to -> chi can xet trai
        if prefix <= head:
            self._search_prefix(node.left, prefix, result, limit)

        if head == prefix and (limit is None or len(result) < limit):
            result.append(node.entry)

        # head < prefix: nut nay nho hon moi tu co tien to -> chi can xet phai
        if prefix >= head:
            self._search_prefix(node.right, prefix, result, limit)

    def search_prefix(self, prefix, limit=None):
        """
        Liet ke cac tu bat dau bang prefix, theo thu tu chu cai.
        limit: so ket qua toi da (dung cho o goi y khi go, vd limit=10).
        """
        prefix = self._normalize(prefix)
        result = []
        if prefix:
            self._search_prefix(self.root, prefix, result, limit)
        return result

    def prefix(self, p, limit=None):
        return self.search_prefix(p, limit=limit)

    # ------------------------------------------------------------------
    # 11. DEM SO LUONG TU                         O(1)
    # ------------------------------------------------------------------
    def count(self):
        return self.size

    def __len__(self):
        return self.size
