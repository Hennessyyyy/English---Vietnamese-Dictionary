'''
I.Tổng quan chương trình
Tkinter: Tạo cửa sổ, nút bấm, ô nhập liệu
DictionaryGUI: Điều khiển toàn bộ giao diện
BST: Cây tìm kiếm nhị phân, xử lý dữ liệu từ điển
RecentList: Lưu lịch sử tra từ
BackStack : Lưu các từ trước đó để quay lại
favorites: Danh sách các từ được đánh dấu
'''

#II.Khai báo thư viện
import time
import tkinter as tk
#Nhập thư viện tạo giao diện đồ họa đặt tên viết tắt là tk
from tkinter import ttk,messagebox,simpledialog
#ttk: Cung cấp các thành phần giao diện như nút bấm, nhãn, khung và ô nhập
#messagebox: Tạo hộp thoại thông báo,cảnh báo, xác nhận
#simpledialog: Tạo hộp thư thoại để người dùng nhập dữ liệu

#Nhập cấu trúc dữ liệu từ file khác

if __package__:
#Kiểm tra file có đang được chạy trong ngữ cảnh một package hay không
    from .recent_list import RecentList, BackStack
    #Nhập 2 class từ module recent_list trong cùng package
else:
    from recent_list import RecentList, BackStack
    #Nhập 2 class trực tiếp từ module recent_list
#chủ yếu làm màu, hỗ trợ nhiều cách chạy

#III.Code chính

#1.Hàm khởi tạo giao diện

