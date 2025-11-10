import string
parol = input("parol kiriting: ")
xatolar = []
if len(parol)<8:
    xatolar.append('parol kamida 8 ta belgidan iborat bolishi shart')

if not any(belgi.isupper() for belgi in parol):
    xatolar.append("parol kamida bitta katta harf bolishi kerak.")

if not any(belgi.islower()for belgi in parol):
    xatolar.append('parolda bitta kichik harf bolishi kerak')

if not any(belgi.isdigit()for belgi in parol):
    xatolar.append("parolda kamida bitta raqam bolishi kerak.") 
maxsus_belgilar = set(string.punctuation)
if not any(belgi in maxsus_belgilar for belgi in parol):
    xatolar.append("parolda bitta maxsus belgi bolishi kerak(masalan !@#$%)")

if len(xatolar)==0:
    print("parol qabul qilindi-barcha shartlar berilgan")
else:
    print("prolda kuyidagicha kamchilik(lar) bor")
    for i,xato in enumerate(xatolar,1):
        print(f"{i}.{xato}")


# valyuta kanvertari
kurslar = {"usd":12800 ,"eur":13800,"rub":140}
while True:
    print("/n===    VALYUTA KANVERTARI ===")
    print("1 so'mni valyutaga aylantirish/n2.valyutalar so'mga aylantirish/n3.chiqish")
    tanlov = input("tanlang")
    if tanlov =="1":
        summa = float(input("so'mds summa: "))
        tur = input("qaysi valyutaga (usd/eur/rub):").lower()
        if tur in kurslar:
            natija = round(summa/kurslar[tur]),
            print(f"{natija} {tur.upper()}")
        else:
            print('bunday valyuta mavjud emas')
    elif tanlov=="2":
        tur = input("valyuta turi(usd/eur/rub): ").lower
        if tur in kurslar:
            miqdor = float(input(f"{tur.upper()} miqdori: "))
            natija = miqdor*kurslar[tur]
            print(f"{natija}so'm")
        else:
            print("bunday valyuta mavjud emas")
    elif tanlov=="3":
        print("dastur tugatildi.")
        break
    else:
        print("noto'g'ri tanlov!")
