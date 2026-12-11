# Listy wiązane, kolejka FIFO i stos LIFO w Pythonie

Projekt zawiera cztery rodzaje list wiązanych, kolejkę FIFO, stos LIFO oraz proste okienko w Tkinterze do ich testowania i podglądu.

## Wymagania i pliki

* **Biblioteki:** tylko standardowy `tkinter`, nie trzeba nic więcej dodawać.
* `struktury.py` – klasa `Node`, cztery listy wiązane, kolejka FIFO i stos LIFO.
* `app.py` – aplikacja okienkowa w Tkinterze do testowania operacji i rysowania węzłów.
* Uruchomienie przez `app.py`. 

## Dziedziczenie i budowa klas

Wszystkie listy korzystają z jednej klasy `Node` (`value`, `next\_node`, `previous\_node`). W projekcie użyłem dziedziczenia i kompozycji:

* **`SinglyLinkedList`** – baza ze wszystkimi metodami listy jednokierunkowej (`add\_at\_beginning`, `add\_at\_end`, `remove\_from\_beginning`, `remove\_from\_end`, `remove\_value`, `find`, `to\_list`, `count\_elements`).
* **`DoublyLinkedList`** – dziedziczy po `SinglyLinkedList`. Zostawiłem bez zmian `\_\_init\_\_`, `count\_elements`, `to\_list` i `find`, dopisałem `to\_list\_reverse`, a dodawanie i usuwanie nadpisałem pod `previous\_node`.
* **`CircularSinglyLinkedList`** – dziedziczy po `SinglyLinkedList`. Zostało `\_\_init\_\_` i `count\_elements`, resztę przerobiłem tak, żeby `tail.next\_node` wskazywało na `head`, a pętle kończyły się po `self.\_size` krokach albo po powrocie na początek.
* **`CircularDoublyLinkedList`** – dziedziczy po `DoublyLinkedList`. Bez zmian działają `\_\_init\_\_`, `count\_elements` i `remove\_value` (korzysta z nadpisanych metod). Resztę nadpisałem, żeby zamknąć cykl w obie strony.
* **`QueueFIFO` i `StackLIFO`** – w środku trzymają obiekt `SinglyLinkedList` (`self.\_lista`). Kolejka dokłada na koniec (`add\_at\_end`) i zabiera z początku (`remove\_from\_beginning`), a stos wszystko robi na początku (`add\_at\_beginning`, `remove\_from\_beginning`).

## Przykładowe testy

1. **Pusta lista i jeden element:** Usuwanie i szukanie na pustej liście zwraca `None` bez błędu. Po dodaniu jednej liczby i wywołaniu `remove\_from\_end()` oba końce (`head` i `tail`) wracają na `None`.
2. **Lista dwukierunkowa i usuwanie ze środka:** Dla `4, 9, 2` dostaję `\[4, 9, 2]` w przód i `\[2, 9, 4]` wstecz (`to\_list\_reverse`). Po `remove\_value(9)` zostaje `\[4, 2]` i `\[2, 4]`.
3. **Duplikaty i brak nieskończonej pętli:** Dla `\[4, 9, 4, 2]` metoda `remove\_value(4)` usuwa tylko pierwszą czwórkę (`\[9, 4, 2]`). Szukanie nieistniejącej liczby `find(99)` kończy się po jednym obiegu i zwraca `None`.
4. **Kolejka, stos i zły wpis w GUI:** Po wrzuceniu `4, 9, 2` kolejka oddaje `4, 9, 2, None`, a stos `2, 9, 4, None`. Wpisanie liter zamiast liczby w oknie pokazuje komunikat o błędzie i nie zmienia stanu struktury.

## Wykorzystanie AI

Całą logikę struktur w `struktury.py` (`Node`, cztery listy, `QueueFIFO` i `StackLIFO`) napisałem sam.

Z AI (Google Gemini) skorzystałem tylko przy pliku `app.py` (okno w Tkinterze, przyciski i rysowanie na `Canvas`).

