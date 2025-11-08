#!/usr/bin/env python3
"""
Sehr einfacher Taschenrechner für die Konsole.
Soll wirken, als wäre er ohne viele Vorkenntnisse entstanden.
"""


def lese_zahlen():
    """Fragt den Nutzer nach Zahlen und gibt sie als Liste zurück."""
    rohdaten = input("Bitte Zahlen mit Leerzeichen getrennt eingeben: ")
    werte = []
    for teil in rohdaten.split():
        try:
            werte.append(float(teil))
        except ValueError:
            print(f"'{teil}' ist keine gültige Zahl und wird ignoriert.")
    return werte


def rechne(operation, zahlen):
    """Berechnet das Ergebnis für die gewählte Operation."""
    if len(zahlen) == 0:
        print("Keine Zahlen angegeben.")
        return None
    if operation == "add":
        return sum(zahlen)
    if operation == "sub":
        ergebnis = zahlen[0]
        for wert in zahlen[1:]:
            ergebnis -= wert
        return ergebnis
    if operation == "mul":
        ergebnis = 1
        for wert in zahlen:
            ergebnis *= wert
        return ergebnis
    if operation == "div":
        ergebnis = zahlen[0]
        for wert in zahlen[1:]:
            if wert == 0:
                print("Division durch 0 nicht möglich.")
                return None
            ergebnis /= wert
        return ergebnis
    print("Unbekannte Operation.")
    return None


def main():
    print("Mini-Taschenrechner (add, sub, mul, div)")
    op = input("Welche Operation soll benutzt werden? ").strip().lower()
    zahlen = lese_zahlen()
    result = rechne(op, zahlen)
    if result is not None:
        print("Ergebnis:", result)


if __name__ == "__main__":
    main()
