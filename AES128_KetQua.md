# BÀI TẬP 1: THỰC HÀNH TÍNH TOÁN MÃ HÓA AES-128

**Sinh viên:** Nguyễn Quốc Thịnh
**Mã số:** 052206007772 

## DỮ LIỆU ĐẦU VÀO

- **Plaintext:** `TGIAOTHONGVANTAI` (16 ký tự = 128 bit)
- **Secret Key:** `NguyenQuocThinh7` (16 ký tự = 128 bit)

### Chuyển đổi ASCII sang Hex:
- **Plaintext Hex:** `54 47 49 41 4f 54 48 4f 4e 47 56 41 4e 54 41 49`
- **Key Hex:** `4e 67 75 79 65 6e 51 75 6f 63 54 68 69 6e 68 37`

---

## KẾT QUẢ:

### Câu 1: Xác định chính xác giá trị của khóa vòng cuối cùng (K10)

**Đáp án:**
```
83 3f c0 a6
4f a7 54 7a
56 c5 b2 de
2a cb a8 79
```

### Kết quả mã hóa cuối cùng (M10 - Ciphertext):
```
f3 9d f7 f8
ca 5a 6f 1d
bf a7 8a f8
b5 c5 b2 94
```

**Ciphertext (Hex):** `f3cabfb59d5aa7c5f76f8ab2f81df894`
---


## CHI TIẾT QUÁ TRÌNH MÃ HÓA

### Ma trận trạng thái ban đầu:
```
54 4f 4e 4e
47 54 47 54
49 48 56 41
41 4f 41 49
```

### Tất cả các khóa vòng (K0 - K10):

**K0 (Khóa ban đầu):**
```
4e 65 6f 69
67 6e 63 6e
75 51 54 68
79 75 68 37
```

**K1:**
```
d0 b5 da b3
22 4c 2f 41
ef be ea 82
80 f5 9d aa
```

**K2:**
```
51 e4 3e 8d
31 7d 52 13
43 fd 17 95
ed 18 85 2f
```

**K3:**
```
28 cc f2 7f
1b 66 34 27
56 ab bc 29
b0 a8 2d 02
```

**K4:**
```
ec 20 d2 ad
be d8 ec cb
21 8a 36 1f
62 ca e7 e5
```

**K5:**
```
e3 c3 11 bc
7e a6 4a 81
f8 72 44 5b
f7 3d da 3f
```

**K6:**
```
cf 0c 1d a1
47 e1 ab 2a
8d ff bb e0
92 af 75 4a
```

**K7:**
```
6a 66 7b da
a6 47 ec c6
5b a4 1f ff
a0 0f 7a 30
```

**K8:**
```
5e 38 43 99
b0 f7 1b dd
5f fb e4 1b
f7 f8 82 b2
```

**K9:**
```
84 bc ff 66
1f e8 f3 2e
68 93 77 6c
19 e1 63 d1
```

**K10 (Khóa vòng cuối):**
```
83 3f c0 a6
4f a7 54 7a
56 c5 b2 de
2a cb a8 79
```

### Các trạng thái sau mỗi vòng (M1 - M10):

**M1 (Sau vòng 1):**
```
90 9c cb 83
f1 36 6f 3a
2d 35 c1 be
77 5c f1 d7
```

**M2 (Sau vòng 2):**
```
e8 fb 09 81
dd f4 6f a6
c4 c8 fd 17
2c 96 68 6e
```

**M3 (Sau vòng 3):**
```
14 b0 10 92
86 58 c9 d4
60 64 0a e0
c8 03 2d b5
```

**M4 (Sau vòng 4):**
```
0f 80 2e 64
ec 4e a6 11
1b 4a 82 e1
cb 0f cc 98
```

**M5 (Sau vòng 5):**
```
2b c9 37 ee
25 2f f8 6f
4d 51 28 bc
dd 93 48 74
```

**M6 (Sau vòng 6):**
```
af ca ee 33
52 d0 98 46
ac f1 2b b8
84 6e 28 78
```

**M7 (Sau vòng 7):**
```
45 77 cb d2
8b 54 47 c9
74 af ee 39
c9 07 ec a7
```

**M8 (Sau vòng 8):**
```
96 fd 56 18
ba b2 cd 57
a5 f6 4d 28
f5 ef 7d b5
```

**M9 (Sau vòng 9):**
```
d0 1a b2 9d
0a 67 21 49
76 23 eb ab
d7 43 53 6e
```

**M10 (Kết quả cuối cùng - Ciphertext):**
```
f3 9d f7 f8
ca 5a 6f 1d
bf a7 8a f8
b5 c5 b2 94
```

---

## QUÁ TRÌNH THỰC HIỆN

### Bước 1: Chuyển đổi dữ liệu
Chuyển đổi plaintext và key từ ASCII sang hexadecimal  
Tạo ma trận trạng thái 4x4

### Bước 2: Sinh khóa (Key Expansion)
Từ khóa ban đầu K0, tạo ra 10 khóa vòng K1-K10  
Sử dụng RotWord, SubWord, và RCON

### Bước 3: Mã hóa (Encryption Process)
**Vòng ban đầu:** AddRoundKey với K0  
**Vòng 1-9:** SubBytes → ShiftRows → MixColumns → AddRoundKey  
**Vòng 10:** SubBytes → ShiftRows → AddRoundKey (không MixColumns)

- **Khóa vòng cuối cùng (K10):** `83 3f c0 a6 4f a7 54 7a 56 c5 b2 de 2a cb a8 79`
- **Bản mã cuối cùng (M10):** `f3 9d f7 f8 ca 5a 6f 1d bf a7 8a f8 b5 c5 b2 94`
- **Ciphertext (Hex):** `f3cabfb59d5aa7c5f76f8ab2f81df894`