total_amount = 0
valid_product = 0 
while True:
    insert_amount = int(input('nhập số lượng của từng thùng: '))

    if insert_amount < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif insert_amount > 0:
        print("Số lượng hợp lệ")
        valid_product += 1
        total_amount += insert_amount
    elif insert_amount == 0:
        print("Đã kiểm đếm xong và kết thúc quá trình nhập")
        break

print('Tổng số thùng hàng hợp lệ đã đếm', valid_product)
print('Tổng số lượng sản phẩm thu được', total_amount)