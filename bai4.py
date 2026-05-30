secret_number = 79
attempt = 0
is_correct = False

while attempt < 5 and not is_correct:
    attempt += 1
    guess = int(input(f"Lượt đoán {attempt} - Nhập số của bạn: "))

    if guess == secret_number:
        print("→ Chúc mừng! Bạn đã đoán chính xác mã số may mắn!")
        is_correct = True
    elif guess < secret_number:
        print("→ Gợi ý: Số của bạn nhỏ hơn mã số may mắn!")
    else:
        print("→ Gợi ý: Số của bạn lớn hơn mã số may mắn!")

print("\n TRÒ CHƠI KẾT THÚC")

if is_correct:
    print("Chúc mừng bạn đã nhận được phần quà đặc biệt từ Rikkei Store!")
else:
    print("Bạn đã hết 5 lượt đoán. Chúc may mắn lần sau!")