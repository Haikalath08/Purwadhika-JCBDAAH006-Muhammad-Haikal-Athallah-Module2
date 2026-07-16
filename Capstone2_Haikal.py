from datetime import datetime

#  Bikin Dictionary Data Karyawan Perusahaan
Data_Karyawan = [
    
    {
    "id" : "K001",
    "nama" : "Haikal Kale",
    "nik" : "1600000000000001",
    "jenis kelamin" : "Laki-laki", 
    "umur" : "22",
    "alamat" : "Jl. Raya No. 1",
    "departemen" : "IT",
    "jabatan" : "CEO",
    "no telp" : "081234567890",
    "status karyawan" : "Tetap",
    "gaji" : 20000000
    },  

    {
    "id" : "K002",
    "nama" : "Ahan Nur",
    "nik" : "1600000000000002",
    "jenis kelamin" : "Laki-laki", 
    "umur" : "24",
    "alamat" : "Jl. Kebon Jeruk No. 2",
    "departemen" : "HRD",
    "jabatan" : "Supervisor",
    "no telp" : "081234567810",
    "status karyawan" : "Tetap",
    "gaji" : 10000000 
    },  

    {
    "id" : "K003",
    "nama" : "Dirga Putra",
    "nik" : "1600000000000003",
    "jenis kelamin" : "Laki-laki", 
    "umur" : "28",
    "alamat" : "Jl. Sudirman No. 3",
    "departemen" : "Finance",
    "jabatan" : "Staff",
    "no telp" : "081234567820",
    "status karyawan" : "Kontrak",
    "gaji" : 8000000 
    },  

    {
    "id" : "K004",
    "nama" : "Asti Fitria",
    "nik" : "1600000000000004",
    "jenis kelamin" : "Perempuan", 
    "umur" : "23",
    "alamat" : "Jl. Gatot Subroto No. 4",
    "departemen" : "Marketing",
    "jabatan" : "Senior Manager",
    "no telp" : "081234567830",
    "status karyawan" : "Tetap",
    "gaji" : 12000000
    },  

    {
    "id" : "K005",
    "nama" : "Karina Aespa",
    "nik" : "1600000000000005",
    "jenis kelamin" : "Perempuan", 
    "umur" : "20",
    "alamat" : "Jl. Gatot Subroto No. 5",
    "departemen" : "Sales",
    "jabatan" : "Staff",
    "no telp" : "081234567840",
    "status karyawan" : "Intern",
    "gaji" : 11000000
    },

    {
    "id" : "K006",
    "nama" : "Windah Cep",
    "nik" : "1600000000000006",
    "jenis kelamin" : "Laki-laki",
    "umur" : "30", 
    "alamat" : "Jl. Merdeka No. 6",
    "departemen" : "IT",
    "jabatan" : "Staff",
    "no telp" : "081234567850",
    "status karyawan" : "Tetap",
    "gaji" : 15000000
    },

]

## ======================================================================================================
##                                                 DROPLIST
## ======================================================================================================
daftar_jenis_kelamin = ["Laki-laki", "Perempuan"]
daftar_departemen = ["HRD", "Finance", "Marketing", "Sales", "IT"]
daftar_jabatan = ["CEO", "Senior Manager", "Manager", "Supervisor", "Staff"]
daftar_status_karyawan = ["Tetap", "Kontrak", "Intern"]


## HELPER FUNCTION WITH DEF UNTUK DROPLISTNYA
def pilih_list_menu(nama_menu, list_pilihan):
    while True:
        print("\n Pilih Menu")
        for i in range(len(list_pilihan)):
            print(f"{i+1}. {list_pilihan[i]}")
        pil_list = input(f"Masukkan pilihan (1-{len(list_pilihan)}): ")

        if pil_list.isdigit() and 1 <= int(pil_list) <= len(list_pilihan):
            return list_pilihan[int(pil_list)-1]
        else:
            print("[!] Pilihan Tidak Valid")



## =======================================================================================================
##                                                  CRUD
## =======================================================================================================

## BIKIN CRUD NYA
## CREATE, READ, UPDATE, DELETE
## Menggunakan fungsi untuk membuat CRUD agar lebih mudah digunakan dan dipanggil sesuai kebutuhan
## Menggunakan dictionary untuk menyimpan data karyawan agar lebih mudah diakses dan dimodifikasi

##=====================
## READ
##=====================

