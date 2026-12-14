# Node dùng cho danh sách liên kết và ngăn xếp
'''

1: Tổng quan cấu trúc chương trình:

Code được chia thành 3 lớp (class)
Node(nút dữ liệu): Lưu một từ và liên kết đến nút tiếp theo
RecentList(danh sách liên kết đơn): Lưu tối đa k từ tra gần đây, không trùng lặp
BackStack"( Ngăn xếp ): Phục vụ chức năng quay lại

2.Class Node- nút dữ liệu

'''
class Node:
#Khai báo lớp có tên Node
    def __init__(self, word):
    #Hàm khởi tạo, tự động chạy khi tạo một đối tượng Node
        self.word = word
        #Lưu từ được truyền vào trong đối tượng
        self.next = None
        #Ban đầu nút chưa liên kết với nút nào khác
'''
Trong đó:
self: đại diện cho đối tượng đang được sử dụng
__init__:phương thức khởi tạo đối tượng
None: biểu thị không có giá trị hoặc không có tham chiếu lên đối tượng nào
Ví dụ:
a= Node('apple')
b= Node('banana')
a.next = b
Hiểu đơn giản mỗi node là một chiếc hộp chứa một từ và một liên kết chỉ đến chiếc hộp tiếp theo

3.Class RecentList - Danh sách liên kết lưu lịch sử
'''
#3.1 Hàm khởi tạo
class RecentList:
#Khai báo lớp danh sách lịch sử
    def __init__(self,k):
        #Khởi tạo danh sách với sức chứa tối đa k từ
        if k<0:
        #kiểm tra k có âm không
            raise ValueError(" k phải không âm ")
            #Phát sinh lỗi nếu k không hợp lệ
        self.k=k
        #lưu số lượng từ tối đa được phép chứa
        self.head= None
        #Nút đầu danh sách, ban đầu chưa có nút nào
        self.size=0
        #Số lượng nút hiện tại bằng 0
    '''
    Ví dụ:
    recent = RecentList(3)
    có nghĩa là tạo danh sách lưu tối đa 3 từ gần đây

    3.2. Hàm add- Thêm từ vào lịch sử

    Đây là phần quan trọng nhất của class RecentList

    '''

#Bước 1: Chuẩn hóa từ nhập vào

    def add(self,word):
    #Khai báo phương thức thêm 1 từ
        word = word.strip().lower()
        #Xóa khoảng trắng đầu và cuối từ
        #Chuyển toàn bộ chữ cái thành chữ thường
        if not word or self.k==0:
        #kiểm tra chuỗi có rỗng không
        #Hoặc danh sách không được phép chứa từ nào
            return

#Bước 2: Khởi tạo biến để duyệt danh sách

        current = self.head
        #current: nút đang được xét, bắt đầu từ đầu danh sách
        previous = None
        #previous: nút đứng ngay trước nút đang xét

#Bước 3: Tìm và xóa từ cũ nếu bị trùng

        while current is not None:
        #Duyệt danh sách khi nút hiện tại vẫn tồn tại
            if current.word == word:
            #Kiểm tra từ đang xét có trùng từ vừa nhập không
                if previous is None:
                #kiểm tra nút bị trùng có nằm ngay đầu danh sách không
                    self.head = current.next
                #Nếu nằm đầu, chuyển head sang nút tiếp theo
                else:
                    previous.next = current.next
                    #nối nút phía trước với nút phía sau, bỏ qua nút bị trùng
                self.size -=1
                #giảm số lượng nút đi 1
                break
            previous=current
            #ghi nhận nút hiện tại là nút đứng trước
            current = current.next
            #di chuyển sang nút tiếp theo
#Mục đích của đoạn này là đảm bảo lịch sử không trùng lặp. Từ vừa tra sẽ được thêm lại vào đầu danh sách tiếp theo

#Bước 4: Thêm từ mới vào đầu danh sách

        new_node = Node(word)
        #Tạo một nút mới chứa từ vừa tra
        new_node.next = self.head
        #Cho nút mới liên kết đến đầu nút cũ
        self.head = new_node
        #Đặt nút mới làm đầu danh sách
        self.size +=1
        #Tăng số lượng nút lên 1
        #Vì từ mới nhất luôn nằm ở đầu nên lịch sử được sắp xếp theo thứ tự từ mới nhất đến cũ nnhất

    #Bước 5: Xóa từ cuối nếu vượt quá giới hạn k
        if self.size> self.k:
        #Kiểm tra danh sách có vượt quá sức chịu đựng không
            current = self.head
            #Bắt đầy duyệt từ đầu danh sách
            while current.next.next is not None:
            #Duyệt cho đến khi dừng ở nút áp chót
                current=current.next
                #Di chuyển sang nút tiếp theo

            current.next=None
            #Ngắt liên kết đến nút cuối cùng
            self.size -=1
            #Giảm số lượng nút đi 1

    #dùng current.next.next vì t cần dừng ở nút áp chút để có thể ngắt liên kết tới nút cuối


#3.3. Hàm items- Lấy toàn bộ lịch sử

    def items(self):
    #Khai báo phương thức lấy lịch sử
        result =[]
        #Tạo ra một list Python rỗng
        current = self.head
        #Bắt đầu từ núi đầu tiên

        while current is not None:
        #Duyệt qua toàn bộ danh sách liên kết
            result.append(current.word)
            #Thêm từ của nút hiện tại vào list kết quả
            current=current.next
            #Chuyển sang nút tiếp theo
        return result
        #Trả về danh sách các từ

'''
4. Class BackStack - Ngăn xếp quay lại
Ngăn xếp hoạt động theo nguyên tắc LIFO (last in, first out) vào sau ra trước
'''

#4.1. Hàm khởi tạo

class BackStack:
#Khai báo lớp ngăn xếp
    def __init__(self):
    #Hàm khởi tạo ngăn xếp
        self.top= None
        #Đỉnh ngăn xếp ban đầu rỗng

#top trong ngăn xếp tương tự như head trong danh sách liên kết

#4.2.Hàm push - Thêm từ vào ngăn xếp

    def push(self,word):
    #Khai báo phương thức thêm từ vào ngăn xếp
        new_node = Node(word)
        #Tạo nút mới chứa từ
        new_node.next = self.top
        #Liên kết nút mới với đỉnh cũ
        self.top = new_node
    #Đặt nút mới làm đỉnh ngăn xếp

    '''
    Ví dụ:
    back = BackStack()
    back.push ('apple')
    back.push('banana')
    back.push('cat')

    Từ cat được thêm sau cùng nên nằm trên đình ngăn xếp
    '''

# 4.3.Hàm pop- Lấy và xóa từ trên đỉnh

    def pop(self):
    #Khai báo phương thức lấy và xóa phần tử trên đỉnh
        if self.top is None:
        #Kiểm tra ngăn xếp có rỗng không
            return None
            #Nếu rỗng thì trả về None
    
        word=self.top.word
        #Lưu từ trên đỉnh vào biến word
        self.top = self.top.next
        #Chuyển đỉnh xuống nút tiếp theo

        return word
        #Trả về từ vừa lấy ra
'''
Ví dụ:
print(back.pop())
'''