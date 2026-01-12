import random
# print("----------------------------")
# start_time = time.time()
# count = 0
# for i in range(10000000):
#     while True: #0,1666666666666667
#         dice = random.randint(1,6)
#         count +=1
#         # print(dice)
#         if dice == 6:
#             break
# print(f'meciau {count} kartu, kol iskrito 1000000 6tu. tikimybe yra {10000000 / count}')
# end_time = time.time()
# print(f'paskaiciavimams prireikė {(end_time - start_time)  } sekundžių')

print("---------------------------------------- 1 UZD ----------------------------------------")

text = "labas"

for i in range(10):
    print(text)

print("---------------------------------------- 2 UZD ----------------------------------------")

for i in range(-1, 9):
    i += 1
    print(i)

print("---------------------------------------- 3 UZD ----------------------------------------")

augalai = ["Agurkas", "Baltašaknė", "Judra", "Maražolė", "Menuva", "Tabakas", "Raguolis", "Vyšnia", "Zizanija",
           "Dalgutis"]

print(augalai)

print("---------------------------------------- 4 UZD ----------------------------------------")

for i in augalai:
    print(i)

print("---------------------------------------- 5 UZD ----------------------------------------")

print(augalai[::-1])

print("---------------------------------------- 6 UZD ----------------------------------------")

for i in range(10, 50):
    if i % 2 == 0:
        print(i)

print("---------------------------------------- 7 UZD ----------------------------------------")

for i in range(10, 50):
    if i % 2 == 0:
        if i % 10 == 0:
            continue
        print(i)

print("---------------------------------------- 8 UZD ----------------------------------------")
count = 0
for i in range(0, 20):
    if i % 2 == 0:
        count += 1
print(count)

print("---------------------------------------- 9 UZD ----------------------------------------")

maziau_penkiu = 0
daugiau_septyniu = 0

for names in augalai:
    if len(names) < 5:
        maziau_penkiu += 1
print(f"Trumpesni negu 5 simboliai {maziau_penkiu}")

for names in augalai:
    if len(names) > 7:
        daugiau_septyniu += 1
print(f"Ilgesni negu septini simboliai {daugiau_septyniu}")

print("---------------------------------------- 10 UZD ----------------------------------------")

ats = 0

for names in augalai:
    if 5 < len(names) < 10:
        ats += 1
print(f"Zodziu ilgesni nei 5 bet trumpesni nei 10 simboliu {ats}")

print("--------------------Sunkesni---------- 1 UZD ----------------------------------------")

numbers = ""
daugiau_sp = 0
for i in range(0, 300):
    temp_nr = random.randint(0, 300)
    if temp_nr > 150:
        daugiau_sp += 1
    if temp_nr > 275:
        numbers += f"[{temp_nr}] "
    else:
        numbers += f"{temp_nr} "
print(f"Daugiau uz 150 yra {daugiau_sp}.\n {numbers}")

print("--------------------Sunkesni---------- 2 UZD ----------------------------------------")
numbers=""
for i in range(1, 3000):
    if i % 77 == 0:
        numbers+=f"{i} "
print(f"{numbers.strip().replace(" ",",")}")

print("--------------------Sunkesni---------- 3 UZD ----------------------------------------")

linija=""

for i in range(0,25):
    linija+="*"
for i in range(0,25):
    print(linija)


print("--------------------Sunkesni---------- 4 UZD ----------------------------------------")

# for i in range(0,25):
#     for ch in linija:
#         new_linija= linija[i].replace("*","+")+linija
#     print(i)
#     print(len(new_linija))
#     print(new_linija)

# linija[1].replace((linija),"*","+",1)
# print(linija)
# print(linija[2].replace("*","+",1))
# print(linija[0])

print("--------------------Sunkesni---------- 5 UZD ----------------------------------------")

iskrito = random.randint(0,1)

if iskrito==1:
    print(f"S")
else: print(f"H")

print("--------------------Sunkesni---------- 5a UZD ----------------------------------------")

