
#membuat boolean
print("MEMBUAT BOOLEAN AND")
print(True and True)
print(True and False)
print(False and True)
print(False and False)

#MEMBUAT OR
print("membuat boolean or")
print(True or True)
print(True or False)
print(False or True)
print(False or False)

print("membuat boolean not")
print( not False)
print( not True)

print("membuat operator perbandingan ")
# > lebih dari
# <kurang dari
# >= lebih dari sama dengan 
# <= kurang dari sama dengan
# == sama dengan
# != tidak sama dengan


print("nilai yang benar/true")
print(7>3)
print(1<4)
print(10>=3)
print(5<=5)
print(8==8)
print(9!=10)


print("nilai yang salah/false")
print(2>3)
print(5<4)
print(2>=3)
print(6<=5)
print(10==8)
print(10!=10)

print("latihan soal")
print("no.1 materi input buatlah program yang menghasilkan pengguna memasukkan nama,umur,hobi,dan terkahir sapaan")
print("no.2 materi input number buatlah program yang meminta pengguna memasukkan umur lalu tampilkan umur 2 tahun lagi")
print("no.3 materi perbandingan buatlah program yang mengecek apakah umur seorang itu antara 10 sampai 17 tahun disebut(remaja)")

print("no1")
nama = input("masukkan nama:")
umur = input("masukkan umur:")
hobi = input("masukkan hobi:")
print(f"hallo, nama saya {nama}, umur saya {umur} tahun,dan hobi saya adalah {hobi}")

print("no2")
umur = int(input("masukkan umur anda: "))
print("umur anda 2 tahun lagi adalah", umur + 2)


print("no3")
umur = int(input("masukkan umur anda: "))
print("kamu adalah",{True: "remaja", False: "bukan remaja"}[10<= umur <= 17])
