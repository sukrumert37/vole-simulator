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


#Dışarıdan okunacak .txt dosyasının adını/yolunu (file_path) alıp belleğe yükleyen fonksiyon.
#Yeni program yüklemeden önce her iki bellek hücrelerinin içi tamamen sıfırlanmalı (yedek bellek dahil) ki önceki veriler ile karışmasın.
#memory=... yerine memory[:] kullanmamın nedeni mevcut listenin yerini değiştirmeden içindeki elemanları sıfırlamak.
def load_program(file_path):
    memory[:] = [0] * 256
    initial_memory[:] = [0] * 256
    errors = []


#Kullanıcı yanlış bir dosya girdiğinde programın çökmemesi için try içine yazdım.
#Dosyayı "r" yani okuma modunda açma nedenim işimiz bitince otomatik kapanması.
#Dosyadaki lineları 1'den başlayarak sıralandırdım.
#; işaretinden sonraki yazıları makine çalıştırmaz ve belleğe koymaz. O yüzden satırı ; işaretinden kesip 2 parçalı liste yaptım.
#Bize komutun sol tarafı lazım olduğu için [0] yazarak ilk parçayı aldım.
#Yorum satırını attıktan sonra kenarda boşluklar vardı onları temizlemek için line.strip() kullandım.
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            line_number = 0
            for line in file:
                line_number+=1
                if ";" in line:
                    line = line.split(";",1)[0]
                clean_line = line.strip()

                if not clean_line:
                    continue

#Satırda : yoksa (06 3280 gibi) hatayı errors listesine eklemeli ve sonraki satıra geçmeli.  
#Satır : işaretinden adres ve değer olarak ikiye ayrılmalı ve aradaki boşlukları temizlenmeli.


                if ":" not in clean_line:
                    errors.append(f"Line {line_number}: missing ':' in '{clean_line}'")
                    continue
                parts = clean_line.split(":", 1)
                address_string = parts[0].strip()
                value_string = parts[1].strip()


#Adres 2 basamaklı (00–FF) ve sadece geçerli hex karakterlerden oluşmuyorsa error verir ve sonraki satıra geçer.
#Değer 2 basamaklı ya da 4 basamaklı komut değilse veya içinde G gibi geçersiz bir harf varsa errors verir ve sonraki satıra geçer.
                if len(address_string) != 2 or not is_hexadecimal(address_string):
                    errors.append(f"Line {line_number}: invalid address in '{clean_line}'")
                    continue
                if len(value_string) not in (2,4) or not is_hexadecimal(value_string):
                    errors.append(f"Line {line_number}: invalid hex value '{clean_line}'")
                    continue


#Hex adresi tam sayıya çevirir:
                address = int(address_string, 16)

#Eğer komut 4 haneli ise 2 hücre kaplar. O yüzden FF (255) adresinde taşıp aşmadığına bakmalıyız.
                if len(value_string) == 4:
                    if address + 1 > 0xFF:
                        errors.append(f"Line {line_number}: instruction exceeds memory in '{clean_line}'")
                        continue


#Eğer komut taşmıyorsa ilk iki basamağı address'e son iki basamağı da address+1'e yazarız (hex olarak).
                    memory[address] = int(value_string[0:2], 16)
                    memory[address + 1] = int(value_string[2:4], 16)
                else:
                    memory[address] = int(value_string, 16)


#Eğer dosya bulunamazsa çökmeden hata mesajı verilmeli.
#Tüm errors ekrana yazılmalı.
    except FileNotFoundError:           
        print("LOAD ERRORS:")
        print(f"  File not found: '{file_path}'")
        print("1 error(s) found. Program not run.")     
        return False

    if len(errors) > 0:
        print("LOAD ERRORS:")
        for err in errors:
            print(f"  {err}")
        print(f"{len(errors)} error(s) found. Program not run.")
        return False

    
#Eğer her şey hatasız ise başlangıç belleğinin yedeğini alır.    
    initial_memory[:] = memory.copy()
    return True


