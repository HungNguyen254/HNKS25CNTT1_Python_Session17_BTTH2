product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
 ]
def display_product():
    print('--- DANH SÁCH TEM NHÃN ---')
    for i in product_list:
        i = i.split('-')
        print(f'Mã:{i[0]} | Tên:{i[1]} | Giá: {int(i[2]):,} | Rating: {str(i[3])}* ')
def sort_product():
    product_list.sort(key=lambda x:(-float(x.split('-')[3]),
                                        int(x.split('-')[2])))
def functool():
    total = 0
    for i in product_list:
        i = i.split('-')
        total += int(i[2])
    print(f'Tổng giá trị các mặt hàng hiện tại là:{total:,}',)
    return total
def main():
    while True:
        print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
""")
        choice = input('Nhap lua chon cua ban: ')
        match choice:
            case '1':
                display_product()
            case '2':
                sort_product()
                display_product()
            case '3':
                functool()
            case '4':
                break
main()
