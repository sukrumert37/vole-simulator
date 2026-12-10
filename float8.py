# 8 bitlik kayan nokta kodlama/çözme, 6 işlem kodu, taşma.
# Rolüm: C Kayan nokta ve test. Şükrü Mert YILANCIOĞLU
def byte_decoder(byte) :
    kaymisbyte = byte >> 4
    Excess4üs = kaymisbyte & 0b0111    
    üs = Excess4üs - 4
    mantis = byte & 0b1111
    isaretbiti = byte >> 7