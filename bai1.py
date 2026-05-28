
# Câu 1: Khởi động - Phân loại tình trạng hàng hóa (3 điểm)
stock = int(input("Nhập số lượng tồn kho của mặt hằng đó: "))
if(stock >= 50):
    print("Tình trạng: Hàng đầy kho")
elif(stock >= 10):
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

