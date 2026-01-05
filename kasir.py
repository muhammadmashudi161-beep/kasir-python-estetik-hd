import datetime

# --- PENGATURAN WARNA (ANSI Escape Codes) ---
HIJAU = '\033[92m'
KUNING = '\033[93m'
BIRU = '\033[94m'
MERAH = '\033[91m'
BOLD = '\033[1m'
END = '\033[0m'

def cetak_garis():
    print(BIRU + "=" * 45 + END)

# --- MULAI PROGRAM ---
print(f"\n{BOLD}{KUNING}  ✨ TOKO SERBA ADA DIGITAL ✨ {END}")
print(f"{BIRU}       {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}{END}")
cetak_garis()

keranjang = []

while True:
    nama_barang = input(f"{BOLD}Nama Barang  :{END} ")
    if nama_barang.lower() == 'selesai':
        break
    
    try:
        harga = int(input(f"{BOLD}Harga Satuan :{END} Rp "))
        jumlah = int(input(f"{BOLD}Jumlah Beli  :{END} "))
    except ValueError:
        print(f"{MERAH}❌ Input harus angka! Ulangi. {END}")
        continue
        
    total_harga = harga * jumlah
    keranjang.append({
        "nama": nama_barang,
        "harga": harga,
        "jumlah": jumlah,
        "total": total_harga
    })
    
    print(f"{HIJAU}✅ Tersimpan!{END} (Ketik 'selesai' jika sudah)")
    print("-" * 20)

# --- CETAK STRUK ESTETIK ---
print("\n")
cetak_garis()
print(f"{BOLD}{KUNING}            STRUK PEMBAYARAN            {END}")
cetak_garis()

# Header Tabel
print(f"{BOLD}{'Barang':<15} {'Qty':<5} {'Harga':<10} {'Total':<10}{END}")
print("-" * 45)

grand_total = 0
for item in keranjang:
    print(f"{item['nama']:<15} {item['jumlah']:<5} {item['harga']:<10} {item['total']:<10}")
    grand_total += item['total']

cetak_garis()
print(f"{BOLD}TOTAL BELANJA : {HIJAU}Rp {grand_total:,}{END}")
print(f"{BOLD}METODE BAYAR  : {BIRU}QRIS / CASH{END}")
cetak_garis()
print(f"{KUNING}     Terima Kasih Telah Berbelanja!     {END}")
cetak_garis()

import datetime

# --- PENGATURAN WARNA ---
HIJAU = '\033[92m'
KUNING = '\033[93m'
BIRU = '\033[94m'
MERAH = '\033[91m'
BOLD = '\033[1m'
END = '\033[0m'

def cetak_garis():
    print(BIRU + "=" * 45 + END)

print(f"\n{BOLD}{KUNING}  ✨ TOKO DIGITAL PRO ✨ {END}")
print(f"{BIRU}       {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}{END}")
cetak_garis()

keranjang = []

while True:
    nama_barang = input(f"{BOLD}Nama Barang  :{END} ")
    if nama_barang.lower() == 'selesai':
        break
    
    try:
        harga = int(input(f"{BOLD}Harga Satuan :{END} Rp "))
        jumlah = int(input(f"{BOLD}Jumlah Beli  :{END} "))
    except ValueError:
        print(f"{MERAH}❌ Input harus angka! {END}")
        continue
        
    total_item = harga * jumlah
    keranjang.append({"nama": nama_barang, "harga": harga, "jumlah": jumlah, "total": total_item})
    print(f"{HIJAU}✅ Tersimpan!{END} (Ketik 'selesai' jika sudah)")
    print("-" * 20)

# --- HITUNG TOTAL & DISKON ---
total_sebelum_diskon = sum(item['total'] for item in keranjang)
diskon = 0

# LOGIKA DISKON: Jika total > 100.000, diskon 10%
if total_sebelum_diskon > 100000:
    diskon = int(total_sebelum_diskon * 0.10) # 0.10 sama dengan 10%

total_akhir = total_sebelum_diskon - diskon

# --- CETAK STRUK ---
print("\n")
cetak_garis()
print(f"{BOLD}{KUNING}            STRUK PEMBAYARAN            {END}")
cetak_garis()

print(f"{BOLD}{'Barang':<15} {'Qty':<5} {'Total':<10}{END}")
print("-" * 45)

for item in keranjang:
    print(f"{item['nama']:<15} {item['jumlah']:<5} Rp {item['total']:,}")

cetak_garis()
print(f"Total Kotor    : Rp {total_sebelum_diskon:,}")

if diskon > 0:
    print(f"Diskon (10%)   : {MERAH}-Rp {diskon:,}{END}")

print(f"{BOLD}TOTAL BERSIH   : {HIJAU}Rp {total_akhir:,}{END}")
cetak_garis()
print(f"{KUNING}  Promo: Belanja > 100rb Diskon 10%!  {END}")
cetak_garis()

if total_sebelum_diskon > 100000:
    diskon = int(total_sebelum_diskon * 0.10)