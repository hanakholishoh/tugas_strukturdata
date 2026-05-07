'''
Latihan Struktur Data Pertemuan Ke-4 (Data Set) 
'''
print("------- LATIHAN STRUKTUR DATA PERTEMUAN KE-4 (DATA SET & DICTIONARY) ------")

satu = {"apel", "nanas", "anggur", "jeruk", "sirsak"}
dua = {10, 20, 30, 40, 50}
tiga = {"belajar", False, 55, 5.30, "python"}
print(satu)
print(dua)
print(tiga)
print("======================================================")

print("========== Macam Macam Type Data ==========")
buah_list = ["apel", "nanas", "anggur", "jeruk", "sirsak"]
print(type(buah_list))
buah_tuple = ("apel", "nanas", "anggur", "jeruk", "sirsak")
print(type(buah_tuple))
buah_set = {"apel", "nanas", "anggur", "jeruk", "sirsak"}
print(type(buah_set))
print("======================================================")

print("\n ========== Operasi Himpunan ==========")
A = {4,6,2,9,6}
B = {2,3,7,1,4}

print(A | B) #operasi gabungan himpunan
print(A & B) #operasi irisan himpunan
print(A - B) #operasi difference himpunan
print(A ^ B) #operasi symetric difference himpunan
print("======================================================")

# Mengambil Panjang Dictionary
print("\n =============== Mengambil Panjang Dictionary ===============")
makanan = {
    "ayam" : "ayam penyet",
    "bebek" : "bebek panggang",
    "ikan" : "ikan bakar"
}
#mencetak jumlah data yang ada didalam dictionary
print("Total makanan :%d" % len (makanan))
print("=======================================================================================")

# Membuat Dictionary Menggunakan Constructor dict()
print("\n  ========================= Membuat Dictionary =======================")
web = dict(name= "Universitas CIC", 
           url = "http://www.cic.ac.id",
           Instagram = "universitas cic")
print(web)
print("=======================================================================================")