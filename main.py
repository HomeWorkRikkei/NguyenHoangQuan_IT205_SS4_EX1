hoa_don_ban_dau=int(input("Nhập tổng tiền hóa đơn ban đầu: "))
tien_phai_tra=0;
tien_duoc_giam=0;

if hoa_don_ban_dau>=500000:
    tien_phai_tra = hoa_don_ban_dau * 0.1
    tien_duoc_giam = hoa_don_ban_dau - tien_phai_tra
else:
    tien_phai_tra=hoa_don_ban_dau

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá: ", tien_duoc_giam)
print("Tổng tiền khách phải trả: ", tien_phai_tra)