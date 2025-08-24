import pickle
from dataclasses import dataclass
from typing import List

@dataclass
class Waluta:
    code: str
    amount: float

koszyk: List[Waluta] = [Waluta("USD", 100.0), Waluta("CHF", 50.0)]

with open("koszyk.pkl", "wb") as f:
    pickle.dump(koszyk, f)           # zapisz listę obiektów (jeden obiekt: lista)
    pickle.dump({"wersja": 1}, f)   # można dodać kolejny obiekt i odczytywać w tej samej kolejności

# OSTRZEŻENIE: Nie ładuj pickle z nieznanych źródeł — to nie jest bezpieczne.
