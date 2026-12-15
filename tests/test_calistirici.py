# Dosyanın amacı tests/ klasöründeki test programlarını vole.py ile çalıştırıp beklenen çıktıyla karşılaştırmasıdır.
# Program dosyası ve beklenen çıktı dosyası tests/ klasöründe ve aynı adla başlıyor; bu dosya beklenen çıktı dosyasının sonuna _expected ekliyor.
# Testleri kendimiz çalıştırıp çıktıya bakmak yerine bu dosya ile otomatik yapıyoruz
# python tests/test_calistirici.py komutu ile çalışıyor.
# vole.py'nin bulunduğu klasörde çalışıyor.
# Testler --trace olmadan çalıştırılıyor. Baştaki ve sondaki boşluklar yok sayılıyor.
# Rolüm: C Kayan nokta ve test. Şükrü Mert YILANCIOĞLU
import subprocess
import sys
import os
for dosya_adi in os.listdir("tests") :
    if dosya_adi.endswith(".txt") and not dosya_adi.endswith("_expected.txt") :
        yeni_dosya_adi = dosya_adi.replace(".txt", "_expected.txt")
        dosya_yolu = os.path.join("tests", dosya_adi)
        sonuc = subprocess.run( [sys.executable, "vole.py", dosya_yolu] , capture_output=True, text=True)
        beklenen_yol = os.path.join("tests", yeni_dosya_adi)
        if not os.path.exists(beklenen_yol):
            print(f"{yeni_dosya_adi} dosyasi eksik")
        else:
            with open(beklenen_yol, encoding="utf-8") as f:    
                beklenen_cikti = f.read()
            if sonuc.stdout.strip() == beklenen_cikti.strip() :
                print(f"Sonuc {dosya_adi} testi gecti")
            else:
                print(f"Sonuc {dosya_adi} testi gecemedi")                    