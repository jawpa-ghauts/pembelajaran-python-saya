#variabel.py

#nama = "jawpa"
#mapel_fav = 'bindo'
#nilai = 99
#perempuan = False

#print ("====data nilai====")
#print("nama : %s" % (nama))
#print("mapel_Fav: %s, nilai: %d, perempuan: %r" %(mapel_fav, nilai, perempuan))

#barang_1 = "roti"
#harga_1 = 10000
#barang_2 = "susu"
#harga_2 = 15000
#barang_3 = "selai"
#harga_3 = 17000
#barang_4 = "gula"
#harga_4 = 22000
#barang_5 = "kopi"
#harga_5 = 8000


#print ("====selamat datang di toko mart====")
#print("1.%s - Rp%d" % (barang_1, harga_1))
#print("2.%s - Rp%d" % (barang_2, harga_2))
#print("3.%s - Rp%d" % (barang_3, harga_3))
#print("4.%s - Rp%d" % (barang_4, harga_4))
#print("5.%s - Rp%d" % (barang_5, harga_5))

#print("TOTAL BELANJA=ROTI+KOPI=")
#total_belanja = harga_1+harga_5
#print(total_belanja)


#hari = 6
#match hari:
#    case 1:
#        print("senin")
#    case 2:
#       print("selasa")
#    case 3:
#        print("rabu")
#    case 4:
#       print("kamis")
#    case 5:
#        print("jumat")
#    case 6:
#    case 7:
#        print("minggu")

#bulan = 11

#match bulan:
#    case 1:
#        print("january")
#    case 2:
#        print("february")
#    case 3:
#        print("march")
#    case 4:
#        print("april")
#    case 5:
#        print("may")
#    case 6:
#        print("june")
#    case 7:
#        print("july")
#    case 8:
#        print("august")
#    case 9:
#        print("september")
#    case 10:
#        print("october")
#    case 11:
#        print("november")
#    case 12:
#        print("december")

#bulan = 4
#hari = 4
#match hari:
#    case 1 | 2 | 3 | 4 | 5 if bulan ==4:
#        print("sekolah di bulan april")
#    case 1 | 2 | 3 | 4 | 5 if bulan ==5:
#        print("sekolah di bulan mei")
#    case _:
#        print("no match")
        
#hari = 7
#match hari:
 #   case 1 | 2 | 3 | 4 | 5:
 #       print("masuk sekolah")
 #   case 6 | 7:
 #       print("yeah libur")
 
 #nested
#max = int(input("jumlah bintang: "))
#for i in range(max):
 #   for j in range(i):
 #       print(" ", end=" ")
#    for j in range(max - i):
#        print("*", end=" ")
#    print()

#a = int(input("masukkan angka pertama: "))
#b = int(input("masukkan angka kedua: "))
#operator = input("masukkan operator (+, -, *, /, ")

#match operator:
#    case "+":
#        hasil = a + b
#        print(f"hasil dari {a} + {b} = {hasil}")
#    case "-":
#        hasil = a - b
#        print(f"hasil dari {a} - {b} = {hasil}")
#    case "*":
#        hasil = a * b
#        print(f"hasil dari {a} * {b} = {hasil}")
#    case "/":
#        if b !=0:
#            hasil = a / b
#            print(f"hasil dari {a} / {b} = {hasil}")
#        else:
#            print("error: pembagian dengan nol tidak bisa")
#    case _:
#        print("operator tidak dikenal!")