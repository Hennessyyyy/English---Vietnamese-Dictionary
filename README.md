# A3 - Chủ đề 08: Từ điển Anh – Việt

<p align="center">
  <strong>Thuật toán và cấu trúc dữ liệu · Toán ứng dụng · HPU2</strong>
</p>
<p align="center">
  <em>Ứng dụng tra cứu từ điển Anh – Việt tích hợp so sánh hiệu năng các cấu trúc dữ liệu.</em>
</p>

## Mục lục
1. [Giới thiệu đề tài](#1-giới-thiệu-đề-tài)
2. [Công nghệ và cấu trúc thư mục](#2-công-nghệ-và-cấu-trúc-thư-mục)
3. [Thiết kế cấu trúc dữ liệu](#3-thiết-kế-cấu-trúc-dữ-liệu)
4. [Chức năng đã hoàn thành](#4-chức-năng-đã-hoàn-thành)
5. [Phân tích độ phức tạp](#5-phân-tích-độ-phức-tạp)
6. [Thực nghiệm và biểu đồ](#6-thực-nghiệm-và-biểu-đồ)
7. [Ghi chú](#7-ghi-chú)
8. [Thành viên](#8-thành-viên)
9. [Tài liệu tham khảo](#9-tài-liệu-tham-khảo)

---

## **1. Giới thiệu đề tài**
* **Bối cảnh & Lý do chọn đề tài:** Việc tra cứu từ vựng nhanh chóng đòi hỏi cách tổ chức dữ liệu tối ưu trong bộ nhớ. Đề tài xây dựng ứng dụng Từ điển Anh – Việt nhằm minh họa trực quan cách áp dụng các cấu trúc dữ liệu cơ bản vào bài toán thực tế.
* **Mục tiêu:**
  * Xây dựng ứng dụng tra cứu từ điển Anh – Việt có giao diện đồ họa (GUI) thân thiện.
  * Cài đặt và đối chiếu hiệu năng giữa **Cây tìm kiếm nhị phân (BST)** và **Mảng đã sắp xếp (Sorted Array)** kết hợp tìm kiếm nhị phân.
  * Quản lý lịch sử tra cứu và thao tác hoàn tác (Undo) bằng **Danh sách liên kết (Linked List)** và **Ngăn xếp (Stack)**.

---

## **2. Công nghệ và cấu trúc thư mục**

### Công nghệ sử dụng
* **Ngôn ngữ lập trình:** Python 3.14
* **Giao diện người dùng (GUI):** Tkinter *(cập nhật theo thư viện nhóm dùng trong `gui.py`)*
* **Đo lường & Trực quan hóa dữ liệu:** `time` / `timeit`, `matplotlib`
* **Kiểm thử:** `unittest` / `pytest`

### Cấu trúc thư mục
```text
├── README.md
├── requirements.txt
├── data/            # Dữ liệu từ điển (JSON/CSV/TXT) và nguồn dữ liệu gốc
├── src/
│   ├── bst.py           # Cài đặt Cây tìm kiếm nhị phân (Binary Search Tree)
│   ├── sorted_array.py  # Cài đặt Mảng sắp xếp & Tìm kiếm nhị phân (Binary Search)
│   ├── recent_list.py   # Cài đặt Danh sách liên kết (Linked List) + Ngăn xếp (Stack)
│   ├── gui.py           # Giao diện đồ họa người dùng
│   └── main.py          # Điểm khởi chạy chính của ứng dụng
├── experiments/     # Mã nguồn đo thời gian thực thi và xuất biểu đồ so sánh
├── docs/            # Báo cáo chi tiết, ảnh biểu đồ thực nghiệm, GIF demo
└── tests/           # Các kịch bản kiểm thử đơn vị (Unit tests)
```

### Hướng dẫn cài đặt và chạy
```bash
# 1. Cài đặt các thư viện cần thiết
pip install -r requirements.txt

# 2. Chạy ứng dụng từ điển
python src/main.py

# 3. Chạy thực nghiệm đo hiệu năng (tùy chọn)
python experiments/benchmark.py
```

---

## **3. Thiết kế cấu trúc dữ liệu**

1. **Mảng đã sắp xếp (`sorted_array.py`):**
   * Lưu trữ danh sách các cặp `(từ_tiếng_anh, nghĩa_tiếng_việt)` được sắp xếp tăng dần theo thứ tự từ điển (alphabet).
   * Sử dụng thuật toán **Tìm kiếm nhị phân (Binary Search)** để tra cứu từ và tìm kiếm tiền tố (prefix search).
2. **Cây tìm kiếm nhị phân (`bst.py`):**
   * Mỗi nút (`Node`) lưu thông tin từ vựng (`word`), giải nghĩa (`meaning`), phiên âm/từ loại (nếu có) cùng hai con trỏ `left` và `right`.
   * Quy tắc: Cây con trái chứa các từ có thứ tự từ điển nhỏ hơn nút gốc; cây con phải chứa các từ lớn hơn nút gốc.
3. **Lịch sử & Hoàn tác (`recent_list.py`):**
   * **Danh sách liên kết (Linked List):** Lưu trữ danh sách các từ vừa tra cứu gần đây theo thứ tự thời gian, dễ dàng đưa từ mới tra lên đầu danh sách.
   * **Ngăn xếp (Stack):** Lưu trạng thái các thao tác thêm/xóa/sửa từ vựng để hỗ trợ tính năng hoàn tác (Undo) theo cơ chế LIFO.

---

## **4. Chức năng đã hoàn thành**
* [x] **Tra cứu từ vựng Anh – Việt:** Hỗ trợ tìm kiếm chính xác và gợi ý từ theo tiền tố (Auto-complete).
* [x] **Chuyển đổi cấu trúc dữ liệu:** Cho phép người dùng chọn backend xử lý là `BST` hoặc `Sorted Array` ngay trên giao diện và hiển thị thời gian phản hồi thực tế.
* [x] **Cập nhật từ điển (CRUD):** Thêm từ mới, chỉnh sửa nghĩa của từ, xóa từ khỏi bộ từ điển.
* [x] **Lịch sử tra cứu & Hoàn tác:** Xem danh sách từ đã tra gần đây (Linked List) và khôi phục thao tác vừa thực hiện (Stack).
* [x] **Giao diện trực quan & Demo:**

![Demo Ứng Dụng](docs/demo.gif)

---

## **5. Phân tích độ phức tạp**

Gọi $n$ là số lượng từ vựng trong từ điển:

| Thao tác / Tiêu chí | Sorted Array (Binary Search) | Binary Search Tree (Trung bình) | Binary Search Tree (Xấu nhất - cây lệch) | Linked List / Stack (Lịch sử & Undo) |
| :--- | :---: | :---: | :---: | :---: |
| **Tìm kiếm (Search)** | $O(\log n)$ | $O(\log n)$ | $O(n)$ | $O(k)$ *(với $k$ là độ dài lịch sử)* |
| **Thêm từ (Insert)** | $O(n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ *(thêm đầu danh sách / push)* |
| **Xóa từ (Delete)** | $O(n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ *(pop khỏi stack)* |
| **Duyệt theo thứ tự (In-order)** | $O(n)$ | $O(n)$ | $O(n)$ | $O(k)$ |
| **Bộ nhớ (Space)** | $O(n)$ | $O(n)$ | $O(n)$ | $O(k)$ |

> **Nhận xét:** `Sorted Array` cho tốc độ tìm kiếm ổn định ở mức $O(\log n)$ và tận dụng tốt bộ nhớ đệm (cache locality), nhưng tốn chi phí $O(n)$ dịch chuyển phần tử khi thêm/xóa. Ngược lại, `BST` tối ưu việc thêm/xóa động ở mức $O(\log n)$ khi dữ liệu phân bố ngẫu nhiên, nhưng có nguy cơ suy biến thành danh sách liên kết ($O(n)$) nếu nạp dữ liệu đã sắp xếp sẵn.

---

## **6. Thực nghiệm và biểu đồ**

### Kịch bản thực nghiệm
* **Bộ dữ liệu kiểm thử:** Chia thành các mốc kích thước $N = 1.000,\; 5.000,\; 10.000,\; 50.000$ từ vựng.
* **Chỉ số đo lường:** Thời gian nạp dữ liệu (Build time), thời gian tra cứu trung bình trên $1.000$ truy vấn ngẫu nhiên, và thời gian thêm/xóa từ.

### Kết quả đo lường
| Kích thước dữ liệu ($N$) | Tìm kiếm - Sorted Array (ms) | Tìm kiếm - BST (ms) | Thêm từ - Sorted Array (ms) | Thêm từ - BST (ms) |
| :---: | :---: | :---: | :---: | :---: |
| $1.000$ | ... | ... | ... | ... |
| $10.000$ | ... | ... | ... | ... |
| $50.000$ | ... | ... | ... | ... |

### Biểu đồ trực quan
![Biểu đồ so sánh hiệu năng](docs/benchmark_chart.png)

---

## **7. Ghi chú**

### Hạn chế
* Cây tìm kiếm nhị phân (`BST`) hiện tại chưa có cơ chế tự cân bằng; nếu nạp file dữ liệu đầu vào đã sắp xếp theo thứ tự bảng chữ cái, cây sẽ bị lệch phải hoàn toàn và hiệu năng giảm về $O(n)$.
* Chưa hỗ trợ tìm kiếm mờ (fuzzy search) khi người dùng nhập sai chính tả hoặc tra cứu từ đồng nghĩa/trái nghĩa.
* Dữ liệu từ điển hiện được nạp toàn bộ vào RAM khi khởi động, có thể tiêu tốn bộ nhớ nếu mở rộng lên hàng triệu mục từ.

### Hướng phát triển
* Nâng cấp `BST` lên các cấu trúc cây tự cân bằng như **AVL Tree**, **Red-Black Tree** hoặc sử dụng **Trie (Cây tiền tố)** để tối ưu hóa tốc độ gợi ý từ (Auto-complete).
* Tích hợp **Hash Table (Bảng băm)** để đạt độ phức tạp tra cứu trung bình $O(1)$.
* Bổ sung tính năng phát âm từ vựng (Text-to-Speech), lưu trữ dữ liệu bền vững bằng **SQLite**, và hỗ trợ tra cứu hai chiều Việt – Anh.

---

## **8. Thành viên:**
| Thành viên | MSSV |
| :--- | :---: |
| Trần Tuấn Tú | 257460112027 |
| Trần Tuỳ Phong | 257460112016 |
| Nguyễn Nhật Quang | 257460112018 |
| Trần Bảo Trung | 257460112026 |

---

## **9. Tài liệu tham khảo**
1. Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, Clifford Stein, *Introduction to Algorithms (CLRS)*, 4th Edition, MIT Press, 2022.
2. Robert Sedgewick, Kevin Wayne, *Algorithms*, 4th Edition, Addison-Wesley Professional, 2011.
3. Tài liệu chính thức của Python Software Foundation: [Python 3 Documentation](https://docs.python.org/3/) & [Time Complexity - Python Wiki](https://wiki.python.org/moin/TimeComplexity).
4. Nguồn dữ liệu từ điển Anh – Việt mở: *(Ghi rõ nguồn bộ dữ liệu bạn đặt trong thư mục `data/`, ví dụ: Free Vietnamese Dictionary Project / StarDict / Kaggle).*