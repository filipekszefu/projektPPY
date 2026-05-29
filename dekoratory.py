def licznik_wierszy(func):
    def wrapper(plik):
        generator = func(plik)
        licznik = 0
        for wiersz in generator:
            yield wiersz
            licznik += 1
        print(f"Liczba wierszy zczytanych z pliku wynosi: ")
        print(f"Liczba wierszy zczytanych z pliku po mapowaniu wynosi:{licznik} ")
    return wrapper
    
