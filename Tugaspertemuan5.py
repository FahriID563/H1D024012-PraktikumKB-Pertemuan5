def main():
    # Basis Pengetahuan: Daftar Gejala
    gejala = {
        "G1": "Nafas abnormal", "G2": "Suara serak", "G3": "Perubahan kulit", 
        "G4": "Telinga penuh", "G5": "Nyeri bicara menelan", "G6": "Nyeri tenggorokan", 
        "G7": "Nyeri leher", "G8": "Pendarahan hidung", "G9": "Telinga berdenging", 
        "G10": "Airliur menetes", "G11": "Perubahan suara", "G12": "Sakit kepala", 
        "G13": "Nyeri pinggir hidung", "G14": "Serangan vertigo", "G15": "Getah bening", 
        "G16": "Leher bengkak", "G17": "Hidung tersumbat", "G18": "Infeksi sinus", 
        "G19": "Beratbadan turun", "G20": "Nyeri telinga", "G21": "Selaput lendir merah", 
        "G22": "Benjolan leher", "G23": "Tubuh tak seimbang", "G24": "Bolamata bergerak", 
        "G25": "Nyeri wajah", "G26": "Dahi sakit", "G27": "Batuk", 
        "G28": "Tumbuh dimulut", "G29": "Benjolan dileher", "G30": "Nyeri antara mata", 
        "G31": "Radang gendang telinga", "G32": "Tenggorokan gatal", "G33": "Hidung meler", 
        "G34": "Tuli", "G35": "Mual muntah", "G36": "Letih lesu", "G37": "Demam"
    }

    # Basis Pengetahuan: Aturan Penyakit dan Gejalanya
    penyakit = {
        "Tonsilitis": ["G37", "G12", "G5", "G27", "G6", "G21"],
        "Sinusitis Maksilaris": ["G37", "G12", "G27", "G17", "G33", "G36", "G29"],
        "Sinusitis Frontalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"],
        "Sinusitis Edmoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"],
        "Sinusitis Sfenoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G29", "G7"],
        "Abses Peritonsiler": ["G37", "G12", "G6", "G15", "G2", "G29", "G10"],
        "Faringitis": ["G37", "G5", "G6", "G7", "G15"],
        "Kanker Laring": ["G5", "G27", "G6", "G15", "G2", "G19", "G1"],
        "Deviasi Septum": ["G37", "G17", "G20", "G8", "G18", "G25"],
        "Laringitis": ["G37", "G5", "G15", "G16", "G32"],
        "Kanker Leher & Kepala": ["G5", "G22", "G8", "G28", "G3", "G11"],
        "Otitis Media Akut": ["G37", "G20", "G35", "G31"],
        "Contact Ulcers": ["G5", "G2"],
        "Abses Parafaringeal": ["G5", "G16"],
        "Barotitis Media": ["G12", "G20"],
        "Kanker Nafasoring": ["G17", "G8"],
        "Kanker Tonsil": ["G6", "G29"],
        "Neuronitis Vestibularis": ["G35", "G24"],
        "Meniere": ["G20", "G35", "G14", "G4"],
        "Tumor Syaraf Pendengaran": ["G12", "G34", "G23"],
        "Kanker Leher Metastatik": ["G29"],
        "Osteosklerosis": ["G34", "G9"],
        "Vertigo Postular": ["G24"]
    }

    print("="*50)
    print("SISTEM PAKAR DIAGNOSA PENYAKIT THT")
    print("="*50)
    print("\nDaftar Gejala yang tersedia:\n")
    
    # Menampilkan daftar gejala agar user bisa memilih
    for kode, nama in gejala.items():
        print(f"[{kode}] - {nama}")
        
    print("\n" + "="*50)
    
    # Meminta input dari user
    input_user = input("Masukkan kode gejala yang Anda alami \n(pisahkan dengan koma jika lebih dari satu, contoh: G37, G12, G5): ")
    
    # Membersihkan input dari spasi dan mengubahnya menjadi format list uppercase
    gejala_dialami = [k.strip().upper() for k in input_user.split(",")]
    
    # Proses pencocokan (Forward Chaining / Exact Matching sederhana)
    hasil_diagnosa = []
    
    for nama_penyakit, list_gejala in penyakit.items():
        # Mengecek apakah semua gejala yang dimasukkan ada di dalam daftar gejala penyakit
        # dan sebaliknya (untuk mempresentasikan kecocokan kuat)
        # Jika ingin lebih fleksibel (partial match), bisa menggunakan perhitungan persentase kecocokan.
        if set(gejala_dialami).issubset(set(list_gejala)):
            hasil_diagnosa.append(nama_penyakit)
            
    print("\n" + "="*50)
    print("HASIL DIAGNOSA")
    print("="*50)
    
    if not hasil_diagnosa:
        print("Berdasarkan gejala yang dimasukkan, tidak ditemukan kecocokan penyakit yang spesifik.")
        print("Silakan periksa kembali kode gejala atau konsultasikan lebih lanjut ke dokter spesialis THT.")
    else:
        print(f"Gejala yang Anda masukkan mengarah pada indikasi penyakit berikut:")
        for res in hasil_diagnosa:
            print(f"- {res}")

if __name__ == "__main__":
    main()