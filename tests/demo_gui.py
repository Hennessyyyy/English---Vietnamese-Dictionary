
from src.gui import run_gui


# Dữ liệu giả chỉ dùng để kiểm thử giao diện
class DemoBST:

    def __init__(self):
        self.data = [
            ("apple", "Quả táo\nLoại từ: noun"),
            ("book", "Quyển sách\nLoại từ: noun"),
            ("cat", "Con mèo\nLoại từ: noun"),
            ("dog", "Con chó\nLoại từ: noun"),
            ("computer", "Máy tính\nLoại từ: noun"),
            ("compute", "Tính toán\nLoại từ: verb"),
            ("hello", "Xin chào"),
            ("student", "Học sinh, sinh viên")
        ]

    def search(self, word):
        for w, meaning in self.data:
            if w == word:
                return meaning
        return None

    def prefix(self, p):
        return [
            w for w, meaning in self.data
            if w.startswith(p)
        ]

    def insert(self, word, meaning):
        self.data.append((word, meaning))

    def update(self, word, meaning):
        for i, item in enumerate(self.data):
            if item[0] == word:
                self.data[i] = (word, meaning)
                return

    def delete(self, word):
        self.data = [
            item for item in self.data
            if item[0] != word
        ]


if __name__ == "__main__":
    bst = DemoBST()
    run_gui(bst)
