# Variabel dasar
var_int = 10
var_float = 15.5
var_str = "Halo"
var_list = [1, 2, 3]

print("Tipe var_int:", type(var_int))       # <class 'int'>
print("Tipe var_float:", type(var_float))   # <class 'float'>
print("Tipe var_str:", type(var_str))       # <class 'str'>
print("Tipe var_list:", type(var_list))     # <class 'list'>

# List belanja
belanja = ["beras", "minyak", "telur"]
print("List belanja awal:", belanja)

belanja.append("gula")
belanja.append("kopi")
print("List belanja setelah ditambah:", belanja)

print("Semua item belanja:")
for item in belanja:
    print("-", item)

# Harga belanjaan (FIX: tambahkan dictionary)
harga_belanja = {
    "beras": 12000,
    "minyak": 20000,
    "telur": 18000,
    "gula": 15000,
    "kopi": 25000
}

total_harga = sum(harga_belanja.values())
print("Harga belanjaan per item:")
for item, harga in harga_belanja.items():
    print(f"{item}: {harga}")
print("Total harga belanjaan:", total_harga)
print("\n")

# Fungsi hitung persegi panjang
def hitung_persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

p = 10
l = 5
luas, keliling = hitung_persegi_panjang(p, l)
print(f"Luas persegi panjang dengan panjang={p} dan lebar={l} adalah {luas}")
print(f"Keliling persegi panjang dengan panjang={p} dan lebar={l} adalah {keliling}")
print("\n")

# Input usia
try:
    usia = int(input("Masukkan usia Anda: "))

    if 0 <= usia <= 13:
        kategori = "Anak"
    elif 14 <= usia <= 24:
        kategori = "Remaja"
    elif 25 <= usia <= 49:
        kategori = "Dewasa"
    elif usia >= 50:
        kategori = "Lansia"
    else:
        kategori = "Usia tidak valid"

    print(f"Kategori usia Anda adalah: {kategori}")
except ValueError:
    print("Input harus berupa angka!")