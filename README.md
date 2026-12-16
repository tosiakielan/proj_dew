# **Symulator automatu z napojami**  
Projekt na przedmiot **Zaawansowane Programowanie Obiektowe** 

**Cel projektu:** Maszyna stanów obsługująca wybór produktu, płatność, wydawanie reszty i stany awaryjne (brak towaru, brak monet).

## Uruchomienie

Aby uruchomić program, należy rozpakować paczkę i otworzyć terminal w folderze, w którym widać foldery `src` i `data`, a następnie wpisać:

```
python src/main.py
```

Program wypisze listę napojów. 


## Testy

Aby uruchomić testy należy rozpakować paczkę i otworzyć terminal w folderze, w którym widać foldery `src`, `data` i `tests`, a następnie wpisać:

```
python -m pip install pytest
python -m pytest
``` 

| Plik / fragment | Narzędzie | Do czego użyto i jak zweryfikowano |
|---|---|---|
| `data/list.txt` | Claude | użycie do wygenerowania listy produktów|
| `.github/workflows/test.yml` | Claude | wygenerowanie piplinu testowego |
| `.github/workflows/release.yml` | Claude | wygenerowanie piplinu wydania |
