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

    def sisip_akhir(self, nilai):
        simpul_baru = Simpul(nilai)
        if self.kepala is None:
            self.kepala = simpul_baru
        else:
            penunjuk = self.kepala
            while penunjuk.berikutnya is not None:
                penunjuk = penunjuk.berikutnya
            penunjuk.berikutnya = simpul_baru
        self._jumlah += 1

    def cari(self, target):
        penunjuk = self.kepala
        indeks = 0
        while penunjuk is not None:
            if penunjuk.nilai == target:
                return indeks
            penunjuk = penunjuk.berikutnya
            indeks += 1
        return -1

    def hapus(self, target):
        penunjuk = self.kepala
        sebelumnya = None
        while penunjuk is not None:
            if penunjuk.nilai == target:
                if sebelumnya is None:
                    self.kepala = penunjuk.berikutnya
                else:
                    sebelumnya.berikutnya = penunjuk.berikutnya
                self._jumlah -= 1
                return True
            sebelumnya = penunjuk
            penunjuk = penunjuk.berikutnya
        return False

    def hapus(self, target):
        penunjuk = self.kepala
        sebelumnya = None
        while penunjuk is not None:
            if penunjuk.nilai == target:
                if sebelumnya is None:
                    self.kepala = penunjuk.berikutnya
                else:
                    sebelumnya.berikutnya = penunjuk.berikutnya
                self._jumlah -= 1
                return True
            sebelumnya = penunjuk
            penunjuk = penunjuk.berikutnya
        return False
