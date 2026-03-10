# for and if else
mehmonlar = ['Ali', 'Vali', 'Hasan', 'Husan', 'Soli']
for mehmon in mehmonlar:
    print("Salom",mehmon)
    print("Xayr",mehmon)


cars = ['audi', 'bmw','volvo','kia', 'honda']
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.lower())

yosh = int(input("yoshing necha"))
if yosh>=18:
    print("welcome")
else:
    print("kirish mumkin emas")