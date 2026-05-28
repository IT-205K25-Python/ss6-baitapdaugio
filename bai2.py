
# Câu 2: Vận dụng - Thống kê hàng lỗi thu hồi (4 điểm)
total_error_items = 0
while True:
    quantity_error_items = int(input("Nhập vào số lượng hàng bị lỗi: "))
    if(quantity_error_items == -1):
        print(f"Tổng số hàng lỗi thu hồi trong ngày là (-1: Để hoàn tất thống kê, các số khác để nhập số lượng lỗi): {total_error_items}")
        break
    else:
        total_error_items += quantity_error_items




