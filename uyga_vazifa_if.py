save_pass=1111
print("password")
input_pass=int(input("Plastik kartangiz parolini kiriting. "))
if save_pass==input_pass:
    print("Bosh menyu")
    print("(1)Balanisni tekshirish")
    print("(2)Naqd pul olish")
    print("(3)SMS xabar ulash")
    print("(4)Parolni o'zgartirish")
    print("(5)Mobil aloqa uchun to'lov")
    print("(6)Kredit to'lovi")
    print("(7)Kamunal to'lovlar")
    print("(8)Dasturdan chiqish")


    xizmat=input(": ")
    if xizmat=="1":
        print("Balans tekshirish")
        print("* Balasningizda ... so'm mablag' bor")
        print("* Orqaga")
    elif xizmat=="2":
       print("Naqd pul olish")
       print("* 50 ming")
       print("* 100 ming")
       print("* 150 ming")
       print("* 200 ming")
       print("* 300 ming")
       print("* 400 ming")
       print("* Boshqa summa")
       print("* Orqaga")
    elif xizmat=="3":
        print("SMS xabarni ulash")
        print("* SMS xabarni o'chirish")
        print("* SMS xabarni yoqtirish")
        print("* Orqaga")
    elif xizmat=="4":
        print("Parolni o'zgartirish")
        print("* Yangi patolni kiritish")
        print("* Orqaga")
    elif xizmat=="5":
        print("* Mabil aloqa uchun to'lov")
        print("* Uzmobil")
        print("* Beeline")
        print("* Usell")
        print("* Perfectum")
        print("* Orqaga")
    elif xizmat=="6":
        print("Kredit to'lovlari")
        print("* Kredit raqami")
        print("* Orqaga")
    elif xizmat=="7":
        print("Kamunal to'lovlar")
        print("* Elektr energiyasi")
        print("* Jarimalar")
        print("* Gaz")
        print("* Suv")
        print("* Orqaga")
    else:
        print("error!")
else:
    print("Parol xato!")
    
