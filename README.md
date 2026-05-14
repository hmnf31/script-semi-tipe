# Bot UMKM - LinkUMKM.id Automation

Bot otomatis untuk registrasi, pengisian profil, dan survei skoring UMKM di platform [LinkUMKM.id](https://linkumkm.id).

## Cara Clone & Mulai

```bash
git clone https://github.com/hmnf31/script-semi-tipe.git
cd script-semi-tipe
pip install pandas selenium
python bot.py
```

Pastikan **Google Chrome** dan **ChromeDriver** (versi sesuai Chrome) sudah terinstal.

## Tentang Proyek

Proyek ini adalah script Python berbasis **Selenium WebDriver** yang dirancang untuk mengotomatisasi proses pendaftaran dan pengisian survei **UMKM Smart (Skoring UMKM)** pada platform LinkUMKM.id. Bot membaca data dari file CSV dan secara otomatis mengisi formulir registrasi, melengkapi profil usaha, serta menjawab seluruh pertanyaan survei skoring yang mencakup 11 aspek penilaian usaha.

## Fitur

- **Registrasi otomatis** - Mengisi nama, nomor HP, NIK, dan password dari data CSV
- **Pengisian profil** - Mengisi tanggal lahir, sektor usaha, jenis produk, alamat, provinsi, kabupaten, kecamatan
- **Survei otomatis** - Menjawab semua pertanyaan skoring secara otomatis (radio button & checkbox)
- **Navigasi multi-halaman** - Klik tombol "Selanjutnya" secara otomatis hingga halaman terakhir
- **Batch processing** - Memproses banyak data UMKM sekaligus dengan range nomor urut
- **Dukungan CAPTCHA manual** - Bot berhenti sejenak untuk menyelesaikan CAPTCHA secara manual

## 11 Aspek Survei Skoring

1. Skala Usaha
2. Kepemimpinan
3. Budaya Inovasi
4. Manajemen Pemasaran
5. Manajemen Operasional
6. Manajemen Keuangan
7. Manajemen SDM
8. Legalitas dan Kepatuhan
9. Kepedulian Sosial dan Lingkungan
10. Pemahaman Industri & Pasar
11. Manajemen Rantai Pasok

## Persyaratan

- **Python** 3.6+
- **Google Chrome** (browser)
- **ChromeDriver** (sesuai versi Chrome)
- **Library Python:**
  - `pandas`
  - `selenium`

## Instalasi Dependencies

```bash
pip install pandas selenium
```

Pastikan **ChromeDriver** sudah terinstal dan sesuai versi Google Chrome Anda. [Download ChromeDriver](https://chromedriver.chromium.org/).

## Struktur File

```
botumkm/
├── bot.py                        # Script bot utama
├── SURVEI.html                   # Halaman HTML survei (referensi)
├── Copy of datalinkUMKM - Data Full.csv  # Data UMKM (contoh)
├── jalankanbot.bat               # Batch file untuk menjalankan bot
└── README.md                     # Dokumentasi ini
```

## Cara Penggunaan

### 1. Siapkan File CSV

Buat file CSV dengan kolom berikut (header wajib sesuai contoh):

| No | Nama | Tanggal Lahir | No HP | NIK | Password | Alamat | Jenis Usaha | Jenis Produk |
|----|------|---------------|--------|-----|----------|--------|-------------|--------------|

Simpan file CSV di direktori yang sama dengan `bot.py`. Bot akan otomatis membaca file CSV pertama yang ditemukan.

### 2. Jalankan Bot

**Via Command Line:**
```bash
python bot.py
```

**Via Batch (Windows):**
Klik dua kali `jalankanbot.bat` atau jalankan:
```bash
jalankanbot.bat
```

### 3. Ikuti Instruksi di Layar

1. **Masukkan range nomor** - Masukkan nomor awal dan akhir data yang ingin diproses
2. **Selesaikan CAPTCHA** - Bot akan berhenti di halaman registrasi. Selesaikan CAPTCHA secara manual, lalu klik tombol "Daftar"
3. **Konfirmasi halaman profil** - Setelah registrasi berhasil dan masuk ke halaman profil, tekan ENTER
4. **Pilih Desa manual** - Bot mengisi kecamatan secara otomatis, pilih desa secara manual, lalu klik "Lanjut"
5. **Survei otomatis** - Bot akan menjawab semua pertanyaan survei secara otomatis
6. **Lanjut data berikutnya** - Setelah selesai, tekan ENTER untuk memproses data berikutnya

### Catatan Penting

- Proses **CAPTCHA** dan **pemilihan desa** masih dilakukan **secara manual**
- Data provinsi (32 = Jawa Barat), kabupaten (3205 = Garut), dan kecamatan (3205221 = Karang Tengah) sudah di-set khusus untuk wilayah **Garut, Jawa Barat** — sesuaikan jika diperlukan
- Bot akan otomatis memilih **jawaban pertama (pilihan paling atas)** untuk setiap pertanyaan survei
- Pastikan koneksi internet stabil selama proses berjalan

## Kustomisasi

### Mengubah Wilayah (Provinsi/Kabupaten/Kecamatan)

Edit file `bot.py` pada bagian:

```python
Select(driver.find_element(By.NAME, 'province')).select_by_value('32')     # Provinsi
Select(driver.find_element(By.NAME, 'regency')).select_by_value('3205')    # Kabupaten
Select(driver.find_element(By.NAME, 'subdistrict')).select_by_value('3205221') # Kecamatan
```

Ganti `value` dengan kode wilayah yang sesuai.

### Mengubah URL Target

Ubah URL di bagian:
```python
driver.get('https://linkumkm.id/umkmscore/mantri/muhammad-fauzi-401466')
```

Sesuaikan dengan tautan skoring milik Anda.

## Lisensi

Proyek ini bersifat open-source untuk tujuan pembelajaran. Gunakan sesuai dengan ketentuan dan kebijakan platform LinkUMKM.id.


