# Tasarım Kararları


## Opcode 6: add_float8 (C ↔ B)
- Fonksiyon float8.py dosyasında, adı add_float8.
- Register'lardan gelen, 0–255 arası iki bayt alıyor.
- Kayan nokta biçiminde 0-255 arası bayt döndürüyor.
- Taşmada None döndürüyor.
- Alt taşmada 0 döndürüyor. Program durmuyor.
- Fonksiyon ekrana yazdırmıyor ve register'lara dokunmuyor.


## Taşma ve durma (B ↔ ana çalıştırıcı)
- CPU, add_float8'den gelen sonucu "is None" ile kontrol ediyor.
- CPU None'ı görünce halt_reason'a "FLOAT OVERFLOW" yazıyor ve çalışmayı durduruyor.
- Mesajı ve son durumu vole.py dosyası yazdırıyor.
- Taşmada sonuç register'a yazılmaz; hedef register önceki değerini korur.

## X=3 çıktısı: byte_to_float (C ↔ A)
- byte_to_float fonksiyonu float8.py dosyasının içinde bulunuyor.
- byte_to_float fonksiyonu 0-255 arası bir tane byte alıyor ve işlemler sonucu float döndürüyor.
- vole.py, str() ile byte_to_float fonksiyonunun döndürdüğü değeri yazdırıyor.
- Float burada sadece X=3 yazdırması için kullanılıyor.

## Komut satırı
- `python vole.py <program_dosyası> [--trace] [--start XY]`
- vole.py çıktıyı sadece ekrana (print / stdout) yazdırıyor, ayrı dosya oluşturmuyor.

## Videoda olmayan durumlar (varsayımlar)
- X=3: Python'un varsayılan biçimi kullanılıyor (2.0). Gerekirse tek satırla değişir.
- FLOAT OVERFLOW: HALT satırıyla aynı kalıp. FLOAT OVERFLOW at PC=XY after N steps.

## Testler
- Her üye kendi konusundan 2 test programı yazıyor (toplam en az 6). Beklenen çıktılar elle hesaplanıyor.
- A: bellek, veri ve çıktı. B: döngüler, atlamalar, ikiye tümleyen. C: kayan nokta.
- C rolü ayrıca otomatik test çalıştırıcıyı ve ekibin test raporunu hazırlıyor.
- Test çalıştırıcı, vole.py'nin ekran çıktısını yakalayıp beklenen çıktıyla karşılaştırıyor.

## Bilinen sınırlamalar
- add_float8'te farklı işaretli sayılar hizalanırken düşük bitler kaybolabilir; bazı çıkarma sonuçları tam doğru olmayabilir.

## Açık sorular
- Opcode 6, TRACE'te nasıl görünecek? Cevaplaması gereken = Sude.