class DictionaryGUI: 
#Khai báo lớp quản lý giao diện từ điển
    def __init__(self, root, bst, sorted_array=None):
    #Hàm khởi tạo nhận vào cửa sổ, cây tìm kiếm nhị phân và (tùy chọn) mảng sắp xếp
        self.root=root
        #Lưu cửa sổ chính vào đối tượng
        self.bst=bst
        #Lưu cây từ điển để sử dụng trong các phương thức khác
        self.sorted_array=sorted_array
        #Lưu mảng sắp xếp (tìm kiếm nhị phân) để đối chiếu và chuyển đổi backend
        self.backend_var = tk.StringVar(value="BST")

        #trong đó root là cửa sổ chính, còn bst là đối tượng quản lý các từ và nghĩa

        self.recent = RecentList(10)  #Nghĩa là tạo danh sách liên kết có sức chứa tối đa 10 từ
        self.back_stack= BackStack()  #Tạo một ngăn xếp rỗng

        self.current_word = None
        #Ban đầu chưa có từ nào được tra thành công và lưu làm từ hiện tại
        self.favorites = []
        #Tạo list python rỗng để lưu các từ được đánh dấu

        self.root.title("Từ điển Anh-Việt")
        #Đặt tên cửa sổ
        self.root.geometry("1000x750")
        #kích thước 900 chiều rộng 600 chiều cao pixel
        self.create_widgets()
    #2.Tạo các thành phần giao diện

    #2.1 Tạo tiêu đề

    def create_widgets(self):
    #Khai báo phương thức tạo giao diện.

        title = ttk.Label( #Tạo nhãn hiển thị văn bản.
            self.root,     #Đặt nhãn trong cửa sổ chính.
            text="TỪ ĐIỂN ANH - VIỆT", #Nội dung
            font=("Arial", 24, "bold")  #Font Arial, cỡ 24, in đậm.
        )
        title.pack(pady=20) #Đưa nhãn lên giao diện.Tạo khoảng cách 20 pixel phía trên và dưới.

        #Tạo một thành phần bằng ttk.Label() chưa đủ để nó xuất hiện trên cửa sổ. Cần thêm phương thức bố trí như pack().

        #2.2.Tạo thanh tìm kiếm
        search_frame = ttk.Frame(self.root)
        #Tạo khung để chứa các thành phần khác, khung nằm trong cửa sổ chính
        search_frame.pack(fill="x", padx=20)
        #Khung mở rộng theo chiều ngang, tạo khoảng cách 2 bên trái,phải

        self.search_var=tk.StringVar()
        #Tạo 1 biến chuỗi đặc biệt của Tkinter để lưu và theo dõi nội dung người nhập

        self.entry=ttk.Entry( #Tạo ô nhập văn bản
            search_frame, #Đặt ô nhập vào trong khung tìm kiếm
            textvariable=self.search_var, #Liên kết nội dung ô nhập với biến search_var
            font=("Arial",16) #Font arial, cỡ chữ 16
        )

        self.entry.pack(side='left',fill='x',expand=True)
        #bố trí ô nhập về bên trái trong khung, kéo dài theo chiều ngang, cho phép chiếm thêm không gian còn trống

        #2.3.Tạo nút tra từ

        ttk.Button(     #Tạo nút bấm
            search_frame,   #Đặt nút trong khung tìm kiếm
            text="Tra từ",  #Chữ hiển trị trên nút
            command= self.search_word   #khi nhấn nút, gọi hàm search_word
        ).pack(side="left",padx=5)      #Bố trí nút từ phía bên trái của khung, khoảng cách ngang 5 pixel

        if self.sorted_array is not None:
            ttk.Label(search_frame, text="Cấu trúc:").pack(side="left", padx=(10, 4))
            backend_box = ttk.Combobox(
                search_frame,
                textvariable=self.backend_var,
                values=("BST", "Sorted Array"),
                state="readonly",
                width=13
            )
            backend_box.pack(side="left")
            backend_box.bind("<<ComboboxSelected>>", lambda _e: self.show_suggestions())

        #Nếu không có dấu() thì nghĩa là truyền phương thức để Tkinter gọi khi người dùng bấm nút. Nếu có dấu() thì python sẽ gọi phương thức ngay lúc tạo nút

        #2.4. Cho phép Enter để tra nút
        self.entry.bind(                                    #Gắn một sự kiện với một hành động
            "<Return>", lambda event: self.search_word()    #Sự kiện nhấn phím enter, tạo một hàm ngắn, nhận sự kiện từ Tkinter, gọi phương thức tra từ
        )

        #Giúp người chỉ cần enter

        #2.5.Tự động gợi ý khi nhập từ
        self.search_var.trace_add(      #Theo dõi sự thay đổi của biến
            "write",self.show_suggestions #Gọi phương thức hiển thị gợi ý mỗi khi biến thay đổi
        )

        #2.6 Tạo khu vực nội dung

        content = ttk.Frame(self.root) #Tạo khung nội dung chính
        content.pack(
            side="top", fill="both", expand=True,
            padx=20, pady=15
        )

        left = ttk.Frame(content)   #Tạo khung con nằm trong khung nội dung 
        left.pack(side="left",fill="y") #Đặt khung con về bên trái, mở rộng theo chiều dọc

        #Khung left dùng để chứa 3 danh sách: Gợi ý từ, tra gần đây và từ đánh dấu

        #2.7.Tạo danh sách từ gợi ý
        ttk.Label(left, text="GỢI Ý TỪ").pack()     #Tạo tiêu đề cho danh sách gợi ý

        self.suggestions=tk.Listbox(  #Tạo hộp danh sách chứa nhiều phần tử
            left, width=25, height=8   #Đặt danh sách ở khung bên trái, Chiều rộng khoảng 25 ký tự, Chiều cao hiển thị 8 dòng
        )
        self.suggestions.pack(pady=5) #Bố trí danh sách với khoảng cách dọc 5 pixel

        self.suggestions.bind(
            "<Double-Button-1>",    #sự kiện nháy đúp chuột
            lambda event: self.select_word(self.suggestions)    #Gọi select word và truyền danh sách gợi ý vào để xác đinh từ được chọn
        )

        #2.8.Tạo danh sách tra gần đây
        ttk.Label(left,text="TRA GẦN ĐÂY").pack()

        self.recent_box=tk.Listbox(     #self recent: danh sách liên kết lưu dữ liệu lịch sử, hộp danh sách hiển thị dữ liệu lịch sử trên giao diện
            left,width=25,height=8
        )
        self.recent_box.pack(pady=5)

        self.recent_box.bind(
            "<Double-Button-1>",
            lambda event: self.select_word(self.recent_box)
        )

        #2.9 Tạo danh sách từ đánh dấu
        ttk.Label(left, text="TỪ ĐÁNH DẤU").pack()

        self.favorite_box = tk.Listbox(
            left, width=25, height=5
        )
        self.favorite_box.pack(pady=5)

        self.favorite_box.bind(
            "<Double-Button-1>",
            lambda event: self.select_word(self.favorite_box)
        )

        #2.10. Tạo khu vực hiển thị nghĩa
        self.result=tk.Text(    #Tạo vùng hiển thị văn bản nhiều dòng 
            content,            #Đặt vùng văn bản trong khung nội dung
            font=("Arial",16),   #Font và kích thước chữ
            wrap="word",         #Tự động xuống dòng theo từ, tránh cắt đôi từ
            state="disabled"    #Không cho người dùng trực tiếp chỉnh sửa văn bản
        )
        self.result.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15
        )
        #Đặt khu vực hiển thị nghĩa bên cạnh khung danh sách và cho phép nó mở rộng theo kích thước cửa sổ
        #2.11.Tạo các nút chức năng và thanh trạng thái
        self.status_var = tk.StringVar()
        status_label = ttk.Label(
            self.root,
            textvariable=self.status_var,
            anchor="w",
            font=("Arial", 10)
        )
        status_label.pack(side="bottom", fill="x", padx=20, pady=(0, 8), before=content)
        self._update_status_summary()

        buttons = ttk.Frame(self.root)
        buttons.pack(side="bottom", fill="x",
                padx=20, pady=10, before=content)
        #Tạo 1 khung chứa các nút chứa năng bên dưới khu vực nội dung
        #Các nút đều có cấu trúc tương tự nhau
        ttk.Button(
            buttons,text="Quay lại",
            command=self.go_back
        ).pack(side="left",padx=5)

        '''command: quyết định phương thức nào sẽ được gọi khi nhấn nút
        self.go_back: Quay lại
        self.add_word: Thêm từ
        self.update_word: Sửa từ
        self.delete_word:xóa từ
        self.toggle_favorite: đánh dấu/ bỏ đánh giấu
        '''

     
        ttk.Button(
            buttons, text="Thêm từ",
            command=self.add_word
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons, text="Sửa từ", command=self.update_word
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons, text="Xóa từ",
            command=self.delete_word
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons, text="Đánh dấu / Bỏ đánh dấu",
            command=self.toggle_favorite
        ).pack(side="left", padx=5)

        self.entry.focus()
