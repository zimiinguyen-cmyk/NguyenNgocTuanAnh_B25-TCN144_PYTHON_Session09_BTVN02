# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# express_orders[1] = "GE102-UPDATED" sai là vì chèn "GE100-FAST" lên đầu thì phải lùi về sau phải thành express_orders[2] = "GE102-UPDATED"
# express_orders.pop(3) sai vì vị trí đã đc đổi dữ liệu nên dùng express_orders.remove("GE103-CANCEL")
# current_order = express_orders.pop() sai vì chưa nhập vị trí phải thêm vị trí: pop(0)