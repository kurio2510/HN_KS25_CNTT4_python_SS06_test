correct_password = 123456
guesses = 0
while guesses < 3:
    password_input = input('nhập mật khẩu để đăng nhập: ')

    if password_input == correct_password:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        guesses += 1

if guesses == 3:
    print("Tài khoản đã bị khóa!")
