# BIL101 Vole Makinesi Simulatoru -Rol B (CPU cekirdegi) -Sude Nur Cakir


def bayt_sinirla(sayi):
    # 8 bitlik tek bayt araligini (0..255) korur
    return sayi & 0xFF


def bayttan_isaretliye(bayt_degeri):
    # 8 bitlik ikiye tumleyen bayti (-128..127) isaretli tam sayiya cevirir
    temiz_bayt = bayt_sinirla(bayt_degeri)
    if temiz_bayt >= 128:
        return temiz_bayt - 256
    return temiz_bayt


def isaretliden_bayta(tam_sayi):
    # Tam sayiyi 8 bitlik ikiye tumleyen bayt karsiligina (0..255) cevirir
    return bayt_sinirla(tam_sayi)


class VoleCPU:
    def __init__(self):
        self.yazmaclar = [0] * 16  # R0 (indeks 0) .. RF (indeks 15)
        self.komut_sayaci = 0x00    # PC: 1 baytlik adres (00..FF)
        self.komut_yazmaci = 0x0000 # IR: 2 baytlik islenen komut
        self.durdu_mu = False
        self.durma_nedeni = None
        self.adim_sayisi = 0