while True:
    iskrito=random.randint(0,1)
    if iskrito ==0:
        print(f"H")
        break

print("--------------------Sunkesni---------- 5b UZD ----------------------------------------")

kartu=0
while True:
    iskrito=random.randint(0,1)
    if iskrito==0:
        kartu+=1
        # print(f"herb")
    # else:print(f"skaic")
    if kartu==3:
        print(f"Herbas iskrito {kartu} kartus")
        break

print("--------------------Sunkesni---------- 5c UZD ----------------------------------------")

kartu=0
while True:
    iskrito=random.randint(0,1)
    if iskrito==0:
        kartu+=1
        if kartu >= 3:
            print(f"Herbas iskrito {kartu} kartus is eileis")
            break
        # print(f"herb")
    elif iskrito==1:
        kartu=0
        # print(f"skaic")


print("--------------------Sunkesni---------- 6 UZD ----------------------------------------")
Kazys=0
Petras=0

while True:
    tasku_iskrito_k=random.randint(5,25)
    tasku_iskrito_p = random.randint(10, 20)
    Kazys+=tasku_iskrito_k
    Petras+=tasku_iskrito_p
    if tasku_iskrito_k> tasku_iskrito_p:
        print(f"Partija laimejo Kazys, taskai {tasku_iskrito_k}")
        print(f"Petrui iskrito {tasku_iskrito_p}")
    else:
        print(f"Partija laimejo Petras, taskai {tasku_iskrito_p}")
        print(f"Kaziui iskrito {tasku_iskrito_k}")
    if Petras>=222 or Kazys>=222:
        break
if Petras>Kazys:
    print(f"Petras laimejo zaidima")
elif Kazys>Petras:
    print(f"Kazys laimejo zaidima")
else: print(f"Niekas nelaimejo, go is naujo")
print(f"Petro taskai {Petras}    Kazio taskai {Kazys}")

print("--------------------Sunkesni---------- 7 UZD ----------------------------------------")

print("--------------------Sunkesni---------- 8a UZD ----------------------------------------")


vinis=0
sm_kiekis=0
for i in range(0,5):
    i+=1
    while vinis<85:
        mazas_smugis = random.randint(5, 20)
        vinis += mazas_smugis
        sm_kiekis += 1
        # print(mazas_smugis)
        # print(sm_kiekis)
        # print()
        if vinis>=85:
            vinis=0
            break
print(f"5 vinis ikalti")
print(f"Smugiu {sm_kiekis}")

print("--------------------Sunkesni---------- 8b UZD ----------------------------------------")

vinis=0
sm_kiekis=0
pat_smugiu=0
for i in range(0,5):
    i+=1
    while vinis<85:
        didelis_smugis = random.randint(20, 30)
        pataike=random.randint(0,1)
        if pataike>0:
            vinis += didelis_smugis
            pat_smugiu+=1
            # print(f"pataike {pat_smugiu}")
        sm_kiekis += 1
        # print(didelis_smugis)
        # print(f"Smugiai {sm_kiekis}")
        # print()
        if vinis>=85:
            vinis=0
            break
print(f"5 vinis ikalti")
print(f"Smugiu {sm_kiekis}")
print(f"Pataike smugiu {pat_smugiu}")

print("--------------------Sunkesni---------- 9 UZD ----------------------------------------")

numbers = ""
prime_numbers= ""
num_arr=[]
prime_num_arr=[]
for i in range(0,50):
    temp_nr = random.randint(0, 200)
    if temp_nr not in num_arr:
        num_arr.append(temp_nr)
    else: continue
numbers=" ".join(str(x) for x in num_arr)
for i in num_arr:
    for j in range(2,i):
        if not i %j:
            break
    else: prime_num_arr.append(i)
prime_numbers=" ".join(str(y) for y in prime_num_arr)

# print(num_arr)
print(numbers)
# print(prime_num_arr)
print(" ")
print(prime_numbers)

git config --global user.name "AleksK13"
git config --global user.email "aleksandr.kulsa@gmail.com"