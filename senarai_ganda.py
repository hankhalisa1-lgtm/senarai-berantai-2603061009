class SimpulGanda:
    def __init__(self, nilai, sebelum=None, berikutnya=None):
        self.nilai = nilai
        self.sebelum = sebelum
        self.berikutnya = berikutnya


class SenaraiBerantaiGanda:
    def __init__(self):
        self.kepala = None
        self.ekor = None

    def sisip_awal(self, nilai):
        baru = SimpulGanda(nilai, sebelum=None, berikutnya=self.kepala)
        if self.kepala is not None:
            self.kepala.sebelum = baru
        else:
            self.ekor = baru
        self.kepala = baru

    def sisip_akhir(self, nilai):
        baru = SimpulGanda(nilai, sebelum=self.ekor, berikutnya=None)
        if self.ekor is not None:
            self.ekor.berikutnya = baru
        else:
            self.kepala = baru
        self.ekor = baru

    def __str__(self):
        rantai = []
        penunjuk = self.kepala
        while penunjuk is not None:
            rantai.append(str(penunjuk.nilai))
            penunjuk = penunjuk.berikutnya
        rantai.append("None")
        return " -> ".join(rantai)

    def tampil_mundur(self):
        rantai = []
        penunjuk = self.ekor
        while penunjuk is not None:
            rantai.append(str(penunjuk.nilai))
            penunjuk = penunjuk.sebelum
        rantai.append("None")
        return " -> ".join(rantai)
