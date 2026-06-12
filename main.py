# ism="Dostonbek"
# print(ism)
# mevalar=["olma","olcha","gilos","Nok","apple","nok","anor","behi"]
# print(mevalar.count("nok"))
# mevalar.sort()
# mevalar.reverse()
# fruit=["apple","banana"]

# print(mevalar)
# mevalar[0]="apple"
# mevalar.append("O'rik")
# mevalar.insert(3,"limon")
# mevalar.remove("apple")
# del mevalar[-1]
# print(mevalar.pop(-2))
# print(mevalar)
# onlik=list(range(10))
# print(onlik)
# yuzlik=list(range(1,101))
# print(yuzlik)
# aralash=list(range(5,101,5))
# print(aralash)

# ism=input("ismingizni kiriting:")
# print(ism)
# mevalar=[]
# print("5 ta meva nomi")
# for i in range(5):
#     mevalar.append(input(f"{i+1}-meva"))
# print(mevalar)
#
# print("Konvertatsiya dasturi")
# dollor=int(input("Sizda qancha $ bor:"))
# print(dollor*12020," So'm")

# print("Login va parol tekshirish")
# my_login="doston"
# my_parol="qwertyui"
# login=input("Login:")
# parol=input("parol")
# if my_login==login and my_parol==parol:
#     print("Xush kelibsiz admin")
# elif my_login==login:
#     print("parolni xato terdingiz")
# else:
#     print("Bunday foydalanuvchi mavjud emas")
# kun=2
# match kun:
#     case 1: print("Dushanba")
#     case 2: print("Seshanba")
#     case 3: print("Chorshanba")
#     case 4: print("Payshanba")
#     case 5: print("Juma")
#     case 6: print("Shanba")
#     case _: print("Yakshanba")
# Nesting
# insonlar={
#     "javohir":{"familya":"Erimbetov",
#                "t_y":2011,
#                "Manzil":"To'lqin OFY"
#                },
#     "ruslon":{"familya":"Ro'zimov",
#                "t_y":2011,
#                "Manzil":"Bo'ston MFY"
#                }
# }
# print(insonlar['javohir'])
# ism=input("Kim haqida ma'lumot kerak?!")
# print(insonlar.get(ism,"Bunday ma'lumot bizda yo'q"))


def  salom_ber():
    """ Docstring"""
    return "Assalamu alaykum"
print(salom_ber())
print(list(range(5,55)))
def my_range(boshi,oxiri=0):
    if oxiri==0:
        oxiri=boshi
        boshi=0
    r=[]
    while boshi<oxiri:
        r.append(boshi)
        # boshi++
        boshi=boshi+1  #boshi+=1
    return r
print(my_range(5,55))
print(my_range(55))
print(my_range(2,101,2))













