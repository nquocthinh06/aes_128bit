# AES-128 MANUAL IMPLEMENTATION - HOÀN TOÀN THỦ CÔNG
# Bài tập 1: Thực hành tính toán mã hóa AES-128
# Sinh viên: Nguyen Quoc Thinh - Mã số: 72



S_BOX = [
    0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0, 0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
    0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
    0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0, 0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
    0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
    0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5, 0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
    0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
    0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c, 0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
    0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
    0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e, 0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
    0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16
]


RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1b, 0x36]


MIX_COLUMNS_MATRIX = [
    [0x02, 0x03, 0x01, 0x01],
    [0x01, 0x02, 0x03, 0x01],
    [0x01, 0x01, 0x02, 0x03],
    [0x03, 0x01, 0x01, 0x02]
]


PLAINTEXT = "TGIAOTHONGVANTAI"
SECRET_KEY = "NguyenQuocThinh7"

def string_to_matrix(text):
    if len(text) != 16:
        raise ValueError("Chuỗi phải có đúng 16 ký tự")
    
    matrix = [[0 for _ in range(4)] for _ in range(4)]
    for i in range(16):
        row = i % 4
        col = i // 4
        matrix[row][col] = ord(text[i])
    
    return matrix

def print_matrix(matrix, title="Ma trận"):
    print(f"\n{title}:")
    for row in range(4):
        hex_row = []
        for col in range(4):
            hex_row.append(f"{matrix[row][col]:02x}")
        print(" ".join(hex_row))

def copy_matrix(matrix):
    return [[matrix[i][j] for j in range(4)] for i in range(4)]

def sub_bytes(state):
    for i in range(4):
        for j in range(4):
            state[i][j] = S_BOX[state[i][j]]
    return state

def shift_rows(state):

    
    for i in range(1, 4):
        temp = state[i][:i]
        state[i] = state[i][i:] + temp
    
    return state

def gf_multiply(a, b):
    result = 0
    for _ in range(8):
        if b & 1:
            result ^= a
        high_bit = a & 0x80
        a <<= 1
        if high_bit:
            a ^= 0x1b
        b >>= 1
    return result & 0xff

def mix_columns(state):
    for col in range(4):

        column = [state[row][col] for row in range(4)]
        

        new_column = []
        for row in range(4):
            result = 0
            for k in range(4):
                result ^= gf_multiply(MIX_COLUMNS_MATRIX[row][k], column[k])
            new_column.append(result)
        

        for row in range(4):
            state[row][col] = new_column[row]
    
    return state

def add_round_key(state, round_key):
    for i in range(4):
        for j in range(4):
            state[i][j] ^= round_key[i][j]
    return state


def rot_word(word):
    return word[1:] + [word[0]]

def sub_word(word):
    return [S_BOX[byte] for byte in word]

