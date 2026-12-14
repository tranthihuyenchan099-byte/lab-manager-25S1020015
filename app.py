
# Mức phạt khi trả thiết bị trễ
# MSSV: 25S1020015
MUC_PHAT = 1000 * (5 + 1)
<<<<<<< HEAD

=======
>>>>>>> origin/main

# Danh sách thiết bị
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
            if tb["nguoi_muon"] is not None:
                return False

            tb["nguoi_muon"] = ma_sv
            tb["so_ngay"] = so_ngay

            return True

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

<<<<<<< HEAD
    print("Tổng số thiết bị đang được mượn:", dem)
=======
    print("Số lượng:", dem)
>>>>>>> origin/main
    return dem


# 3. TRẢ THIẾT BỊ
def tra_thiet_bi(ma_tb, so_ngay_giu):
    for tb in thiet_bi:
        if tb["ma"] == ma_tb:

            if tb["nguoi_muon"] is None:
                return -1

<<<<<<< HEAD
            so_ngay_tre = max(0, so_ngay_giu - tb["so_ngay"])
=======
            so_ngay_tre = so_ngay_giu - tb["so_ngay"]
>>>>>>> origin/main

            tien_phat = so_ngay_tre * MUC_PHAT

            print("Số ngày trả trễ:", so_ngay_tre)
            print("Mức phạt mỗi ngày:", MUC_PHAT)

            tb["nguoi_muon"] = None
            tb["so_ngay"] = 0

            return tien_phat

    return -1


# CHẠY THỬ CHƯƠNG TRÌNH
if __name__ == "__main__":
    print("QUẢN LÝ THIẾT BỊ PHÒNG LAB")

    print("\n1. MƯỢN THIẾT BỊ")
    print(muon_thiet_bi("TB01", "25S1020015", 3))

    print("\n2. XEM THIẾT BỊ ĐANG MƯỢN")
    print("Tổng số thiết bị đang được mượn:", dem)

    print("\n3. TRẢ THIẾT BỊ")
<<<<<<< HEAD
    tien_phat = tra_thiet_bi("TB01", 5)
    print("Tiền phạt:", tien_phat)
=======
    print(tra_thiet_bi("TB01", 3))
>>>>>>> origin/main

    print("\n4. KIỂM TRA SAU KHI TRẢ")
    xem_dang_muon()
