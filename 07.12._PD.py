import csv
from decimal import Decimal


def nolasit_datus():
    with open("products.csv", newline='', encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)
        dati = list(reader)

    for i in range(len(dati)):
        dati[i]['PurchasePrice'] = float(dati[i]['PurchasePrice'])
        dati[i]['SalePrice'] = float(dati[i]['SalePrice'])
        dati[i]['Stock'] = int(dati[i]['Stock'])

    return dati

def punkts_2(dati):
    for i in range(len(dati)):
        daudzums = dati[i]['MaxStock'] - dati[i]['Stock']
        izmaksas = daudzums * dati[i]['PurchasePrice']
        pelna = daudzums * (dati[i]['SalePrice'] - dati[i]['PurchasePrice'])
        if dati[i]['MinStock'] > dati[i]['Stock']:
            dati[i]['Stock'] + daudzums
        if dati[i]['MinStock'] <= dati[i]['Stock']:
            pass





#==========================================================
dati = nolasit_datus()
print(dati)

punkts_2(dati)

