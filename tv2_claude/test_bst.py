#test_commit
import random
import sys
import unittest

from thuat_toan_v2 import BST

sys.setrecursionlimit(50000)


def build(words):
    tree = BST()
    for w in words:
        tree.insert(w, "nghia " + w)
    return tree


def words_of(entries):
    return [e.word for e in entries]


class TestInsertSearch(unittest.TestCase):
    def test_insert_and_search_case_insensitive(self):
        t = build(["apple"])
        self.assertEqual(t.search("APPLE").word, "apple")
        self.assertEqual(t.search("  Apple ").word, "apple")
        self.assertIsNone(t.search("banana"))

    def test_duplicate_reject(self):
        t = build(["apple"])
        self.assertFalse(t.insert("APPLE", "x"))
        self.assertEqual(t.count(), 1)
        self.assertEqual(t.search("apple").meaning, "nghia apple")

    def test_duplicate_overwrite(self):
        t = build(["apple"])
        self.assertTrue(t.insert("Apple", "moi", "noun", "vd",
                                 on_duplicate="overwrite"))
        self.assertEqual(t.search("apple").meaning, "moi")
        self.assertEqual(t.count(), 1)

    def test_duplicate_merge(self):
        t = BST()
        t.insert("book", "quyen sach", "noun")
        self.assertTrue(t.insert("book", "dat cho", "verb",
                                 on_duplicate="merge"))
        e = t.search("book")
        self.assertEqual(e.meaning, "quyen sach; dat cho")
        self.assertEqual(e.part_of_speech, "noun, verb")
        self.assertFalse(t.insert("book", "dat cho", "verb",
                                  on_duplicate="merge"))
        self.assertEqual(t.count(), 1)

    def test_empty_word(self):
        t = BST()
        with self.assertRaises(ValueError):
            t.insert("   ", "x")
        with self.assertRaises(ValueError):
            t.insert("", "x")


class TestUpdate(unittest.TestCase):
    def test_update(self):
        t = build(["apple"])
        self.assertTrue(t.update("APPLE", meaning="tao"))
        self.assertEqual(t.search("apple").meaning, "tao")
        self.assertFalse(t.update("zzz", meaning="x"))


class TestDelete(unittest.TestCase):
    def setUp(self):
        #        m
        #      /   \
        #     d     t
        #    / \   /
        #   b   f  p
        self.t = build(["m", "d", "t", "b", "f", "p"])

    def test_delete_leaf(self):
        self.assertTrue(self.t.delete("b"))
        self.assertEqual(words_of(self.t.inorder()), ["d", "f", "m", "p", "t"])

    def test_delete_one_child(self):
        self.assertTrue(self.t.delete("t"))
        self.assertEqual(words_of(self.t.inorder()), ["b", "d", "f", "m", "p"])

    def test_delete_two_children(self):
        self.assertTrue(self.t.delete("d"))
        self.assertEqual(words_of(self.t.inorder()), ["b", "f", "m", "p", "t"])

    def test_delete_root_two_children(self):
        self.assertTrue(self.t.delete("M"))
        self.assertEqual(words_of(self.t.inorder()), ["b", "d", "f", "p", "t"])
        self.assertEqual(self.t.count(), 5)

    def test_delete_missing_and_twice(self):
        self.assertFalse(self.t.delete("zzz"))
        self.assertTrue(self.t.delete("b"))
        self.assertFalse(self.t.delete("b"))

    def test_delete_until_empty(self):
        for w in ["m", "d", "t", "b", "f", "p"]:
            self.assertTrue(self.t.delete(w))
        self.assertIsNone(self.t.root)
        self.assertEqual(self.t.count(), 0)
        self.assertEqual(self.t.height(), 0)


class TestTraversalMinMaxHeight(unittest.TestCase):
    def test_example(self):
        t = build(["apple", "book", "computer", "cat", "banana"])
        self.assertEqual(words_of(t.inorder()),
                         ["apple", "banana", "book", "cat", "computer"])
        self.assertEqual(words_of(t.preorder()),
                         ["apple", "book", "banana", "computer", "cat"])
        self.assertEqual(t.find_min().word, "apple")
        self.assertEqual(t.find_max().word, "computer")
        self.assertEqual(t.height(), 4)
        self.assertEqual(words_of(t.inorder_iter()), words_of(t.inorder()))

    def test_empty_tree(self):
        t = BST()
        self.assertIsNone(t.find_min())
        self.assertIsNone(t.find_max())
        self.assertEqual(t.height(), 0)
        self.assertEqual(t.inorder(), [])
        self.assertEqual(t.search_prefix("a"), [])

    def test_sorted_insert_is_degenerate(self):
        n = 2000
        words = [f"w{i:05d}" for i in range(n)]
        t = build(words)
        self.assertEqual(t.height(), n)
        self.assertEqual(len(t.inorder_iter()), n)
        self.assertTrue(t.delete("w00000"))


class TestPrefix(unittest.TestCase):
    def setUp(self):
        self.words = ["car", "card", "care", "cat", "cart", "dog", "ca",
                      "apple", "zoo", "Cab"]
        random.seed(1)
        shuffled = self.words[:]
        random.shuffle(shuffled)
        self.t = build(shuffled)

    def test_prefix_matches_bruteforce(self):
        for p in ["c", "ca", "car", "cat", "d", "do", "z", "x", "CA", "apple"]:
            expected = sorted(w for w in (x.casefold() for x in self.words)
                              if w.startswith(p.casefold()))
            got = [w.casefold() for w in words_of(self.t.search_prefix(p))]
            self.assertEqual(got, expected, p)

    def test_prefix_limit(self):
        got = words_of(self.t.search_prefix("ca", limit=3))
        self.assertEqual(len(got), 3)
        self.assertEqual([w.casefold() for w in got], ["ca", "cab", "car"])

    def test_prefix_empty_or_no_match(self):
        self.assertEqual(self.t.search_prefix(""), [])
        self.assertEqual(self.t.search_prefix("   "), [])
        self.assertEqual(self.t.search_prefix("xyz"), [])

    def test_prefix_random_large(self):
        random.seed(7)
        letters = "abc"
        words = {"".join(random.choice(letters)
                         for _ in range(random.randint(1, 6)))
                 for _ in range(500)}
        t = build(list(words))
        for p in ["a", "ab", "abc", "ba", "cc", "bbb"]:
            expected = sorted(w for w in words if w.startswith(p))
            self.assertEqual(words_of(t.search_prefix(p)), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)