def read_karyawan():
    while True:
        print("=" * 70)
        print("SUB MENU LIHAT DATA KARYAWAN")
        print("=" * 70)
        print("1. Lihat Semua Data Karyawan ")
        print("2. Lihat Berdasarkan ID Karyawan")
        print("3. Lihat Berdasarkan Status Karyawan")
        print("4. Kembali Ke Menu Utama")

        pilihan = input("Masukkan Pilihan [1-4]: ")


        if pilihan == '1':
            print("=" * 240)
            print(f"{'DATA KARYAWAN':^240}")
            print("=" * 240)


            print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}")
            print("=" * 240)

            for data in Data_Karyawan:
                print(
                f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                )


        elif pilihan == '2':
            if not Data_Karyawan:
                print("Data karyawan kosong...")
                continue

            else:
                cari_id = input("Masukkan ID Karyawan yang ingin dicari: ")      
                id_ketemu = False

               
                for data in Data_Karyawan:
                    if data["id"] == cari_id:
                        ditemukan = True
                        print("\nData Karyawan Berdasarkan ID Ditemukan")
                        print("=" * 240)
                        print(f"{'DATA KARYAWAN':^240}")
                        print("=" * 240)
                        print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}")
                        print("=" * 240)

                        print(
                        f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                        )

                        print("=" * 240)
                        break

                if not id_ketemu:
                    print("=" * 70)
                    print("[X] ID Tidak Ditemukan....")
                        

        elif pilihan == '3':
            if not Data_Karyawan:
                print("Data karyawan kosong...")
                continue

            else:
                cari_status = input("Masukkan Status Karyawan yang ingin dicari: ")      
                status_ketemu = False
                print("\n[v] Data Karyawan Berdasarkan Status Ditemukan")
                print("=" * 240)
                print(f"{'DATA KARYAWAN':^240}")
                print("=" * 240)
                print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}")
                print("=" * 240)
               
               ## Membuat Loop untuk melihat karyawan berdasarkan status dimana ada 3 status yaitu (Tetap, Kontrak, Intern)
                for data in Data_Karyawan:
                    if data["status karyawan"] == cari_status:
                        status_ketemu = True

                        print(
                        f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                        )

                        print("=" * 240)

                if not status_ketemu:
                        print("=" * 70)
                        print("[X] Status Tidak Ditemukan....")
            
        elif pilihan == '4':
                    print("[!] Balik Ke Menu Utama!")
                    break
        else:
                print("\n[X] Pilihan tidak ada. Silakan pilih 1-4.")


##=====================
## CREATE
##=====================

def create_karyawan():  

    while True:
        print("\n" + "=" * 70)
        print(f"{'SUB MENU TAMBAH DATA KARYAWAN':^70}")
        print("=" * 70)
        print("1. Tambah Data Karyawan")
        print("2. Kembali ke Menu Utama")
        print("=" * 70)

        pilihan = input("Masukkan Pilihan [1-2]: ")

        if pilihan =='1':    
            while True:
                nik_baru = input("Masukkan NIK 16 digit : ")
                if len(nik_baru) !=16 or not nik_baru.isdigit(): ## Buat cek kalo NIK lebih sama dengan 16 atau nik baru tidak lebih sama dengan 16 maka tidak valid
                    print("NIK tidak valid!!! NIK harus 16 digit angka.")
                    print("-"*70)
                    continue

                nik_terdaftar = False
                for info in Data_Karyawan:
                    if info.get("nik") == nik_baru:
                        nik_terdaftar = True
                        break
            
        ## Bikin NIK tidak boleh sama dengan yang sudah terdaftar
        ## Menggunakan IF, continue, break
                if nik_terdaftar:
                    print("[!] NIK sudah terdaftar, Mohon Input NIK Lain")
                    print("="*70)
                    return
                break

        ## Generate ID
            if len(Data_Karyawan) == 0 :
                id_baru = "K001"

            else:
                id_akhir = Data_Karyawan[-1]["id"]
                nomor_id = int(id_akhir[1:]) ## Ngambil id terakhir dari dataset yaitu K006
                id_baru = "K" + str(nomor_id + 1).zfill(3)
        ## zfill (3) buat menambahkan panjang sebanyak 3 digit di depan sehingga jdi K007 dst...
        ## dikarenakan di dataset ada 3 digit nomor di belakang K

        ## NOTES
        ## inisiasi dari daftar pilihan dari yg sudah dibuat diatas untuk droplist
            # jenis_kelamin = pilih_list_menu("Jenis Kelamin", daftar_jenis_kelamin)
            # departemen = pilih_list_menu("Departemen", daftar_departemen)
            # jabatan = pilih_list_menu("Jabatan", daftar_jabatan)
            # status_karyawan = pilih_list_menu("Status Karyawan", daftar_status_karyawan)

            print(f"\n ID Generate: {id_baru}")
            print("-" * 70)

            nama = input("Masukkan Nama: ").title()
            jenis_kelamin = pilih_list_menu("Jenis Kelamin", daftar_jenis_kelamin)
            umur = input("Masukkan Umur : ")
            alamat = input("Masukkan Alamat: ")
            departemen = pilih_list_menu("Departemen", daftar_departemen)
            jabatan = pilih_list_menu("Jabatan", daftar_jabatan)
            telp = input("Masukkan No Telp: ")
            status_karyawan = pilih_list_menu("Status Karyawan", daftar_status_karyawan)
            gaji = input("Masukkan Gaji: ")
            print("-" * 70)

            konfirmasi = input("Apakah data ingin disimpan? (Y/N): ")

            if konfirmasi == "Y":
                karyawan_baru = {
                    "id": id_baru,
                    "nik": nik_baru,
                    "nama": nama, # Pastikan variabel ini sudah di-input sebelumnya
                    "jenis kelamin": jenis_kelamin,
                    "umur": umur,
                    "alamat": alamat,
                    "departemen": departemen,
                    "jabatan": jabatan,
                    "no telp": telp,
                    "status karyawan": status_karyawan,
                    "gaji": int(gaji)
                    }

                Data_Karyawan.append(karyawan_baru)
                print(f"\nData Karyawan Berhasil Di Tambah")
                print("=" * 240)
                print(f"{'DATA KARYAWAN':^240}")
                print("=" * 240)
                print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}")
                print("=" * 240)

                for data in Data_Karyawan:
                    print(
                    f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                        )
                print("=" * 240)

                print("Data Karyawan Baru Berhasil Ditambahkan")
                print("="*70)
                return {"success": True, "message": "Data berhasil ditambahkan."}
            else:
                print("[X] Penambahan data dibatalkan.")
        
        elif pilihan == '2':
            print("[!] Balik Ke Menu Utama!")
            break
        else:
            print("\n[X] Pilihan tidak valid. Silakan pilih 1-2.")
        

