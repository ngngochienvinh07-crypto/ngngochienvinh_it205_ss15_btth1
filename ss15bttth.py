inventory_stock = 100
total_revenue = 0.0

# case 1
def add_stock(amount):  
    global inventory_stock

    print('--- NHẬP HÀNG ---')
    input_product = int(input("Nhập số lượng sản phẩm muốn thêm: "))
    print(f'Đã nhập thành công {input_product} sản phẩm.')

    inventory_stock += input_product
    print(f'Tồn kho hiện tại: {inventory_stock}')
    return

# case 2
def process_sale(quantity):
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

    print("\n--- BÁN HÀNG ---")
    quantity = input("Nhập số lượng mua: ")
    price = input("Nhập đơn giá ($): ")
    
    if not quantity.isdigit() or not price.isdigit():
        print("Vui lòng nhập đúng định dạng số.")
    elif int(quantity) <= 0 or int(price) <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
    else:
        quantity = int(quantity)
        price = int(price)

        if process_sale(quantity):
            final_total = calculate_final_price(quantity, price)
            inventory_stock -= quantity
            total_revenue += final_total
            print("Đã bán thành công!")

# case 3
def print_report():
    print('--- BÁO CÁO KINH DOANH ---')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phầm')
    print(f'Tổng doanh thu: ${total_revenue}')

def main():
    while True:
        choice = input('''
    ========== TECHSTORE MANAGEMENT SYSTEM ==========
    1. Nhập thêm hàng vào kho
    2. Bán hàng (Tính toán hóa đơn)
    3. Xem báo cáo tổng quan
    4. Thoát chương trình
    =================================================
    Chọn chức năng (1-4): ''')
        
        match choice:
            case '1':
                add_stock(inventory_stock)
            case '2':
                process_sale(total_revenue)
            case '3':
                print_report()
            case '4':
                print('Thoát chương trình.')
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()