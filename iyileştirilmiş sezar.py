# m02u02L02 (İyileştirilmiş Sezar Şifresi)

# Şifrelemek istediğiniz metni girin.
text = input("Mesaj girin: ")

# Geçerli bir shift (kaydırma) değeri girin.
shift = 0

while shift == 0:
    try:
        shift = int(input("Şifre shift (kaydırma) değerini girin (1..25): "))
        if shift not in range(0, 26):
            raise ValueError
    except ValueError:
        shift = 0

    if shift == 0:
        print("Yanlış shift (kaydırma) değeri!")

cipher = ""

for char in text:
    # Bu bir harf mi?
    if char.isalpha():
        # Kodunu kaydırın.
        code = ord(char) + shift

        # İlk harfin kodunu bulun.
        if char.isupper():
            first = ord('A')
        else:
            first = ord('a')

        # Düzeltme yapın.
        code -= first
        code %= 26

        # Kodlanmış karakteri mesaja ekleyin.
        cipher += chr(first + code)
    else:
        # Orijinal karakteri mesaja ekleyin.
        cipher += char

print(cipher)
