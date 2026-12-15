# A3 - Chủ đề 08: Từ điển Anh – Việt

<p align="center">
  <strong>Thuật toán và cấu trúc dữ liệu · Toán ứng dụng · HPU2</strong>
</p>
<p align="center">
  <em>Ứng dụng tra cứu từ điển Anh – Việt sử dụng Cây tìm kiếm nhị phân (BST), Mảng sắp xếp (Sorted Array), Danh sách liên kết và Ngăn xếp.</em>
</p>

## Mục lục
1. [Giới thiệu đề tài](#1-giới-thiệu-đề-tài)
2. [Công nghệ, cấu trúc thư mục và cách chạy](#2-công-nghệ-cấu-trúc-thư-mục-và-cách-chạy)
3. [Thiết kế cấu trúc dữ liệu](#3-thiết-kế-cấu-trúc-dữ-liệu)
4. [Chức năng đã hoàn thành](#4-chức-năng-đã-hoàn-thành)
5. [Phân tích độ phức tạp](#5-phân-tích-độ-phức-tạp)
6. [Thực nghiệm và biểu đồ](#6-thực-nghiệm-và-biểu-đồ)
7. [Hạn chế](#7-hạn-chế)
8. [Thành viên](#8-thành-viên)

---

## **1. Giới thiệu đề tài**
* **Bối cảnh đề tài:** Bài toán tra cứu từ điển đòi hỏi cấu trúc dữ liệu phù hợp để đảm bảo tốc độ tìm kiếm, liệt kê theo tiền tố và cập nhật dữ liệu. Đề tài xây dựng ứng dụng Từ điển Anh – Việt trên tập dữ liệu $18.347$ từ nhằm minh họa và đối chiếu hiệu năng giữa các cấu trúc dữ liệu cơ bản.
* **Mục tiêu:**
  * Xây dựng ứng dụng tra cứu từ điển Anh – Việt có giao diện đồ họa (GUI) bằng `tkinter`.
  * Tự cài đặt và đối chiếu hiệu năng giữa **Cây tìm kiếm nhị phân (BST)** và **Mảng đã sắp xếp (Sorted Array)** sử dụng tìm kiếm nhị phân (không dùng `sorted`, `bisect`, `dict` cho phần lõi).
  * Quản lý lịch sử từ tra gần đây bằng **Danh sách liên kết đơn (Linked List)** và điều hướng quay lại bằng **Ngăn xếp (Stack)**.

---

## **2. Công nghệ, cấu trúc thư mục và cách chạy**

### Công nghệ sử dụng
* **Ngôn ngữ lập trình:** Python 3
* **Giao diện người dùng (GUI):** `tkinter` / `ttk`
* **Đo lường & Trực quan hóa dữ liệu:** `time`, `matplotlib`
* **Kiểm thử:** `unittest`

### Cấu trúc thư mục
```text
├── README.md
├── data/
│   ├── eng_vie_dictionary.csv   # Bộ dữ liệu chính (18.347 từ)
│   ├── dict_1k.csv              # Tập con 1.000 từ
│   ├── dict_10k.csv             # Tập con 10.000 từ
│   └── dict_31.csv              # Tập con 31 từ
├── docs/
│   ├── giao_dien_tkinter.png    # Ảnh chụp giao diện ứng dụng
│   └── charts/                  # 4 biểu đồ thực nghiệm (.png)
├── src/
│   ├── bst.py                   # Cài đặt Cây tìm kiếm nhị phân (BST, WordEntry)
│   ├── sorted_array.py          # Cài đặt Mảng sắp xếp (merge_sort, SortedArrayDict)
│   ├── recent_list.py           # Cài đặt RecentList (Linked List) và BackStack (Stack)
│   ├── data_loader.py           # Đọc dữ liệu từ điển từ file CSV
│   ├── gui.py                   # Giao diện người dùng Tkinter (DictionaryGUI)
│   └── main.py                  # Điểm khởi chạy chính của ứng dụng
├── experiments/
│   └── thuc_nghiem.py           # Mã nguồn chạy thực nghiệm và xuất biểu đồ vào docs/charts/
└── tests/
    ├── demo_gui.py              # Chạy thử giao diện với BST
    └── test_recent.py           # Kiểm thử RecentList và BackStack
```

### Hướng dẫn chạy
* **Khởi chạy ứng dụng giao diện:**
  ```bash
  python src/main.py
  ```
* **Chạy thực nghiệm và xuất 4 biểu đồ vào `docs/charts/`:**
  ```bash
  python experiments/thuc_nghiem.py
  ```
* **Chạy kiểm thử đơn vị:**
  ```bash
  python src/sorted_array.py
  python -m tests.test_recent
  python experiments/test_bst.py
  ```

---

## **3. Thiết kế cấu trúc dữ liệu**

1. **Cây tìm kiếm nhị phân (`src/bst.py`):**
   * Mỗi nút (`Node`) lưu `entry` (`WordEntry` gồm `word`, `meaning`, `part_of_speech`, `example`), `key` (từ đã chuẩn hóa bằng `strip().casefold()`), và hai con trỏ `left`, `right`.
   * Hỗ trợ tra cứu, thêm (kèm xử lý từ trùng theo 3 chế độ: `reject`, `overwrite`, `merge`), sửa, xóa; các phép toán đệ quy gồm duyệt `inorder`, `preorder`, tìm theo tiền tố `search_prefix` (cắt nhánh), `find_min`, `find_max`, cùng `inorder_iter` và `height` không đệ quy.
2. **Mảng đã sắp xếp (`src/sorted_array.py`):**
   * `SortedArrayDict` lưu trữ dữ liệu bằng hai mảng song song `keys[]` và `entries[]` được sắp xếp tăng dần bằng thuật toán `merge_sort` tự cài đặt.
   * Sử dụng tìm kiếm nhị phân (`binary_search`, `lower_bound`) để tra cứu chính xác, đếm số phép so sánh và liệt kê từ theo tiền tố (`prefix_search`, `search_prefix`).
3. **Lịch sử & Điều hướng (`src/recent_list.py`):**
   * **`RecentList` (Danh sách liên kết đơn):** Lưu tối đa $k$ từ tra gần đây ($k = 10$ trong GUI), không trùng lặp, từ mới tra được đưa lên đầu danh sách.
   * **`BackStack` (Ngăn xếp):** Lưu các từ đã xem trước đó theo cơ chế LIFO để phục vụ chức năng "Quay lại" trên giao diện.

---

## **4. Chức năng đã hoàn thành**
* [x] **Tra cứu từ vựng Anh – Việt:** Tra cứu chính xác (không phân biệt hoa/thường) và gợi ý tối đa 20 từ theo tiền tố khi nhập.
* [x] **Chuyển đổi & đối chiếu cấu trúc dữ liệu:** Cho phép chọn backend `BST` hoặc `Sorted Array` trên giao diện, đồng thời hiển thị thời gian tra cứu ($\mu\text{s}$), số phép so sánh, số lượng từ, chiều cao BST và từ nhỏ nhất/lớn nhất.
* [x] **Cập nhật từ điển:** Thêm từ mới, sửa nghĩa/loại từ/ví dụ, xóa từ (đồng bộ trên cả `BST` và `SortedArrayDict`).
* [x] **Lịch sử, quay lại & đánh dấu:** Xem danh sách từ tra gần đây (`RecentList`), quay lại từ trước (`BackStack`) và quản lý danh sách từ đánh dấu (`favorites`).

![Giao diện ứng dụng](docs/giao_dien_tkinter.png)

---

## **5. Phân tích độ phức tạp**

Gọi $n$ là số lượng từ trong từ điển, $m$ là số kết quả trả về theo tiền tố, và $k$ là kích thước tối đa của danh sách lịch sử:

| Thao tác / Tiêu chí | Sorted Array (Binary Search) | BST (Trung bình) | BST (Xấu nhất - cây suy biến) | Linked List / Stack |
| :--- | :---: | :---: | :---: | :---: |
| **Tìm kiếm (Search)** | $O(\log n)$ | $O(\log n)$ | $O(n)$ | $O(k)$ |
| **Liệt kê theo tiền tố** | $O(\log n + m)$ | $O(\log n + m)$ | $O(n)$ | — |
| **Thêm từ (Insert)** | $O(n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ *(đầu danh sách / push)* |
| **Xóa từ (Delete)** | $O(n)$ | $O(\log n)$ | $O(n)$ | $O(1)$ *(pop)* |
| **Duyệt theo thứ tự** | $O(n)$ | $O(n)$ | $O(n)$ | $O(k)$ |
| **Bộ nhớ (Space)** | $O(n)$ | $O(n)$ | $O(n)$ | $O(k)$ |

> **Nhận xét:** `SortedArrayDict` cho thời gian tìm kiếm ổn định ở mức $O(\log n)$, nhưng chi phí thêm/xóa là $O(n)$ do phải dịch chuyển phần tử trong mảng. Ngược lại, `BST` đạt $O(\log n)$ cho cả tra cứu, thêm và xóa khi dữ liệu được nạp ngẫu nhiên, nhưng suy biến thành $O(n)$ nếu nạp theo thứ tự chữ cái tăng dần.

---

## **6. Thực nghiệm và biểu đồ**

### Kịch bản thực nghiệm (`experiments/thuc_nghiem.py`)
* **Bộ dữ liệu:** `data/eng_vie_dictionary.csv` với $n = 18.347$ từ vựng tiếng Anh.
* **Nội dung đo đạc:**
  1. Chiều cao BST khi nạp theo thứ tự chữ cái so với nạp ngẫu nhiên ($n \in [100, 3.000]$).
  2. Thời gian tra cứu trung bình trên một từ ($\mu\text{s}$/từ) giữa BST (nạp ngẫu nhiên) và Tìm kiếm nhị phân trên mảng sắp xếp ($n \in [1.000, 18.347]$), vẽ trên thang log–log.
  3. Phân bố số lượng từ theo 26 chữ cái đầu.
  4. Trực quan hóa hình dạng cây BST với $n = 31$ trong 3 trường hợp: nạp ngẫu nhiên, nạp tăng dần (suy biến) và nạp cân bằng hoàn hảo.

### Kết quả đo lường tiêu biểu (Trên mẫu máy cụ thể)
| Số lượng từ ($n$) | Thời gian tra - BST ($\mu\text{s}$/từ) | Thời gian tra - Binary Search ($\mu\text{s}$/từ) | Chiều cao BST (nạp ngẫu nhiên, $n \le 3.000$) |
| :---: | :---: | :---: | :---: |
| $1.000$ | $0.772$ | $1.389$ | $19$ *(tại $n=698$)* |
| $3.480$ | $0.925$ | $1.674$ | $25$ *(tại $n=3.000$)* |
| $7.990$ | $1.125$ | $1.842$ | — |
| $18.347$ | $1.305$ | $2.016$ | $33$ *(toàn bộ tập dữ liệu)* |

### Biểu đồ trực quan
![Chiều cao BST](docs/charts/1_chieu_cao_bst.png)
![Thời gian tra cứu log-log](docs/charts/2_thoi_gian_log_log.png)
![Phân bố từ theo chữ cái đầu](docs/charts/3_so_tu_theo_chu_cai.png)
![Hình dạng BST với n = 31](docs/charts/4_hinh_bst_n31.png)

---

## **7. Hạn chế**
* Cây tìm kiếm nhị phân (`BST`) chưa cài đặt cơ chế tự cân bằng (như AVL hoặc Red-Black Tree); nếu nạp trực tiếp dữ liệu đã sắp xếp mà không xáo trộn, chiều cao cây đạt $h = n$ và độ phức tạp suy biến về $O(n)$.
* Chưa hỗ trợ tìm kiếm mờ (fuzzy search) khi người dùng nhập sai chính tả hoặc tra cứu hai chiều Việt – Anh.
* Dữ liệu hiện được nạp toàn bộ vào bộ nhớ RAM từ file CSV khi khởi động.
* Danh sách đánh dấu chỉ tồn tại trong phiên đang chạy.

---

## **8. Thành viên**
| Thành viên | MSSV | Công việc |
| :--- | :--- | :---: |
| Trần Tuấn Tú | 257460112027 | Chuẩn bị data |
| Trần Tuỳ Phong | 257460112016 | Cài đặt giao diện |
| Nguyễn Nhật Quang | 257460112018 | BST |
| Trần Bảo Trung | 257460112026 | Kiểm thử & Vẽ biểu đồ |
