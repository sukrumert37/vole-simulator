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

def byte_coder(isaretbiti, üs, mantis) :
    #Fonksiyonun aldığı değerler sırası isaret biti, üs, mantis.
    #İşaret (1 bitlik) sadece 0 ya da 1 alabilir.
    #Üs yani gerçek üs, -4 ile 3 arası değerleri alabilir. -4 ve 3 dahil. Fonksiyonun kendisi gerçek üssü Excess-4'e çeviriyor.
    #Mantis (4 bitlik) 0000 (0) ile 1111 (15) arasındaki değerleri alabilir. Sınırlar dahil.
    #Fonksiyon 8 bitlik bayt döndürüyor. Döndürülen bu bayt 0 ile 255 arası tam sayı. 0 ve 255 dahil.
    Excess4üs = üs + 4
    itilmis_isaret_biti = isaretbiti << 7
    yeniExcess4üs = Excess4üs << 4
    return itilmis_isaret_biti | yeniExcess4üs | mantis