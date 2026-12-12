#import başka bir Python dosyasının içindeki fonksiyonları şu an yazdığın dosyaya dahil etmek için kullanılır.
import sys
import memory
import float8

#Bu fonksiyon kullanıcının terminale yazdığı komutları tek tek okuyup dosya adını, trace açık mı bilgisini ve başlangıç adresini çkartır.
#Args listesinin içi: ["program.txt", "--start", "20", "--trace"] şeklinde olur ama sırası böyle olmak zorunda değil. yani hepsinin bir indeksi var.
def parse_args(args):
    program_file = None
    trace = False
    start_pc = 0x00
    i = 0
    while i < len(args):
        arg = args[i]

#Eğer terminale --trace yazılmışsa True çevrilmeli.
        if arg == "--trace":
            trace = True

#Bir başlangıç adresi girilmiş mi diye kontrol edilmeli. Eğer girilmemişse 0x00 dan başlar.
#Ayrıca --start yazdığı halde adres yazılmamış olabilir onun kontrolünü yaptım.
        elif arg == "--start":
            if i+1 >= len(args):
                print("Error: --start requires a 2-digit hex address.")
                return None
            
#Eğer adres girildiyse doğru mu diye kontrol ettim. Değilse error vermeli.            
            start_str = args[i + 1]
            if len(start_str) != 2 or not memory.is_hexadecimal(start_str):
                print(f"Error: invalid --start address '{start_str}'.")
                return None
            
#Adres doğru ise PC o adresle başlar. hex çevrilir.
            start_pc = int(start_str, 16)
            i += 1

#Yanlış bir yazım varsa.
        elif arg.startswith("-"):
            print(f"Error: unknown option '{arg}'.")
            return None

#Başında - yoksa ve hala bir dosya adı girilmediyse girilen o kelime dosya adı olabilir.
        elif program_file is None:
            program_file = arg
        else:
            print(f"Error: unexpected argument '{arg}'.")
            return None
        i += 1

    if program_file is None:
        print("Usage: python vole.py <program_file> [--trace] [--start XY]")
        return None 
    return program_file,  trace, start_pc

#Komutlar için fonksiyon:
#Son iki basamağı yani x ve y birleştirip 1 baytlık sayı yapıcam.
def execute_memory_io(opcode, r, x, y, registers, output_lines):
    xy = (x*16) + y  #ondalık sistemde olsaydı x*10+y yapardık mantık aynı.

#R yazmacına XY bellek hücresindeki değeri yükle (LOAD) 
    if opcode == 0x01:
        registers[r] = memory.read_memory(xy)

#R yazmacına XY sayısını yükle (LOAD) 
    elif opcode == 0x2:
        registers[r] = xy

#R yazmacını XY bellek hücresine kaydet (STORE) 
    elif opcode == 0x3:
        memory.write_memory(xy, registers[r])

#R'ye, adresi S yazmacında bulunan bellek hücresindeki değeri yükle (LOAD) 
    elif opcode == 0xD:
        registers[r] = memory.read_memory(registers[y])

#R'yi, adresi S yazmacında bulunan bellek hücresine kaydet (STORE)
    elif opcode == 0xE:
        memory.write_memory(registers[y], registers[r])

#R yazmacını yazdır (OUTPUT).
    elif opcode == 0xF:
        value = registers[r]
        x_mode = y  #kafam karışmasın diye y'yi başka değişkene atadım.

    #X=0: iki onaltılık basamak hex olarak yazma      
        if x_mode == 0:
            hex_text = format(value, "02X")
            output_lines.append(hex_text)

    #X=1: işaretli onluk sayı. 
        elif x_mode == 1:
            if value >= 128:
                signed_value = value - 256
            else:
                signed_value = value
            output_lines.append(str(signed_value))    

    #X=2: ASCII karakter, 
        elif x_mode == 2:
            output_lines.append(chr(value))

    #X=3: kayan noktalı değer    
        elif x_mode == 3:
            output_lines.append(str(float8.byte_to_float(value)))


            