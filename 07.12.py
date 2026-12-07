# skaitli = input("Ievadiet skaitļi: ").split()

# print(skaitli)
# skaitli = list(map(int, skaitli))

# unikalie = set(skaitli)
# print(unikalie)

# print("Atšķirīgie skaitļi: ", sorted(unikalie))


# skaitli = [1, 2, 4, 5, 5, 7, 8, 10, 11, 12, 14, 14, 15, 17, 18, 20]

# visi = set(range(1, 21))
# print(skaitli)
# print(visi)

# trukstosie = visi - set(skaitli)
# print(sorted(trukstosie))
# print(len(trukstosie))

#uzd3

# Sākotnējie dati
# programmesana = {"Anna", "Jānis", "Elīna", "Markuss", "Laura"}
# robotika = {"Jānis", "Markuss", "Roberts", "Sofija"}
# matematika = {"Anna", "Jānis", "Laura", "Roberts", "Emīls"}

# visi_tris = programmesana & robotika & matematika
# vismaz_viens = programmesana | robotika | matematika
# tikai_programesana = programmesana - robotika - matematika

# tiesi_divi = ((programmesana & robotika) |
#               (programmesana & matematika) |
#               (robotika & matematika)) - visi_tris

# print("Visi trīs: ", ", ".joint(sorted(visi_tris)))
# print("Vismaz viens: ", ", ".joint(sorted(visi_tris)))
# print("Tikai programmēšana: ", ", ".joint(sorted(tikai_programesana)))

#uzd4

# Sākotnējie dati
# klase = {"Anna", "Jānis", "Elīna", "Markuss",
#          "Laura", "Roberts", "Sofija", "Emīls"}

# pirmdiena = {"Anna", "Jānis", "Elīna", "Laura", "Roberts"}
# otrdiena = {"Anna", "Jānis", "Markuss", "Laura", "Sofija"}
# tresdiena = {"Anna", "Jānis", "Elīna", "Laura", "Sofija"}
# ceturtdiena = {"Anna", "Jānis", "Markuss", "Laura", "Roberts"}
# piektdiena = {"Anna", "Jānis", "Elīna", "Laura", "Markuss"}

# visi_dienas = pirmdiena & otrdiena & tresdiena & ceturtdiena & piektdiena
# kaveja_vienu_dienu = klase - visi_dienas
# vismaz_vienu_dienu = pirmdiena | otrdiena | tresdiena | ceturtdiena | piektdiena
# nevienu = klase - vismaz_vienu_dienu

# print(visi_dienas)
# print(kaveja_vienu_dienu)
# print(vismaz_vienu_dienu)
# print(nevienu)

#uzd5

# Sākotnējie dati
# uzdevums1 = {"Anna", "Jānis", "Elīna", "Markuss", "Laura"}
# uzdevums2 = {"Anna", "Jānis", "Markuss", "Roberts"}
# uzdevums3 = {"Anna", "Jānis", "Laura", "Sofija"}
# uzdevums4 = {"Anna", "Markuss", "Laura"}
# uzdevums5 = {"Anna", "Jānis", "Markuss"}

# vismaz_vienu = uzdevums1 | uzdevums2 | uzdevums3 | uzdevums4 | uzdevums5
# visi_pieci = uzdevums1 & uzdevums2 & uzdevums3 & uzdevums4 & uzdevums5

# uzdevumi = [uzdevums1, uzdevums2, uzdevums3, uzdevums4, uzdevums5]

# rezultati = {}
# tiesi_viens = set()
# vismaz_tris = set()

# for dalibnieks in vismaz_vienu:
#     skaits = 0
#     for uzdevums in uzdevumi:
#         if dalibnieks in uzdevums:
#             skaits += 1
#     rezultati[dalibnieks] = skaits
#     if skaits == 1:
#         tiesi_viens.add(dalibnieks)
#     if skaits >= 3:
#         vismaz_tris.add(dalibnieks)

# print(vismaz_vienu)
# print(visi_pieci)
# print(tiesi_viens)
# print(vismaz_tris)

# for dalibnieks in sorted(rezultati):
#     print(dalibnieks + ":", rezultati[dalibnieks])

#uzd6

gramatas = {}

with open("aiznemumi.txt", "r", encoding="utf-8") as fails:
    for rinda in fails:
        # print(rinda.strip().split(";"))
        gramata, lasitajs = rinda.strip().split(";")

        if gramata not in gramatas:
            gramatas[gramata] = [0, set()]

        gramatas[gramata][0] += 1

        gramatas[gramata][1].add(lasitajs)

for ieraksts in gramatas:
    print(ieraksts, gramatas[ieraksts])

vismaz_tris = []
for ieraksts in sorted(gramatas):
    if len(gramatas[ieraksts][1])>=3:
        vismaz_tris.append(ieraksts)
print(sorted(vismaz_tris))

with open("biblioteka_rezultats.txt", "w", encoding="utf-8") as fails:
    for gramata in sorted(gramatas):
        skaits = gramatas[gramata][0]
        lasitaji = gramatas[gramata][1]
        print(skaits, lasitaji)
        lasitaji_skaits = len(lasitaji)
        lasitaji_rinda = " ".join(sorted(lasitaji))
        skaits = gramatas[gramata][0]
        fails.write(f'{gramata}; {skaits}; {lasitaji_skaits}; {lasitaji_rinda}\n')
    fails.write('Vismaz 3 lasitāji: '+ ', '.join(sorted(vismaz_tris)))
    

