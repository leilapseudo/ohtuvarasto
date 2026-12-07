
class Summa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._vanha_arvo = 0

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()

        try:
            arvo = int(self._lue_syote())
        except ValueError:
            arvo = 0

        self._sovelluslogiikka.plus(arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class Erotus:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._lue_syote = lue_syote
        self._vanha_arvo = 0

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()

        try:
            arvo = int(self._lue_syote())
        except ValueError:
            arvo = 0

        self._sovelluslogiikka.miinus(arvo)

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class Nollaus:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka
        self._vanha_arvo = 0

    def suorita(self):
        self._vanha_arvo = self._sovelluslogiikka.arvo()
        self._sovelluslogiikka.nollaa()

    def kumoa(self):
        self._sovelluslogiikka.aseta_arvo(self._vanha_arvo)


class Kumoa:
    def __init__(self, sovelluslogiikka, lue_syote):
        self._sovelluslogiikka = sovelluslogiikka

    def suorita(self):
        pass
