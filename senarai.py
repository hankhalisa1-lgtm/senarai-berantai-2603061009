class Simpul:
    def __init__(self, nilai, berikutnya=None):
        self.nilai = nilai
        self.berikutnya = berikutnya


class SenaraiBerantai:
    def __init__(self):
        self.kepala = None
        self._jumlah = 0

    def is_empty(self):
        return self.kepala is None

    def size(self):
        return self._jumlah

    def sisip_awal(self, nilai):
        simpul_baru = Simpul(nilai, self.kepala)
        self.kepala = simpul_baru
        self._jumlah += 1

    def __str__(self):
        rantai = []
        penunjuk = self.kepala
        while penunjuk is not None:
            rantai.append(str(penunjuk.nilai))
            penunjuk = penunjuk.berikutnya
        rantai.append("None")
        return " -> ".join(rantai)
