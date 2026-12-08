memory = [0] * 256
def load_program(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            pass 