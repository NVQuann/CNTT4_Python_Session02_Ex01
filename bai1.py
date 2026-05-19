# Phân tích lỗi

# Lỗi xảy ra do thứ tự kiểm tra điều kiện trong câu lệnh if-elif không
# được sắp xếp đúng theo mức độ ưu tiên. Cụ thể, điều kiện kiểm tra nhịp tim > 100 được đặt trước điều kiện kiểm tra nhịp tim > 120
# Câu lệnh if-elif hiện tại kiểm tra nhịp tim > 100 trước, nên khi nhịp tim là 135, 
# nó sẽ dừng lại ở điều kiện này và phân loại sai là Vàng (YELLOW) thay vì Đỏ (RED)



# Sửa code
print(" -- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
print("Triage process completed.")

