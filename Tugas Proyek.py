# input jumlah hari
x = int(input("Masukkan jumlah hari: "))

# hitung tahun
tahun = x // 365
sisa = x % 365

# hitung bulan
bulan = sisa // 30
hari = sisa % 30

# output 
print("Hasil konversi:")
print("Tahun :", tahun)
print("Bulan :", bulan)
print("Hari :", hari)