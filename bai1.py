
# câu 1 : 
'''
ban đầu 
["GE001", "GE002", "GE003-CANCEL", "GE004"]
sau khi chạy câu lệnh : delivery_orders.insert(0, "GE000")
sẽ trèn "GE000" lên đầu danh sách 

'''
# câu 2 : 
'''
Sau khi chèn "GE000" vào đầu danh sách, vị trí các phần tử đã thay đổi.
vì thế : 
delivery_orders[1] = "GE002-UPDATED" bị sai vị trí đang cập nhật vị trí của "GE001"

'''
# câu 3 : 
'''
Sau khi chèn "GE000" vào đầu danh sách thì vị trí của "GE002" nằm ở vị trí thứ 2 
'''
# câu 4 : 
'''
Vì remove() xóa phần tử theo giá trị, không phải theo vị trí.
-> remove() xóa phần tử theo giá trị.
Muốn xóa đơn hàng "GE003-CANCEL" cần viết: -> delivery_orders.remove("GE003-CANCEL")
Phương thức pop() có tác dụng gì? -> Xóa phần tử khỏi danh sách
                                    Đồng thời trả về phần tử vừa bị xóa

Vì sao chương trình báo lỗi khi in biến transferred_order? -> vì biến này chưa được khai báo 
Muốn lưu lại đơn hàng vừa lấy ra bằng pop() cần viết:transferred_order = delivery_orders.pop()
'''
# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Cập nhật mã đơn hàng GE002
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng để bàn giao
transferred_order = delivery_orders.pop()

# Hiển thị kết quả
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)