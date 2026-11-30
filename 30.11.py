def uzd_6(dati):
    for i in range(len(dati)):
        dati[i]["ienemumi"] = dati[i]['Qty']*dati[i]['Unit Price']

    ienemumi_valsti = dict()
    for i in range(len(dati)):
        if dati[i]['Country'] not in ienemumi_valsti.keys():
            ienemumi_valsti [dati[i]['Country']] = 0
        if dati[i]['Category'] =='Electronics':
            ienemumi_valsti[dati[i]['Country']] +=dati[i]['ienemumi']
            
    print(ienemumi_valsti)

    valsti_saraksts = list(ienemumi_valsti.items())
    print(valsti_saraksts)

    def get_ienemums(valsts):
        return valsts[1]

    valsti_saraksts.sort(key=get_ienemums, reverse=True)
    print(valsti_saraksts)

    print(valsti_saraksts[0][0])

    
def uzd_7(dati):
    EU = {'France', 'Germany', 'Italy', 'Netherlands', 'Poland', 'Spain'}
    CATEGORY = 'Toys' 
    
    list_toys = []
    for i in range(len(dati)):
        nos1 = dati[i]['Category'] =='Toys'
        nos2 = dati[i]['Country'] in EU
        if nos1 and nos2:
            vardnica_toys = dict()
            vardnica_toys['Order_ID']=dati[i]['Order_ID']
            vardnica_toys['Country']=dati[i]['Country']
            vardnica_toys['Category']=dati[i]['Category']
            vardnica_toys['Unit Price']=dati[i]['Unit Price']
            # print(vardnica_toys)
        list_toys.append(vardnica_toys)
    print(list_toys)


    cenas_valsti = dict()
    for i in range(len(list_toys)):
        if list_toys[i]['Country'] not in cenas_valsti.keys():
            cenas_valsti [list_toys[i]['Country']] = [0,0,0]
        cenas_valsti[list_toys[i]['Country']][0] +=list_toys[i]['Unit Price']
        cenas_valsti[list_toys[i]['Country']][1] += 1

    for x, y in cenas_valsti.items():
        print(x, y)
        y[2]=round(y[0]/y[1],0)
        print(x, y)
    print(cenas_valsti)

    valsti_saraksts = list(cenas_valsti.items())
    print(valsti_saraksts)

    def get_cena(valsts):
            return valsts[1][2]

    valsti_saraksts.sort(key=get_cena, reverse=True)
    print(valsti_saraksts)

    print('Ar augstāko cenu: ', valsti_saraksts[0][0])
    print('Ar zemāko cenu: ', valsti_saraksts[len(valsti_saraksts)-1][0])


def uzd_8(dati):
    for i in range(len(dati)):
        skaits = dati[i]['Qty']





#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

dati = nolasit_datus()
print(dati)

# uzd_1(dati)
# uzd_2(dati)
# uzd_3(dati)
# uzd_4(dati)
# uzd_5(dati)
# uzd_6(dati)
# uzd_7(dati)
uzd_8(dati)