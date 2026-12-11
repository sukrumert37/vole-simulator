# BIL101 Vole Makinesi Simülatörü - Rol B (CPU Çekirdeği) - Sude Nur Çakır


def clamp_byte(value):
    # 8 bitlik değeri 0..255 bayt aralığında tutar
    return value & 0xFF


def byte_to_signed(byte_value):
    # 8 bitlik ikiye tümleyen baytı işaretli tam sayıya (-128..127) çevirir
    clean_byte = clamp_byte(byte_value)
    if clean_byte >= 128:
        return clean_byte - 256
    return clean_byte


def signed_to_byte(signed_int):
    # İşaretli tam sayıyı 8 bitlik ikiye tümleyen bayt karşılığına (0..255) çevirir
    return clamp_byte(signed_int)
def add_float8(byte_s, byte_t):
    # Geçici test fonksiyonu: gerçek float8.py hazır olana kadar hata vermeden çalışmasını sağlar
    return clamp_byte(byte_s + byte_t)

class VoleCPU:
    def __init__(self):
        self.registers = [0] * 16  # Yazmaçlar: R0 (indeks 0) .. RF (indeks 15)
        self.program_counter = 0x00  # Komut sayacı (PC): 1 baytlık adres (00..FF)
        self.instruction_register = 0x0000  # Komut yazmacı (IR): işlenen 2 baytlık komut
        self.halted = False  # İşlemcinin durup durmadığını tutar
        self.halt_reason = None  # Durma nedenini tutar
        self.step_count = 0  # Çalıştırılan adım sayacı

    def step(self, memory):
        # İşlemci zaten durduysa işlem yapmaz
        if self.halted:
            return

        # 1000 adımlık güvenlik sınırını kontrol eder
        if self.step_count >= 1000:
            self.halted = True
            self.halt_reason = "STEP LIMIT REACHED"
            return

        # GETİR (FETCH): PC ve PC+1 adreslerinden 2 baytlık (16 bit) komutu okur
        high_byte = clamp_byte(memory.read_memory(self.program_counter))
        low_byte = clamp_byte(memory.read_memory(clamp_byte(self.program_counter + 1)))
        instruction = (high_byte << 8) | low_byte

        # IR yazmacını günceller ve PC değerini 2 bayt ilerletir
        self.instruction_register = instruction
        self.program_counter = clamp_byte(self.program_counter + 2)

        # ÇÖZ (DECODE): 16 bitlik komutu alanlarına ayırır
        opcode = (instruction >> 12) & 0xF
        reg_1 = (instruction >> 8) & 0xF
        reg_2 = (instruction >> 4) & 0xF  # İkinci yazmaç alanı (S)
        reg_3 = instruction & 0xF         # Üçüncü yazmaç alanı (T)
        lower_eight_bits = instruction & 0xFF

        # ÇALIŞTIR (EXECUTE): 1, 2, 3 ve C komutları
        if opcode == 0x1:
            # 1RXY: bellek[XY] değerini okur ve registers[R] yazmacına yükler
            self.registers[reg_1] = clamp_byte(memory.read_memory(lower_eight_bits))
        elif opcode == 0x2:
            # 2RXY: XY değerini doğrudan registers[R] yazmacına yükler
            self.registers[reg_1] = clamp_byte(lower_eight_bits)
        elif opcode == 0x3:
            # 3RXY: registers[R] değerini bellek[XY] adresine yazar
            memory.write_memory(lower_eight_bits, clamp_byte(self.registers[reg_1]))
        elif opcode == 0x4:
            # 40RS: reg_3 yazmacındaki değeri reg_2 yazmacına kopyalar
            self.registers[reg_2] = clamp_byte(self.registers[reg_3])
        elif opcode == 0x5:
            # 5RST: reg_2 ve reg_3 yazmaçlarındaki işaretli sayıları toplayıp reg_1 yazmacına yazar
            val_s = byte_to_signed(self.registers[reg_2])
            val_t = byte_to_signed(self.registers[reg_3])
            self.registers[reg_1] = signed_to_byte(val_s + val_t)
        elif opcode == 0x6:
            # 6RST: float8.py içindeki toplama fonksiyonunu çağırır; taşmada (None) CPU'yu durdurur
            encoded_result = add_float8(self.registers[reg_2], self.registers[reg_3])
            if encoded_result is None:
                self.halted = True
                self.halt_reason = "FLOAT OVERFLOW"
            else:
                self.registers[reg_1] = clamp_byte(encoded_result)
        elif opcode == 0x7:
            # 7RST: reg_2 ve reg_3 yazmaçlarına bitsel OR uygular ve sonucu reg_1 yazmacına yazar
            self.registers[reg_1] = clamp_byte(self.registers[reg_2] | self.registers[reg_3])
        elif opcode == 0x8:
            # 8RST: reg_2 ve reg_3 yazmaçlarına bitsel AND uygular ve sonucu reg_1 yazmacına yazar
            self.registers[reg_1] = clamp_byte(self.registers[reg_2] & self.registers[reg_3])
        elif opcode == 0x9:
            # 9RST: reg_2 ve reg_3 yazmaçlarına bitsel XOR uygular ve sonucu reg_1 yazmacına yazar
            self.registers[reg_1] = clamp_byte(self.registers[reg_2] ^ self.registers[reg_3])
        elif opcode == 0xA:
            # AR0X: registers[reg_1] değerini reg_3 bit sağa döndürür
            shift = reg_3 % 8
            val = clamp_byte(self.registers[reg_1])
            rotated = ((val >> shift) | (val << (8 - shift))) if shift > 0 else val
            self.registers[reg_1] = clamp_byte(rotated)
        elif opcode == 0xB:
            # BRXY: registers[reg_1] değeri registers[0] ile eşitse PC değerini lower_eight_bits yapar
            if self.registers[reg_1] == self.registers[0]:
                self.program_counter = clamp_byte(lower_eight_bits)
        elif opcode == 0xC:
            # C000: işlemciyi durdurur
            self.halted = True
            self.halt_reason = "HALT"
        else:
            # Tanımsız komut kodunda işlemciyi durdurur
            self.halted = True
            self.halt_reason = f"INVALID OPCODE: {opcode:X}"

        self.step_count += 1
        