##=====================
## UPDATE
##=====================
## Update data karyawan berdasarkan ID Karyawan dibikin menggunakan index untuk mencari karyawan yang mau diupdate
def update_karyawan():
    while True:
        print("\n" + "=" * 70)
        print(f"{'SUB MENU UPDATE DATA KARYAWAN':^70}")
        print("=" * 70)
        print("1. Update Data Karyawan")
        print("2. Kembali ke Menu Utama")
        print("=" * 70)

        pilihan = input("Masukkan Pilihan [1-2]: ")

        if pilihan == '1':
            id_kar_target = input("\nMasukkan ID Untuk Update Data Karyawan: ")
            print("-" * 70)

            id_ketemu = False
            idx = 0 

            for i in range(len(Data_Karyawan)):
                if Data_Karyawan[i]["id"] == id_kar_target:
                    idx = i
                    id_ketemu = True
                    break

            if id_ketemu:
                Data_Karyawan[idx]["nik"] = input("Masukkan NIK Baru: ")
                Data_Karyawan[idx]["nama"] = input("Masukkan Nama Baru:: ").title()
                Data_Karyawan[idx]["jenis kelamin"] = jenis_kelamin = pilih_list_menu("Jenis Kelamin", daftar_jenis_kelamin)
                Data_Karyawan[idx]["umur"] = input("Masukkan Umur Yang Mau Diganti: ")
                Data_Karyawan[idx]["departemen"] = departemen = pilih_list_menu("Departemen", daftar_departemen)
                Data_Karyawan[idx]["jabatan"] = jabatan = pilih_list_menu("Jabatan", daftar_jabatan)
                Data_Karyawan[idx]["no telp"] = input("Masukkan No Telp Baru: ")
                Data_Karyawan[idx]["status karyawan"] = status_karyawan = pilih_list_menu("Status Karyawan", daftar_status_karyawan)
                Data_Karyawan[idx]["gaji"] = int(input("Masukkan Gaji Baru: "))


                print(f"\nData Dengan Karyawan ID {id_kar_target} Berhasil Di Update")
                print("=" * 240)
                print(f"{'DATA KARYAWAN':^240}")
                print("=" * 240)
                print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}") 
                print("=" * 240)

                for data in Data_Karyawan:
                    print(
                    f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                        )
                print("=" * 240)

            else:
                print("="*70)
                print("[X] ID Tidak Valid")

        elif pilihan == '2':
            print("[!] Balik Ke Menu")
            break
        else:
            print("\n[X] Pilihan tidak valid. Silakan pilih 1-2.")


