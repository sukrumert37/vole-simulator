#Vole makinesinde 256 adet bellek hücresi vardır. Tüm hücreleri sıfır ile başlatmak için:
memory = [0] * 256
#programın çalışmaya başlamadan önceki halini saklamak için yedek listedir.
initial_memory = [0] * 256

#Metnin sadece geçerli hexadecimal karakterlerinden oluşup oluşmadığını ve boş olup olmadığını kontrol eden fonksiyon.
def is_hexadecimal(text):
    hexadecimal_chars = "0123456789ABCDEF"
    return len(text)>0 and all(ch in hexadecimal_chars for ch in text)


#Verilen bellek adresindeki değeri okumamıza yarar.  
#Hücre sayısı (0-255) arasında olduğu için sıfırdan küçük ya da 255den fazla değerler için hata vermeli.
def read_memory(address):
    if address<0x00 or address>0xFF:
        raise ValueError(f"Geçersiz bellek adresi:{address}.")
    return memory[address]


#Verilen adresdeki bellek hücresinin içine yeni birdeğer yazmak için kullanılır.
#Eğer yazılan adres yoksa ve değer 1 bayttan büyükse hata verir. 
def write_memory(address, value):
    if address<0x00 or address>0xFF:
        raise ValueError(f"Geçersiz bellek adresi:{address}")
    if value<0x00 or value>0xFF:
        raise ValueError(f"Geçersiz değer:{value}.")
    memory[address]=value


#Değeri değişen hücrelerin adresini bulan fonksiyon.
#Adresdeki değerin değiştiğini anlamak için yedek listedeki değer ile eşit mi diye bakmalıyız.
#Eğer eşit değil ise o adresdeki değer değişmiş demektir.
def get_changed_cells():
    changed=[]
    for address in range(0x00,0xFF+1):
        if memory[address] != initial_memory[address]:
            changed.append((address, memory[address]))
    return changed


