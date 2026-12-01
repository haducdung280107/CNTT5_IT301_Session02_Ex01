# Phân tích lỗi: tra cứu đơn hàng theo mã
# 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét
    # Danh sách today có len(orders) = 4, nên len(orders) - 1 = 3.
    # Điều kiện i < 3 cho biến i chạy qua các giá trị: 0, 1, 2.
    # Đơn không bao giờ được xét: Đơn ở chỉ số 3 vì khi i tăng lên 3 thì điều kiện 3 < 3 là False và vòng lặp thoát sớm.
# 2. Lượt giá trị của `i` không còn thay đổi; lý do vòng lặp không bao giờ dừng
    # Từ lượt 2 trở đi
    # Khi i = 1, phần tử week[1] có trạng thái "Đã hủy". Lệnh continue nhảy về đầu vòng lặp và while i < len(orders) - 1 mà
    # bỏ qua i += 1. Biến điều khiển i không tiến tới điều kiện dừng nên vòng lặp chạy mãi
# 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp
    # Dòng lệnh làm vòng lặp bỏ qua i += 1 là continue khi orders[i]["status"] == "Đã hủy".
    # Thân vòng lặp đúng là :
def find_order(orders, code):
    i = 0
    checked = 0
    while i < len(orders):
        current = orders[i]
        i += 1
        checked += 1
        if current["status"] == "Đã hủy":
            continue
        if current["code"] == code:
            return i - 1, checked
# 4. Đơn đã hủy có được cộng vào checked không
    # Không. Vì mã cũ, checked += 1 nằm sau khối if orders[i]["status"] == "Đã hủy": continue
# 5. Tra mã DH0902 phải trả về gì
    # Tra DH0902 phải trả về (None, 3)
    # Không được trả về vị trí 1 vì đơn có trạng thái "Đã hủy" được coi như không tồn tại trong kết quả tra cứu (None)
# 6.Số đơn đã xét trong trường hợp tốt nhất và xấu nhất
    # Trường hợp tốt nhất: 1 đơn
    # Trường hợp xấu nhất xảy ra khi nào: Khi mã cần tìm nằm ở đơn cuối cùng
# 7.Ba bộ dữ liệu thử
    # Mã có 
        # Dữ Liệu: orders = today, code = "DH1004"
        # Kết quả mong đợi: (3, 4)
        # Kết quả sau sửa: (3, 4)
    # Mã không có
        # Dữ Liệu: orders = today, code = "DH9999"
        # Kết quả mong đợi: (None, 4) hoặc (None, 3)
        # Kết quả sau sửa: (None, 4) hoặc (None, 3)
    # Danh sách rỗng
        # Dữ Liệu: orders = [], code = "DH1001"
        # Kết quả mong đợi: (None, 0)
        # Kết quả sau sửa: (None, 0)
# Sửa lỗi đơn hàng
def find_order(orders, code):
    # Trả về (vị trí của đơn có mã code, số đơn đã xét).
    # Đơn "Đã hủy" coi như không có. Không tìm thấy thì trả về (None, số đơn đã xét).
    i = 0
    checked = 0
    while i < len(orders):
        order = orders[i]
        i += 1
        checked += 1
        if order["status"] == "Đã hủy":
            continue
        if order["code"] == code:
            return i - 1, checked
    return None, checked


today = [
    {"code": "DH1001", "status": "Đang giao"},
    {"code": "DH1002", "status": "Đã giao"},
    {"code": "DH1003", "status": "Chờ lấy hàng"},
    {"code": "DH1004", "status": "Đang giao"},
]
print("Tra DH1002:", find_order(today, "DH1002"))
print("Tra DH1004:", find_order(today, "DH1004"))
print("Tra DH9999:", find_order(today, "DH9999"))
print("Danh sách rỗng:", find_order([], "DH1001"))

week = [
    {"code": "DH0901", "status": "Đã giao"},
    {"code": "DH0902", "status": "Đã hủy"},
    {"code": "DH0903", "status": "Đang giao"},
]
print("Tra DH0903:", find_order(week, "DH0903"))
print("Tra DH0902:", find_order(week, "DH0902"))