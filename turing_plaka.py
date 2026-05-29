import string

class TuringMakinesi:
    def __init__(self, plaka):
        # Bandı hazırla: Girdi + sonuna boşluk sembolü (_) eklenir
        self.bant = list(plaka) + ['_']
        self.kafa_pozisyonu = 0
        self.mevcut_durum = 'q0'
        self.kabul_durumu = 'q_kabul'
        self.red_durumu = 'q_red'
        self.gecis_fonksiyonu = self._gecis_tablosunu_olustur()

    def _gecis_tablosunu_olustur(self):
        tablo = {}
        rakamlar = "0123456789"
        harfler = string.ascii_uppercase # A'dan Z'ye büyük harfler

        # q0: İlk karakter rakam olmalı
        for r in rakamlar:
            tablo[('q0', r)] = ('q1', r, 'R')
            
        # q1: İkinci karakter rakam olmalı
        for r in rakamlar:
            tablo[('q1', r)] = ('q2', r, 'R')
            
        # q2: Üçüncü karakter büyük harf olmalı
        for h in harfler:
            tablo[('q2', h)] = ('q3', h, 'R')
            
        # q3: Dördüncü karakter büyük harf olmalı
        for h in harfler:
            tablo[('q3', h)] = ('q4', h, 'R')
            
        # q4: Beşinci karakter rakam olmalı
        for r in rakamlar:
            tablo[('q4', r)] = ('q5', r, 'R')
            
        # q5: Altıncı karakter rakam olmalı
        for r in rakamlar:
            tablo[('q5', r)] = ('q6', r, 'R')
            
        # q6: Yedinci karakter rakam olmalı
        for r in rakamlar:
            tablo[('q6', r)] = ('q7', r, 'R')
            
        # q7: Bant bitmeli (Boşluk '_' okunmalı)
        tablo[('q7', '_')] = (self.kabul_durumu, '_', 'R')

        return tablo

    def adimi_yazdir(self, okunan, hareket):
        bant_str = "".join(self.bant)
        print(f"Durum: {self.mevcut_durum.ljust(5)} | Okunan: {okunan.ljust(2)} | "
              f"Hareket: {hareket} | Bant: {bant_str[:self.kafa_pozisyonu]}[{okunan}]{bant_str[self.kafa_pozisyonu+1:]}")

    def calistir(self):
        print("\n--- Turing Makinesi Simülasyonu Başlıyor ---")
        while self.mevcut_durum not in [self.kabul_durumu, self.red_durumu]:
            okunan_sembol = self.bant[self.kafa_pozisyonu]
            
            # Mevcut durum ve okunan sembol için bir geçiş var mı?
            gecis_anahtari = (self.mevcut_durum, okunan_sembol)
            
            if gecis_anahtari in self.gecis_fonksiyonu:
                yeni_durum, yazilan_sembol, hareket = self.gecis_fonksiyonu[gecis_anahtari]
                
                # Adımı ekrana yazdır
                self.adimi_yazdir(okunan_sembol, hareket)
                
                # Turing makinesini güncelle
                self.bant[self.kafa_pozisyonu] = yazilan_sembol
                self.mevcut_durum = yeni_durum
                
                if hareket == 'R':
                    self.kafa_pozisyonu += 1
                elif hareket == 'L':
                    self.kafa_pozisyonu -= 1
                    
                # Bant sonuna geldiysek bandı genişlet
                if self.kafa_pozisyonu == len(self.bant):
                    self.bant.append('_')
            else:
                # Geçerli bir geçiş yoksa reddet
                self.adimi_yazdir(okunan_sembol, "-")
                self.mevcut_durum = self.red_durumu

        print("-" * 45)
        if self.mevcut_durum == self.kabul_durumu:
            print("Sonuç: KABUL\n")
        else:
            print("Sonuç: RED\n")

# Ana Program
if __name__ == "__main__":
    while True:
        girdi = input("Lütfen kontrol edilecek plakayı girin (Çıkış için 'q'): ")
        if girdi.lower() == 'q':
            break
        
        tm = TuringMakinesi(girdi)
        tm.calistir()