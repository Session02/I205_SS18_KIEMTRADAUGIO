def show_inventory(inventories):
    if len(inventories) == 0:
        print ("Kho hàng hiện đang trống!")
    else:
        print ("--- DANH SÁCH HÀNG TỒN KHO ---")
        print ("ID         | Tên hàng hóa       | Số lượng tồn kho ")
        print ("---------------------------------------------------")
        for value in inventories:
            print (f"{value.get('id'):<10} | {value.get('name'):<18} | {value.get('quantity'):<10}")
            print ("---------------------------------------------------")
            
def check_space (prompt):
    while True:
        value = input (prompt).strip()
        if len(value) == 0:
            print ("Dữ liệu đầu vào không được để trống!")
        else:
            return value

def change_into_int(prompt):
    while True:
        try:
            value = int(check_space(prompt))
            if value > 0:
                return value
            else:
                print ("Dữ liệu đầu vào phải lớn hơn 0!")
        except ValueError:
            print ("Dữ liệu đầu vào không hợp lệ!")


def add_item(inventories):
    print ("--- NHẬP HÀNG HÓA MỚI ---")
    list_id = [value.get("id") for value in inventories]
    while True:
        id_input = check_space ("Nhập mã hàng hóa (ID): ")
        if id_input.strip().upper() in list_id:
            print ("ID đã tồn tại, hãy nhập lại.")
        else:
            break
    name_input = check_space("Nhập tên hàng hóa: ")
    quantity_input = change_into_int("Nhập số lượng tồn kho: ")
    new_inventory = {
        'id': id_input.strip().upper(),
        'name': name_input.strip().capitalize(),
        'quantity': quantity_input
    }
    inventories.append(new_inventory)
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(inventories):
    if len(inventories) == 0:
        print ("Kho hàng hiện đang trống!")
    else:
        flag = False
        print ("--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
        id_update = check_space("Nhập mã hàng hóa cần sửa: ")
        for value in inventories:
            if id_update.strip().upper() == value.get('id'):
                flag = True
                print (f"Tìm thấy hàng hóa: {value.get('name')} (Số lượng hiện tại: {value.get('quantity')})")
                value['quantity'] = change_into_int("Nhập số lượng mới: ")
                print ("Cập nhật số lượng thành công!")
                break
        if flag == False:
            print (f"Không tìm thấy hàng hóa có mã [{id_update.strip().upper()}]")

            
def main():
    inventory = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]
    while True:
        print ("""
        === QUẢN LÝ KHO HÀNG ===
        1. Xem danh sách hàng tồn kho
        2. Nhập thêm hàng mới
        3. Cập nhật số lượng tồn kho theo ID
        4. Thoát""")
        choice = input("Nhập lựa chọn: ")
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print ("Cảm ơn bạn đã sử dụng phần mềm!")
                print ("[Chương trình kết thúc]")
                break
            case _:
                print ("Lựa chọn không hợp lệ!")
main()