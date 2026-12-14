
# Mức phạt khi trả thiết bị trễ
# MSSV: 25S1020015, chữ số cuối là 5
MUC_PHAT = 1000 * (5 + 1)


# Danh sách thiết bị trong phòng Lab
thiet_bi = [
    {
        "ma": "TB01",
        "ten": "Máy chiếu",
        "nguoi_muon": None,
        "so_ngay": 0
    },
    {
        "ma": "TB02",
        "ten": "Arduino Kit",
        "nguoi_muon": None,
        "so_ngay": 0
    },
    {
        "ma": "TB03",
        "ten": "Webcam",
        "nguoi_muon": None,
        "so_ngay": 0
    }
]


# 1. MƯỢN THIẾT BỊ
def muon_thiet_bi(ma_tb, ma_sv, so_ngay):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Kiểm tra thiết bị đã có người mượn chưa
            if tb["nguoi_muon"] is not None:
                return False

            # Lưu mã sinh viên của người mượn thiết bị
            tb["nguoi_muon"] = ma_sv

            # Lưu số ngày mượn thiết bị
            tb["so_ngay"] = so_ngay

            return True

    # Không tìm thấy thiết bị
    return False


# 2. XEM THIẾT BỊ ĐANG MƯỢN
def xem_dang_muon():
    dem = 0

    for tb in thiet_bi:
        if tb["nguoi_muon"] is not None:
            print("Mã thiết bị:", tb["ma"])
            print("Tên thiết bị:", tb["ten"])
            print("Người mượn:", tb["nguoi_muon"])
            print("Số ngày mượn:", tb["so_ngay"])
            print("----------------------")

            dem += 1

    if dem == 0:
        print("Hiện không có thiết bị nào đang được mượn.")

    print("Số lượng:", dem)
    return dem


# 3. TRẢ THIẾT BỊ
def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            # Kiểm tra thiết bị có đang được mượn không
            if tb["nguoi_muon"] is None:
                return -1

            # Tính số ngày trả trễ
            so_ngay_tre = so_ngay_giu - tb["so_ngay"]

            # Tính tiền phạt
            if so_ngay_tre > 0:
                tien_phat = so_ngay_tre * MUC_PHAT
            else:
                tien_phat = 0

            # Xóa thông tin người mượn sau khi trả thiết bị
            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            return tien_phat

    # Không tìm thấy thiết bị
    return -1


# CHẠY THỬ CHƯƠNG TRÌNH
if __name__ == "__main__":
    print("QUẢN LÝ THIẾT BỊ PHÒNG LAB")

    print("\n1. MƯỢN THIẾT BỊ")
    print(muon_thiet_bi("TB01", "25S1020015", 3))

    print("\n2. XEM THIẾT BỊ ĐANG MƯỢN")
    xem_dang_muon()

    print("\n3. TRẢ THIẾT BỊ")
    print(tra_thiet_bi("TB01", 3))

    print("\n4. KIỂM TRA SAU KHI TRẢ")
    xem_dang_muon()