##=====================
## DELETE
##=====================

def delete_karyawan(): 
    while True:
        print("\n" + "=" * 70)
        print(f"{'MENU TAMBAH DATA KARYAWAN':^70}")
        print("=" * 70)
        print("1. Delete Data Karyawan") 
        print("2. Kembali ke Menu Utama")
        print("=" * 70)

        pilihan = input("Masukkan Pilihan [1-2]: ")

        if pilihan == '1':
            id_kar_delete = input("Masukkan ID Karyawan Yang Ingin Dihapus : ")
            print("-"*70)

            id_delete = False
            idx = 0 

            for i in range(len(Data_Karyawan)):
                if Data_Karyawan[i]["id"] == id_kar_delete:
                    idx = i
                    id_delete = True
                    break

            if id_delete:
                nama_kar = Data_Karyawan[idx]["nama"]

                Data_Karyawan.pop(idx)

                print(f"\nData Dengan Karyawan ID {id_kar_delete} atas nama {nama_kar} Berhasil Di Hapus")
                print("=" * 240)
                print(f"{'DATA KARYAWAN':^240}")
                print("=" * 240)
                print(f"{'ID':<10} | {'Nama':<18} | {'NIK':<25} | {'Jenis Kelamin':<25} | {'Umur':<12} | {'Alamat':<25} | {'Departemen':<20} | {'Jabatan':<20} | {'No Telp':<20} | {'Status Karyawan':<18} | {'Gaji':<15}")
                print("=" * 240)

                for data in Data_Karyawan:
                    print(
                    f"{data['id']:<10} | {data['nama']:<18} | {data['nik']:<25} | {data['jenis kelamin']:<25} | {data['umur']:<12} | {data['alamat']:<25} | {data['departemen']:<20} | {data['jabatan']:<20} | {data['no telp']:<20} | {data['status karyawan']:<18} | Rp {data['gaji']:<15,}"
                        )
                    print("=" * 240)

            if not id_delete:
                        print("=" * 70)
                        print("[X] Maaf ID Yang Dihapus Tidak Valid")

        elif pilihan == '2':
            print("[!] Balik Ke Menu")
            break
        else:
            print("\n [X] Pilihan tidak valid. Silakan pilih 1-2.")

##=====================
# BIKIN MENU UTAMA NYA 
##=====================

## Menggunakan while loop untuk membuat menu utama yang bisa diulang-ulang sampai user memilih untuk keluar
def main_menu(nama_admin):
    waktu = datetime.now().strftime("%A, %d %B %Y - %H:%M")

    print("=" * 70)
    print("||                     PT KALE FINTECH                              || ")
    print("||                    Employee Management                           || ")
    print("=" * 70)
    print(f"||  User: {nama_admin:<57} || ")
    print(f"||  Date: {waktu:<57} || ")
    print("=" * 70)
    
    print("\n" + "=" * 70)
    print(f"||  Total Karyawan : {len(Data_Karyawan):<20}                           ||") # buat nampilin total karyawannya setiap selesai tambah karyawan akan bertambah dikarenakan menggunakan len untuk hitung jumlah karyawannya yg di list data karyawan
    print("=" * 70)
    print("|NO | MENU                                                           |")
    print("|--------------------------------------------------------------------|")
    print("|1  | Lihat Data Karyawan                                            |")
    print("|2  | Tambah Data Karyawan                                           |")
    print("|3  | Update Data Karyawan                                           |")
    print("|4  | Hapus Data Karyawan(Terminasi Karyawan)                        |")
    print("|5  | Keluar                                                         |")
    print("=" * 70)

nama_admin = "KAL (SUPER ADMIN)"

while True:
    main_menu(nama_admin)
    print("Pilih Menu (1-5): ", end="")
    pilihan = input() # input dari user untuk memilih menu  
    print("=" * 70)

## Panggil fungsi berdasarkan pilihan CRUD
    if pilihan == "1": 
        read_karyawan()
    
    elif pilihan == "2": ## menggunakan elif untuk menambahkan kondisi lain selain if dan melihat menu yang dipilih
        create_karyawan()
        
    elif pilihan == "3":
        update_karyawan()
     
    elif pilihan == "4": 
        delete_karyawan()

    elif pilihan == "5":
        print("Terima Kasih Telah Menggunakan Program Employee Management ini.")
        print("=" * 70)
        break # keluar dari while loop dan mengakhiri program

    
    else:
        print("\nPilihan yang anda pilih tidak tersedia!!!")
        input("Tekan Enter untuk kembali ke Menu Utama...")


