
blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display_inventory(inventory):
    if not inventory:
        print("\nKho máu hiện chưa có túi máu nào.")
        return
    
    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<7} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | {'Ngày Hết Hạn'}")
    print("-" * 62)
    
    total_volume = 0
    for item in inventory:
        parts = item.split("-")
        bag_id = parts[0]
        donor = parts[1]
        blood_type = parts[2]
        volume = int(parts[3])
        expiry = parts[4]
        
        total_volume += volume
        print(f"{bag_id:<7} | {donor:<16} | {blood_type:<8} | {volume:<3} ml   | {expiry}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    for item in inventory:
        if item.split("-")[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip().title()
    if not donor:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()
    
    volume_str = input("Nhập thể tích (ml): ").strip()
    if not volume_str.isdigit() or int(volume_str) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return
    volume = int(volume_str)

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = f"{bag_id}-{donor}-{blood_type}-{volume}-{expiry}"
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")

def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    found_index = -1
    for i in range(len(inventory)):
        if inventory[i].split("-")[0] == bag_id:
            found_index = i
            break

    if found_index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    
    parts = inventory[found_index].split("-")
    parts[4] = new_expiry
    inventory[found_index] = "-".join(parts)
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")

def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    found_item = None
    for item in inventory:
        if item.split("-")[0] == bag_id:
            found_item = item
            break

    if found_item:
        inventory.remove(found_item)
        print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
    else:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()