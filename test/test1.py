total = ()
price = int(input('nhập vào giá của sản phẩm: '))
amount = int(input('nhập vào số lượng sản phẩm: '))

total = price * amount

if total >= 1000000:
    total = total * 0.9

print('số tiền phải trả là: ', total)
