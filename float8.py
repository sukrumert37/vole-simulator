# 8 bitlik kayan nokta kodlama/çözme, 6 işlem kodu, taşma.
# Rolüm: C Kayan nokta ve test. Şükrü Mert YILANCIOĞLU
def byte_decoder(byte) :
    #Fonksiyonun döndürme sırası isaret biti, üs, mantis.
    #İşaret (1 bitlik) sadece 0 ya da 1 alabilir.
    #Üs (3 bitlik) -4 ile 3 arasındaki değerleri alabilir. -4 ve 3 dahil.
    #Mantis (4 bitlik) 0000 (0) ile 1111 (15) arasındaki değerleri alabilir. Sınırlar dahil.
    kaymisbyte = byte >> 4
    Excess4üs = kaymisbyte & 0b0111    
    üs = Excess4üs - 4
    mantis = byte & 0b1111
    isaretbiti = byte >> 7
    return isaretbiti, üs, mantis

def byte_coder(isaretbiti, üs, virgül_belirteci, mantis) :
    #Fonksiyonun aldığı değerler sırası isaret biti, üs, virgül belirteci ve mantis.
    #İşaret (1 bitlik) sadece 0 ya da 1 alabilir.
    #Girilen üs bilgisi herhangi bir tam sayı olabilir. Sınırların kontrolü fonksiyonda yapılıyor. Fonksiyonun kendisi gerçek üssü Excess-4'e çeviriyor.
    #Mantisin bit sayısı herhangi bir tam sayı değeri olabilir. Fonksiyon kesme işlemi ile mantis'i 4 bite çeviriyor.
    #Fonksiyon 8 bitlik bayt döndürüyor. Döndürülen bu bayt 0 ile 255 arası tam sayı. 0 ve 255 dahil.
    #Virgül en soldaki 1'in hemen solundayken virgül_belirteci = 0. Virgül sola kaydıkça 1 artar, sağa kaydıkça 1 azalır.
    #Mantis 0 ise return 0.
    #Üsde alt taşma olursa fonksiyon 0 döndürüyor, üst taşma olursa None döndürüyor.
    if mantis == 0 :
        return 0
    yeni_üs = üs - virgül_belirteci
    if yeni_üs > 3 :
        return None
    elif yeni_üs < -4 :
        return 0

    bit_uzunlugu = mantis.bit_length()
    if bit_uzunlugu > 4 :
        yeni_mantis = mantis >> bit_uzunlugu-4
    elif bit_uzunlugu < 4 :
        yeni_mantis = mantis << 4-bit_uzunlugu
    else :
        yeni_mantis = mantis    
             
    Excess4üs = yeni_üs + 4
    itilmis_isaret_biti = isaretbiti << 7
    yeniExcess4üs = Excess4üs << 4
    return itilmis_isaret_biti | yeniExcess4üs | yeni_mantis

def byte_to_float(byte):
    #Fonksiyon 0 ile 255 byte arası değerler alıyor. 0 ve 255 dahil. Fonksiyon baytı float'a çevirip döndürüyor.
    #Float sadece F komutunda x=3 yazdırılması için kullanılıyor. add_float8 fonksiyonunda float kullanılmıyor.
    #İşaret biti 1 olan sıfırda -0.0 döndürüyor.
    isaretbiti, üs, mantis = byte_decoder(byte)
    mantis_deger = mantis / 16
    yeni_deger = mantis_deger * 2**üs
    if isaretbiti == 1 :
        yeni_deger = -1 * yeni_deger

    return yeni_deger    

def add_float8(byte_s, byte_t) :
    # Opcode 6, iki tane kayan nokta baytını topluyor.
    # 0 ile 255 bayt arası iki bayt alıyor. 0 ve 255 dahil.
    # Sonuç olarak baytı döndürüyor. Taşmada None, alt taşmada 0 döndürüyor.
    # Baytları çözüyor, üsleri hizalıyor, işarete göre toplama ya da çıkarma yapıyor ve sonucu byte_coder ile bayta çeviriyor.
    # Bu fonksiyon float kullanmıyor.
    yeni_s_isaretbiti, yeni_s_üs, yeni_s_mantis = byte_decoder(byte_s) 
    yeni_t_isaretbiti, yeni_t_üs, yeni_t_mantis = byte_decoder(byte_t)
    hizalanmis_s_mantis = yeni_s_mantis
    hizalanmis_t_mantis = yeni_t_mantis
    ortak_üs = yeni_s_üs
    if yeni_s_üs < yeni_t_üs :
        hizalanmis_s_mantis = yeni_s_mantis >> (yeni_t_üs - yeni_s_üs)
        ortak_üs = yeni_t_üs
    elif yeni_s_üs > yeni_t_üs :
        hizalanmis_t_mantis = yeni_t_mantis >> (yeni_s_üs - yeni_t_üs)
        ortak_üs = yeni_s_üs
    ortak_isareti = yeni_s_isaretbiti
    if yeni_s_isaretbiti == yeni_t_isaretbiti :
        mantis_toplam = hizalanmis_t_mantis + hizalanmis_s_mantis
        toplam_isareti = ortak_isareti
    else:
        if hizalanmis_s_mantis > hizalanmis_t_mantis :
            mantis_toplam = (hizalanmis_s_mantis - hizalanmis_t_mantis)
            toplam_isareti = yeni_s_isaretbiti
        elif hizalanmis_s_mantis < hizalanmis_t_mantis :
            mantis_toplam = (hizalanmis_t_mantis - hizalanmis_s_mantis)
            toplam_isareti = yeni_t_isaretbiti      
        else :
            mantis_toplam = 0
            toplam_isareti = 0
    virgül_belirteci = 4 - mantis_toplam.bit_length()
    fonksiyon_sonucu = byte_coder(toplam_isareti, ortak_üs, virgül_belirteci, mantis_toplam)
    return fonksiyon_sonucu
            