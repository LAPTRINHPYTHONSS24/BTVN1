class CoffeeOrder:
    # Class Attribute
    __vat_rate = 0.10  

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Private attribute

    # Getter sử dụng @property
    @property
    def total_amount(self):
        return self.__total_amount

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * self.__vat_rate)

    # Class Method để đồng bộ thuế
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.__vat_rate = new_rate

    # Getter cho vat_rate để kiểm tra (tùy chọn)
    @property
    def vat_rate(self):
        return self.__vat_rate

# --- KIỂM CHỨNG ---
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

# Thử gán đè sẽ không còn tác dụng (hoặc tạo ra thuộc tính mới tách biệt)
order_table1.total_amount = 0 
# Lưu ý: Nếu muốn bảo vệ tuyệt đối, bạn chỉ để getter @property, không để setter.

# Cập nhật thuế qua Class Method
CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill():.0f} VNĐ")
print(f"Thuế VAT Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT Bàn 2: {order_table2.vat_rate}")