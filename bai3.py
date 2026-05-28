
# Câu 3: Nâng cao - Xác thực lệnh xuất kho (3 điểm)

inventory = 100
while True:
    quantity_export = int(input("Nhập số lượng hàng muốn xuất: "))
    if(quantity_export < 0):
        print( "Không được nhập số âm, vui lòng nhập lại!")
        continue
    if(quantity_export > inventory):
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    
    inventory -= quantity_export
    print("=> Xuất kho thành công!")
    print(f"Tồn kho còn lại: {inventory}")
    break