#Đưa con trỏ nhập văn bản vào ô tìm kiếm ngay khi bật, giúp gõ từ ngay

    def _active_backend(self):
        if self.sorted_array is not None and self.backend_var.get() == "Sorted Array":
            return self.sorted_array
        return self.bst

    def _update_status_summary(self, perf_note=""):
        total = self.bst.count()
        height = self.bst.height()
        min_entry = self.bst.find_min()
        max_entry = self.bst.find_max()
        bounds = ""
        if min_entry is not None and max_entry is not None:
            bounds = f" | Min: {min_entry.word} | Max: {max_entry.word}"
        base = f"Số từ: {total} | Chiều cao BST: {height}{bounds}"
        self.status_var.set(f"{base}   ||   {perf_note}" if perf_note else base)

    #3.Hàm display- Hiển thị nội dung
    def display(self, text):
    #Khai báo phương thức hiển thị văn bản.
        self.result.config(state="normal")
        #Mở khóa khu vực văn bản để chương trình chỉnh sửa.
        self.result.delete("1.0", tk.END)
        #Xóa toàn bộ nội dung cũ
        self.result.insert(tk.END, text)
        #Chèn nội dung mới.
        self.result.config(state="disabled")
        #Khóa lại để người dùng không tự chỉnh sửa.

    #4.Hàm search_word - Tra cứu từ
    #Đây là một trong những hàm quan trọng nhất vì nó kết nối giao diện,BST, danh sách liên kết và ngăn xếp

    #4.1.Khai báo phương thức
    def search_word(self, word=None, save_history=True):
        #self : Đối tượng giao diện đang sử dụng
        #Từ cần tra, mặc định chưa được truyền vào
        #save_history=True : Mặc định cho phép lưu từ đang xem vào ngăn xếp quay lại

        #4.2.Lấy từ người dùng nhập
        if word is None:
        #Kiểm tra có tù được truyền trực tiếp vào không
            word = self.search_var.get()
            #Lấy nội dung hiện tại của ô tìm kiếm

        word = word.strip().lower()
        #Xóa khoảng trắng đầu và cuối, chuyển thành chữ thường

        if not word:
        #Kiểm tra chuỗi có rỗng không
            return False
            #Kết thúc hàm và tra cứu không thành công

        #4.3.Tìm kiếm từ trong cấu trúc dữ liệu (và đối chiếu BST vs Sorted Array nếu có)
        t0 = time.perf_counter()
        bst_meaning = self.bst.search(word)
        bst_us = (time.perf_counter() - t0) * 1e6

        if self.sorted_array is not None:
            t1 = time.perf_counter()
            arr_meaning = self.sorted_array.search(word)
            arr_us = (time.perf_counter() - t1) * 1e6
            comps = self.sorted_array.comparisons
            meaning = arr_meaning if self.backend_var.get() == "Sorted Array" else bst_meaning
            self._update_status_summary(
                f"Đang dùng: {self.backend_var.get()} | BST: {bst_us:.1f} µs | "
                f"Binary Search: {arr_us:.1f} µs ({comps} so sánh)"
            )
        else:
            meaning = bst_meaning
            self._update_status_summary(f"BST: {bst_us:.1f} µs")

        #Gọi phương thức tìm kiếm trên cây BST, lưu nghĩa tìm đc vào biến meaning
        if meaning is None:
            self.display("Không tìm thấy từ: " + word)
            return False

        #4.4. Lưu từ đang xem vào ngăn xếp
        if save_history:
        #Kiểm tra có cho phép lưu vào ngăn xếp không
            if self.current_word is not None:
            #kiểm tra đã có từ đang xxem hay chưa
                if self.current_word != word:
                #Kiểm tra từ đang xem có khác từ mới không
                    self.back_stack.push(self.current_word)
                    #Đưa từ đang xem vào ngăn xếp
        #4.5.Cập nhật từ đang xem
        self.current_word = word #Gán từ vừa tra thành từ hiện tại
        self.search_var.set(word)#Cập nhật nội dung trong ô tìm kiếm
        #get() dùng để lấy giá trị còn set() dùng để thay dổi giá trị

        self.display(
            meaning.word.upper()
            + "\n\nNghĩa: " + meaning.meaning
            + "\nLoại từ: " + meaning.part_of_speech
            + "\nVí dụ: " + meaning.example
        )
        '''
        word.upper():      Chuyền từ tiếng Anh thành chữ in hoa
        +                  Nối các chuỗi với nhau
        "\n\n"             Xuống dòng hai lần
        str(meaning)       Chuyển nghĩa của từ thành chuỗi
        self.display()     Hiển thị nội dung lên giao diện
        '''
        #4.6.Cập nhật lịch sử tra cứu
        self.recent.add(word)
        #thêm từ vừa tra vào danh sách liên kết RecentList
        self.update_recent()
        #Cập nhật danh sách lịch sử trên giao diện
        return True
    #5. Hàm show_suggestions – Gợi ý từ theo tiền tố
    def show_suggestions(self, *args):
        #*args cho phép phương thức nhận nhiều đối số vị trí
        prefix = self.search_var.get().strip().lower()
        #Lấy nội dung ô tìm kiếm, xóa khoảng trắng và chuyển thành chữ thường. prefix nghĩa là tiền tố.
        self.suggestions.delete(0,tk.END)
        #Xóa toàn bộ danh sách gợi ý cũ, từ vị trí 0 đến vị trí cuối

        if not prefix:
        #Kiểm tra ô nhập có rỗng không
            return
        words = self._active_backend().search_prefix(prefix, limit=20)

        for entry in words:
            word_text = entry.word if hasattr(entry, "word") else str(entry)
            self.suggestions.insert(tk.END, word_text)
    #6.Hàm update_recent- Cập nhật danh sách tra gần đây
    def update_recent(self):

        self.recent_box.delete(0, tk.END)

        for word in self.recent.items():
            self.recent_box.insert(tk.END, word)
 # 7. Chọn từ trong danh sách
    def select_word(self, listbox):

        selected = listbox.curselection()

        if selected:
            word = listbox.get(selected[0])
            self.search_word(word)

    # 8. Quay lại từ trước đó
    def go_back(self):

        word = self.back_stack.pop()

        while word is not None:
            if self.search_word(word, save_history=False):
                return

            word = self.back_stack.pop()

        messagebox.showinfo(
            "Thông báo", "Không còn từ để quay lại!"
        )

    # 9. Nhập thông tin của một từ
    def input_meaning(self):

        meaning = simpledialog.askstring(
            "Nghĩa", "Nhập nghĩa tiếng Việt:"
        )
        if not meaning or not meaning.strip():
            return None

        word_type = simpledialog.askstring(
            "Loại từ", "Nhập loại từ:"
        )
        example = simpledialog.askstring(
            "Ví dụ", "Nhập câu ví dụ:"
        )

        return meaning.strip(), (word_type or "").strip(), (example or "").strip()
            

    # 10. Thêm từ mới
    def add_word(self):

        word = simpledialog.askstring(
            "Thêm từ", "Nhập từ tiếng Anh:"
        )

        if not word or not word.strip():
            return

        word = word.strip().lower()

        if self.bst.search(word) is not None:
            messagebox.showwarning(
                "Thông báo", "Từ đã tồn tại!"
            )
            return

        meaning = self.input_meaning()

        if meaning is not None:
            self.bst.insert(word, *meaning)
            if self.sorted_array is not None:
                entry = self.bst.search(word)
                self.sorted_array.insert(word, entry)
            self.search_word(word)

    # 11. Sửa nghĩa của từ
    def update_word(self):

        if self.current_word is None:
            messagebox.showinfo("Thông báo", "Vui lòng tra một từ trước khi sửa!")
            return

        meaning = self.input_meaning()

        if meaning is not None:
            self.bst.update(self.current_word, *meaning)
            if self.sorted_array is not None:
                entry = self.bst.search(self.current_word)
                self.sorted_array.update(self.current_word, entry)
            self.search_word(
                self.current_word, save_history=False
            )

    # 12. Xóa từ
    def delete_word(self):

        if self.current_word is None:
            messagebox.showinfo("Thông báo", "Vui lòng tra một từ trước khi xóa!")
            return

        confirm = messagebox.askyesno(
            "Xác nhận",
            "Bạn có muốn xóa từ này không?"
        )

        if confirm:
            word = self.current_word
            self.bst.delete(word)
            if self.sorted_array is not None:
                self.sorted_array.delete(word)

            if word in self.favorites:
                self.favorites.remove(word)
                self.update_favorites()

            self.current_word = None
            self.search_var.set("")
            self._update_status_summary(f"Đã xóa từ: {word}")
            self.display("Đã xóa từ: " + word)

    # 13. Đánh dấu hoặc bỏ đánh dấu
    def toggle_favorite(self):

        if self.current_word is None:
            messagebox.showinfo("Thông báo", "Vui lòng tra một từ trước khi đánh dấu!")
            return

        if self.current_word in self.favorites:
            self.favorites.remove(self.current_word)
        else:
            self.favorites.append(self.current_word)

        self.update_favorites()

    # 14. Cập nhật danh sách từ đánh dấu
    def update_favorites(self):

        self.favorite_box.delete(0, tk.END)

        for word in self.favorites:
            self.favorite_box.insert(tk.END, word)


# 15. Hàm để main.py khởi chạy giao diện
def run_gui(bst, sorted_array=None):

    root = tk.Tk()
    DictionaryGUI(root, bst, sorted_array=sorted_array)
    root.mainloop()
