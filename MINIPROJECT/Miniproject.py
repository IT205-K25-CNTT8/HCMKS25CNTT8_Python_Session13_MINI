car_list = []
while True :
    print("=======================================================")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("=======================================================")
    print("1. Thêm mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Xoá xe khỏi bãi(Khi xe ra)")
    print("4. Thoát chương trình")
    print("=======================================================")

    choice = input("Mời người dùng nhập từ 1 đến 4: ")
    if ValueError in choice(1, 4) :
        print("Vui lòng nhập số từ 1 đến 4")
        continue
    elif not choice  == '' :
        print("đề nghị người dùng không được để trống")
        continue
    
    if choice == '4' :
        print("Thoát chương trình")
        break
    elif choice == '1' :
        for car_list in range(1, 5):
            car_list = input("Mời bạn nhập vào thông tin xe: ")









