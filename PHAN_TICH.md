# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng             | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                            | Thông báo trong các bẫy                                                |
| --------------------- | ------------------- | --------------------------------------------------- | ---------------------------------------------------------------------- |
| 1.xem lịch sử và điểm | không cần           | mỗi hóa đơn 1 dòng có stt rồi điểm:<p>, hạng:<hạng> | list rỗng: in ra chưa có hóa đơn nào                                   |
| 2.thêm hóa đơn        | int                 | thêm hóa đơn vào cuối danh sách                     | lỗi số tiền nằm ngoài 1000 -> 5000000 hoặc không phải số nguyên        |
| 3. đếm hóa đơn lớn    | int                 | in ra số hóa đơn có giá trị lớn hoặc bằng đầu vào   | ngưỡng không phải số nguyên dương: Lỗi: Ngưỡng phải là số nguyên dương |
| 4.hóa đơn lớn nhất    | không cần nhập      | in ra hóa đơn có giá trị lớn nhất                   | list rỗng: in ra chưa có hóa đơn nào                                   |
| 5.thoát               | str                 | thực hiện các chức năng                             | lựa chọn không hợp lệ, nhập từ 1-5                                     |
## 2. Luồng chương trình
hiển thị menu gồm 5 chức năng
nếu chọn từ 1->5 thì thực hiện các chức năng theo chương trình
nếu chọn ngoài 1->5 thì in lỗi và yêu cầu chọn lại

chọn chức năng 1:
                + duyệt danh sách để in lịch sử và tính tổng tiền
                + xác định hạng thẻ 
chọn chức năng 2:
                + nhập số tiền. hợp lệ thì thêm vào cuối danh sách
                + nếu không hợp lệ thì in lỗi số tiền nằm ngoài yêu cầu
chọn chức năng 3: 
                +nhập số ngưỡng. hợp lệ thì in ra số các hóa đơn có số tiền lơn hơn hoặc bằng với ngưỡng
                + nếu không hợp lệ thì báo lỗi
chọn chức năng 4:
                + duyệt danh sách và in ra hóa đơn lớn nhất
                + nếu danh sách chưa có hóa đơn nào thì tin ra lỗi list rỗng
## 3. Ba hàm đệ quy

| Hàm          | Trường hợp cơ sở                                                | Bước đệ quy | Vì sao dừng |
| ------------ | --------------------------------------------------------------- | ----------- | ----------- |
| total_points | danh sách rỗng trả về 0                                         |             |  mỗi lần gọi thì            |
| count_big    | danh sách rỗng trả về 0                                         |             |             |
| largest      | danh sách rỗng trả về None nếu có 1 phần tử thì trả về chính nó |             |             |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

## 4. Hội viên có 5.000 hóa đơn