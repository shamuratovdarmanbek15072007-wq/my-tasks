# s=1111
# p=int(input("parolni kiriting: "))
# if p==s:
#     print("ok")


# a=int(input("3 xonali son kiriting: "))
# x1=a%10
# x10=(a//10)%10
# x100=(a//100)%10
# if x100>x10+x1:
#     print("Zo'r")
# else:
#     print("!!!")


# tb=int(input("Talabaning bahosini kiriting: "))
# if tb==5:
#     print("A")
# elif tb==4:
#     print("B")
# elif tb==3:
#     print("c")
# else:
#     print("ABC")


menu=["osh", "sho'rva", "mastava", "shashlik"]
price=(34000, 25000, 23000, 20000)
print(f"1-{menu[0]}: {price[0]} ")
print(f"2-{menu[1]}: {price[1]}")
print(f"3-{menu[2]}: {price[2]}")
print(f"4-{menu[3]}: {price[3]}")

tanlovMenu=int(input("Tanlov menu: "))
if tanlovMenu>=1 and tanlovMenu<=4:
    print(f"Siz: {menu[price-1]}")
    sum=float(input("sizda qancha pul bor: "))
    if sum>=price[tanlovMenu-1]:
        sum-=price[tanlovMenu-1]
        print(f"Siz: {menu[tanlovMenu-1]} sotib olasiz")
        print(f"Sizda: {sum} so'm qoldi")
    else:
        yetarli_emas=price[tanlovMenu-1]-sum
        print(f"Sizda: {yetarli_emas} so'm qoldi")
else:
    print(f"1 dan 4 gacha raqam tanlang....")

    
    





