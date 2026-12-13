
from src.recent_list import RecentList, BackStack

# Kiểm tra danh sách liên kết
recent = RecentList(3)

recent.add("apple")
recent.add("book")
recent.add("cat")
recent.add("dog")

assert recent.items() == ["dog", "cat", "book"]

recent.add("CAT")
assert recent.items() == ["cat", "dog", "book"]

# Kiểm tra ngăn xếp
stack = BackStack()

stack.push("apple")
stack.push("book")
stack.push("cat")

assert stack.pop() == "cat"
assert stack.pop() == "book"
assert stack.pop() == "apple"
assert stack.pop() is None

print("Tat ca kiem thu deu thanh cong!")
