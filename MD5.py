import hashlib

def md5_hash(data):
    return hashlib.md5(data.encode()).hexdigest()

print("===== CEK PERUBAHAN DATA USER =====")
print("\n--- INPUT DATA AWAL ---")

nama1 = input("Nama   : ")
email1 = input("Email  : ")
hp1 = input("No HP  : ")


data_awal = nama1 + email1 + hp1


hash_awal = md5_hash(data_awal)

print("\nHash MD5 Awal :")
print(hash_awal)


print("\n--- INPUT DATA BARU ---")

nama2 = input("Nama   : ")
email2 = input("Email  : ")
hp2 = input("No HP  : ")


data_baru = nama2 + email2 + hp2


hash_baru = md5_hash(data_baru)

print("\nHash MD5 Baru :")
print(hash_baru)

print("\n===== STATUS PERUBAHAN DATA =====")

if hash_awal == hash_baru:
    status = "DATA TIDAK BERUBAH"
else:
    status = "DATA TELAH BERUBAH / DIMODIFIKASI"

print("Status :", status)


print("\n===== PERBANDINGAN HASH =====")
print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)