def key_expansion(key_string):
    if len(key_string) != 16:
        raise ValueError("Khóa phải có đúng 16 ký tự cho AES-128")
    
    key_matrix = string_to_matrix(key_string)
    round_keys = [key_matrix]
    

    w = []
    for col in range(4):
        word = [key_matrix[row][col] for row in range(4)]
        w.append(word)
    
    for i in range(4, 44):
        temp = w[i-1][:]
        
        if i % 4 == 0:
            temp = rot_word(temp)
            temp = sub_word(temp)
            temp[0] ^= RCON[(i // 4) - 1]
        new_word = []
        for j in range(4):
            new_word.append(temp[j] ^ w[i-4][j])
        
        w.append(new_word)
    

    for round_num in range(1, 11):
        key_matrix = [[0 for _ in range(4)] for _ in range(4)]
        for col in range(4):
            word_index = round_num * 4 + col
            for row in range(4):
                key_matrix[row][col] = w[word_index][row]
        round_keys.append(key_matrix)
    
    return round_keys



def aes_encrypt_manual(plaintext, key):
    if len(plaintext) != 16 or len(key) != 16:
        raise ValueError("Cả plaintext và key phải có đúng 16 ký tự")
    

    state = string_to_matrix(plaintext)
    print("=== QUÁ TRÌNH MÃ HÓA AES-128 THỦ CÔNG ===")
    print(f"Bản rõ: {plaintext}")
    print(f"Khóa: {key}")
    print_matrix(state, "Ma trận trạng thái ban đầu")
    
    print("\n=== MỞ RỘNG KHÓA ===")
    round_keys = key_expansion(key)
    

    for i, round_key in enumerate(round_keys):
        print_matrix(round_key, f"Khóa vòng K{i}")
    
    intermediate_states = []
    
    # Vòng ban đầu: AddRoundKey với K0
    print("\n=== CÁC VÒNG MÃ HÓA ===")
    state = add_round_key(copy_matrix(state), round_keys[0])
    print_matrix(state, "Sau AddRoundKey ban đầu (K0)")
    

    for round_num in range(1, 10):
        print(f"\n--- Vòng {round_num} ---")
        
        # SubBytes
        state = sub_bytes(copy_matrix(state))
        print_matrix(state, f"Sau SubBytes (Vòng {round_num})")
        
        # ShiftRows
        state = shift_rows(copy_matrix(state))
        print_matrix(state, f"Sau ShiftRows (Vòng {round_num})")
        
        # MixColumns
        state = mix_columns(copy_matrix(state))
        print_matrix(state, f"Sau MixColumns (Vòng {round_num})")
        
        # AddRoundKey
        state = add_round_key(copy_matrix(state), round_keys[round_num])
        print_matrix(state, f"M{round_num} - Sau AddRoundKey K{round_num}")
        
        intermediate_states.append(copy_matrix(state))
    
    # Vòng 10: Vòng cuối (không có MixColumns)
    print(f"\n--- Vòng 10 (Cuối cùng) ---")
    
    # SubBytes
    state = sub_bytes(copy_matrix(state))
    print_matrix(state, "Sau SubBytes (Vòng 10)")
    
    # ShiftRows
    state = shift_rows(copy_matrix(state))
    print_matrix(state, "Sau ShiftRows (Vòng 10)")
    
    state = add_round_key(copy_matrix(state), round_keys[10])
    print_matrix(state, "M10 - BẢN MÃ CUỐI CÙNG")
    
    intermediate_states.append(copy_matrix(state))
    
    return state, intermediate_states, round_keys



def main():
    
    try:
        final_state, intermediate_states, round_keys = aes_encrypt_manual(PLAINTEXT, SECRET_KEY)
        
        print("\n" + "="*60)
        print("TÓM TẮT KẾT QUẢ MÃ HÓA")
        print("="*60)
        print(f"Bản rõ gốc: {PLAINTEXT}")
        print(f"Khóa bí mật: {SECRET_KEY}")
        print_matrix(round_keys[10], "Khóa vòng cuối cùng (K10)")
        print_matrix(final_state, "Bản mã cuối cùng (M10)")
        
        hex_output = ""
        for col in range(4):
            for row in range(4):
                hex_output += f"{final_state[row][col]:02x}"
        print(f"Bản mã (Hex): {hex_output}")
        
        print("\n" + "="*60)
        print("KẾT QUẢ CUỐI CÙNG")
        print("="*60)
        
        print("Khóa vòng cuối cùng (K10):")
        for row in range(4):
            hex_row = [f"{round_keys[10][row][col]:02x}" for col in range(4)]
            print(" ".join(hex_row))
        
        print(f"\nBản mã cuối cùng (M10):")
        for row in range(4):
            hex_row = [f"{final_state[row][col]:02x}" for col in range(4)]
            print(" ".join(hex_row))
            
        print(f"\nDữ liệu đầu vào:")
        print(f"Plaintext ASCII: {[ord(c) for c in PLAINTEXT]}")
        print(f"Key ASCII: {[ord(c) for c in SECRET_KEY]}")
        
        print(f"\nPlaintext Hex: {' '.join([f'{ord(c):02x}' for c in PLAINTEXT])}")
        print(f"Key Hex: {' '.join([f'{ord(c):02x}' for c in SECRET_KEY])}")
        
    except Exception as e:
        print(f"Lỗi trong quá trình mã hóa: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()