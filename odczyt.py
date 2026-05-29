import re
from dekoratory import licznik_wierszy

@licznik_wierszy
def zczytywanie_logow(nazwa_pliku):
    with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
        for wiersz in plik:
            zestripowany_wiersz = wiersz.strip()
            zmapowany_wiersz = mapowanie_wiersza(zestripowany_wiersz)
            if sprawdzanie_logow(zmapowany_wiersz) is not None:
                yield sprawdzanie_logow(zmapowany_wiersz)


def mapowanie_wiersza(wiersz):
    podzielone = re.split(r" ; | ## | <> | \| ", wiersz) 
    return podzielone

def sprawdzanie_logow(zmapowany_wiersz):
    if len(zmapowany_wiersz) == 5:
        slownik_do_obrobki = {}

        for i in zmapowany_wiersz:
            element = i.lower()

            if element.startswith('name'):
                slownik_do_obrobki['name'] = i
            elif element.startswith('index'):
                slownik_do_obrobki['id'] = i
            elif element.startswith('addr'):
                slownik_do_obrobki['address'] = i
            elif element.startswith('grade'):
                slownik_do_obrobki['grades'] = i
            elif element.startswith('{phone'):
                slownik_do_obrobki['contact'] = i
                
        return slownik_do_obrobki   
    else:
        return None

#wyswietlanie-------------------------------------------------------------

logi = list(zczytywanie_logow('s35866.usrlog'))

licznik = 0
for x in logi[:5]:
    print(x)
    licznik += 1

# print(sprawdzanie_logow(mapowanie_wiersza(logi)))




# struktura = {
#     "oceny" : "",
#     "kontakt": "",
#     "imie_nazwisko": "",
#     "index": "",
#     "adres": ""
#     }

