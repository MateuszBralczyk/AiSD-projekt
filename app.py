import tkinter as tk
from tkinter import ttk
from struktury import (
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)


class AplikacjaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AiSD - Wizualizacja struktur danych")
        self.root.geometry("950x600")

        self.struktury = {
            "Lista jednokierunkowa": SinglyLinkedList(),
            "Lista dwukierunkowa": DoublyLinkedList(),
            "Lista cykliczna jednokierunkowa": CircularSinglyLinkedList(),
            "Lista cykliczna dwukierunkowa": CircularDoublyLinkedList(),
            "Kolejka FIFO": QueueFIFO(),
            "Stos LIFO": StackLIFO(),
        }

        self.wybrana_nazwa = tk.StringVar(value="Lista jednokierunkowa")
        self.podswietlony_indeks = None

        self.zbuduj_okno()
        self.zmien_strukture()

    def zbuduj_okno(self):
        gorny_panel = tk.Frame(self.root, padx=10, pady=10)
        gorny_panel.pack(fill="x")

        tk.Label(gorny_panel, text="Struktura:").pack(side="left")
        lista_wyboru = ttk.Combobox(
            gorny_panel,
            textvariable=self.wybrana_nazwa,
            values=list(self.struktury.keys()),
            state="readonly",
            width=30,
        )
        lista_wyboru.pack(side="left", padx=(5, 20))
        lista_wyboru.bind("<<ComboboxSelected>>", lambda e: self.zmien_strukture())

        tk.Label(gorny_panel, text="Wartość (liczba całkowita):").pack(side="left")
        self.pole_liczby = tk.Entry(gorny_panel, width=15)
        self.pole_liczby.pack(side="left", padx=5)

        self.panel_przyciskow = tk.Frame(self.root, padx=10, pady=5)
        self.panel_przyciskow.pack(fill="x")

        self.komunikat = tk.Label(self.root, text="", fg="green", anchor="w", padx=12)
        self.komunikat.pack(fill="x")

        ramka_rysunku = tk.Frame(self.root, padx=10, pady=5)
        ramka_rysunku.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(ramka_rysunku, bg="white", highlightthickness=1, highlightbackground="gray")
        pasek = tk.Scrollbar(ramka_rysunku, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=pasek.set)

        self.canvas.pack(side="top", fill="both", expand=True)
        pasek.pack(side="bottom", fill="x")

        dolny_panel = tk.LabelFrame(self.root, text="Informacje o strukturze", padx=10, pady=8)
        dolny_panel.pack(fill="x", padx=10, pady=10)

        self.info_glowa_ogon = tk.Label(dolny_panel, text="", anchor="w")
        self.info_glowa_ogon.pack(fill="x")

        self.info_elementy = tk.Label(dolny_panel, text="", anchor="w")
        self.info_elementy.pack(fill="x")

        self.info_wstecz = tk.Label(dolny_panel, text="", anchor="w")
        self.info_wstecz.pack(fill="x")

    def obecny_obiekt(self):
        return self.struktury[self.wybrana_nazwa.get()]

    def ustaw_komunikat(self, tekst, blad=False):
        self.komunikat.config(text=tekst, fg="red" if blad else "green")

    def zmien_strukture(self):
        self.podswietlony_indeks = None
        for przycisk in self.panel_przyciskow.winfo_children():
            przycisk.destroy()

        obiekt = self.obecny_obiekt()

        if isinstance(obiekt, SinglyLinkedList):
            przyciski = [
                ("Dodaj na początku", lambda: self.dodaj("poczatek")),
                ("Dodaj na końcu", lambda: self.dodaj("koniec")),
                ("Usuń z początku", lambda: self.usun("poczatek")),
                ("Usuń z końca", lambda: self.usun("koniec")),
                ("Usuń wartość", self.usun_wartosc),
                ("Wyszukaj", self.wyszukaj),
            ]
        elif isinstance(obiekt, QueueFIFO):
            przyciski = [
                ("Enqueue", lambda: self.dodaj("enqueue")),
                ("Dequeue", lambda: self.usun("dequeue")),
                ("Peek", self.podejrzyj),
            ]
        else:
            przyciski = [
                ("Push", lambda: self.dodaj("push")),
                ("Pop", lambda: self.usun("pop")),
            ]

        for tekst, akcja in przyciski:
            tk.Button(self.panel_przyciskow, text=tekst, command=akcja).pack(side="left", padx=4)

        self.ustaw_komunikat(f"Wybrano: {self.wybrana_nazwa.get()}")
        self.odswiez()

    def pobierz_liczbe(self):
        try:
            return int(self.pole_liczby.get().strip())
        except ValueError:
            self.ustaw_komunikat("Błąd: wpisz poprawną liczbę całkowitą.", blad=True)
            return None

    def dodaj(self, tryb):
        wartosc = self.pobierz_liczbe()
        if wartosc is None:
            return

        self.podswietlony_indeks = None
        obiekt = self.obecny_obiekt()

        if tryb == "poczatek":
            obiekt.add_at_beginning(wartosc)
        elif tryb == "koniec":
            obiekt.add_at_end(wartosc)
        elif tryb == "enqueue":
            obiekt.enqueue(wartosc)
        elif tryb == "push":
            obiekt.push(wartosc)

        self.pole_liczby.delete(0, tk.END)
        self.ustaw_komunikat(f"Dodano wartość: {wartosc}")
        self.odswiez()

    def usun(self, tryb):
        self.podswietlony_indeks = None
        obiekt = self.obecny_obiekt()

        if tryb == "poczatek":
            wynik = obiekt.remove_from_beginning()
        elif tryb == "koniec":
            wynik = obiekt.remove_from_end()
        elif tryb == "dequeue":
            wynik = obiekt.dequeue()
        elif tryb == "pop":
            wynik = obiekt.pop()

        if wynik is None:
            self.ustaw_komunikat("Struktura jest pusta (zwrócono None).", blad=True)
        else:
            self.ustaw_komunikat(f"Usunięto wartość: {wynik}")
        self.odswiez()

    def usun_wartosc(self):
        wartosc = self.pobierz_liczbe()
        if wartosc is None:
            return

        self.podswietlony_indeks = None
        wynik = self.obecny_obiekt().remove_value(wartosc)

        if wynik is None:
            self.ustaw_komunikat(f"Brak wartości {wartosc} w liście (zwrócono None).", blad=True)
        else:
            self.pole_liczby.delete(0, tk.END)
            self.ustaw_komunikat(f"Usunięto wartość: {wynik}")
        self.odswiez()

    def wyszukaj(self):
        wartosc = self.pobierz_liczbe()
        if wartosc is None:
            return

        self.podswietlony_indeks = None
        obiekt = self.obecny_obiekt()
        wezel = obiekt.find(wartosc)

        if wezel is None:
            self.ustaw_komunikat(f"Nie znaleziono wartości {wartosc}.", blad=True)
        else:
            self.podswietlony_indeks = obiekt.to_list().index(wartosc)
            self.ustaw_komunikat(f"Znaleziono wartość: {wezel.value}")
        self.odswiez()

    def podejrzyj(self):
        wynik = self.obecny_obiekt().peek()
        if wynik is None:
            self.ustaw_komunikat("Kolejka jest pusta (zwrócono None).", blad=True)
        else:
            self.podswietlony_indeks = 0
            self.ustaw_komunikat(f"Pierwszy element (peek): {wynik}")
        self.odswiez()

    def odswiez(self):
        obiekt = self.obecny_obiekt()
        wartosci = obiekt.to_list()
        liczba = obiekt.count_elements()

        if isinstance(obiekt, SinglyLinkedList):
            poczatek = obiekt.head.value if obiekt.head else None
            koniec = obiekt.tail.value if obiekt.tail else None
        else:
            poczatek = wartosci[0] if wartosci else None
            koniec = wartosci[-1] if wartosci else None

        self.info_glowa_ogon.config(text=f"Początek: {poczatek}   |   Koniec: {koniec}   |   Liczba elementów: {liczba}")
        self.info_elementy.config(text=f"Wartości: {wartosci}")

        if isinstance(obiekt, DoublyLinkedList):
            self.info_wstecz.config(text=f"Wartości wstecz: {obiekt.to_list_reverse()}")
        else:
            self.info_wstecz.config(text="")

        self.rysuj(wartosci, obiekt)

    def rysuj(self, wartosci, obiekt):
        self.canvas.delete("all")

        if not wartosci:
            self.canvas.create_text(450, 150, text="Struktura jest pusta", font=("Arial", 12))
            self.canvas.configure(scrollregion=(0, 0, 900, 300))
            return

        dwukierunkowa = isinstance(obiekt, DoublyLinkedList)
        cykliczna = isinstance(obiekt, (CircularSinglyLinkedList, CircularDoublyLinkedList))

        szer, wys = 70, 44
        odstep = 50
        start_x = 80
        y = 150
        prostokaty = []

        for i, val in enumerate(wartosci):
            x1 = start_x + i * (szer + odstep)
            x2 = x1 + szer
            y1 = y - wys // 2
            y2 = y + wys // 2
            prostokaty.append((x1, y1, x2, y2))

            kolor = "yellow" if i == self.podswietlony_indeks else "lightblue"
            self.canvas.create_rectangle(x1, y1, x2, y2, fill=kolor, width=2)
            self.canvas.create_text((x1 + x2) // 2, y, text=str(val), font=("Arial", 11, "bold"))

            if i == 0:
                self.canvas.create_text((x1 + x2) // 2, y1 - 15, text="HEAD", font=("Arial", 8, "bold"))
            if i == len(wartosci) - 1:
                self.canvas.create_text((x1 + x2) // 2, y2 + 15, text="TAIL", font=("Arial", 8, "bold"))

        for i in range(len(prostokaty) - 1):
            x1_l, _, x2_l, _ = prostokaty[i]
            x1_p, _, _, _ = prostokaty[i + 1]
            if dwukierunkowa:
                self.canvas.create_line(x2_l, y - 7, x1_p, y - 7, arrow=tk.LAST, width=2)
                self.canvas.create_line(x1_p, y + 7, x2_l, y + 7, arrow=tk.LAST, width=2, fill="teal")
            else:
                self.canvas.create_line(x2_l, y, x1_p, y, arrow=tk.LAST, width=2)

        pierwszy_x1, pierwszy_y1, pierwszy_x2, pierwszy_y2 = prostokaty[0]
        ostatni_x1, _, ostatni_x2, ostatni_y2 = prostokaty[-1]

        if cykliczna:
            punkty_dol = [
                ostatni_x2, y,
                ostatni_x2 + 25, y,
                ostatni_x2 + 25, ostatni_y2 + 45,
                pierwszy_x1 - 25, ostatni_y2 + 45,
                pierwszy_x1 - 25, y,
                pierwszy_x1, y,
            ]
            self.canvas.create_line(punkty_dol, arrow=tk.LAST, width=2, fill="blue")

            if dwukierunkowa:
                punkty_gora = [
                    pierwszy_x1, y - 8,
                                 pierwszy_x1 - 25, y - 8,
                                 pierwszy_x1 - 25, pierwszy_y1 - 45,
                                 ostatni_x2 + 25, pierwszy_y1 - 45,
                                 ostatni_x2 + 25, y - 8,
                    ostatni_x2, y - 8,
                ]
                self.canvas.create_line(punkty_gora, arrow=tk.LAST, width=2, fill="teal")
        else:
            self.canvas.create_line(ostatni_x2, y, ostatni_x2 + 30, y, arrow=tk.LAST, width=2)
            self.canvas.create_text(ostatni_x2 + 50, y, text="None")

        self.canvas.configure(scrollregion=(0, 0, max(900, ostatni_x2 + 100), 300))


if __name__ == "__main__":
    okno = tk.Tk()
    AplikacjaGUI(okno)
    okno.mainloop()