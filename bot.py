import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from datetime import datetime
import time
import glob

# 1. CARI FILE CSV
files = glob.glob("*.csv")
if not files:
    print("❌ ERROR: File CSV tidak ditemukan!")
    exit()

file_csv = files[0]
print(f"✅ Menggunakan file: {file_csv}")

try:
    df = pd.read_csv(file_csv, dtype={'No HP': str, 'NIK': str, 'Password': str})
except Exception as e:
    print(f"❌ Gagal membaca CSV: {e}")
    exit()

# 2. INPUT RANGE DATA
start_no = int(input("Mulai dari No urut: "))
end_no = int(input("Sampai No urut: "))
df_filtered = df[(df['No'] >= start_no) & (df['No'] <= end_no)]

# 3. JALANKAN BROWSER
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

for index, row in df_filtered.iterrows():
    no_hp = str(row['No HP'])
    if not no_hp.startswith('0'): no_hp = '0' + no_hp

    print(f"\n🚀 === MEMPROSES DATA NO {row['No']}: {row['Nama']} ===")
    driver.get('https://linkumkm.id/umkmscore/mantri/muhammad-fauzi-401466')

    try:
        # --- HALAMAN 1: REGISTRASI ---
        wait.until(EC.presence_of_element_located((By.NAME, 'fullname'))).send_keys(str(row['Nama']))
        driver.find_element(By.NAME, 'phone_number').send_keys(no_hp)
        driver.find_element(By.NAME, 'id_number').send_keys(str(row['NIK']))
        driver.find_element(By.NAME, 'password').send_keys(str(row['Password']))
        driver.find_element(By.NAME, 'password_retype').send_keys(str(row['Password']))
        
        print("👉 ACTION: Selesaikan CAPTCHA manual & Klik Daftar.")
        input(">> Jika sudah masuk ke HALAMAN PROFIL, tekan ENTER...")

        # --- HALAMAN 2: LENGKAPI PROFIL ---
        wait.until(EC.presence_of_element_located((By.NAME, 'born_date')))
        tgl_raw = str(row['Tanggal Lahir'])
        try:
            tgl_fix = datetime.strptime(tgl_raw, "%d/%m/%Y").strftime("%Y-%m-%d")
        except:
            tgl_fix = tgl_raw 
        driver.execute_script(f"arguments[0].value = '{tgl_fix}';", driver.find_element(By.NAME, 'born_date'))
        
        Select(driver.find_element(By.NAME, 'business_sector')).select_by_value('1')
        driver.find_element(By.NAME, 'produced').send_keys(str(row['Jenis Produk']))
        driver.find_element(By.NAME, 'business_address').send_keys(str(row['Alamat']))

        Select(driver.find_element(By.NAME, 'province')).select_by_value('32')
        time.sleep(1)
        Select(driver.find_element(By.NAME, 'regency')).select_by_value('3205')
        time.sleep(1)
        Select(driver.find_element(By.NAME, 'subdistrict')).select_by_value('3205221')
        
        print("👉 ACTION: Pilih DESA manual, klik Lanjut.")
        input(">> Jika sudah di HALAMAN SURVEI (Page 1), tekan ENTER...")

        # --- HALAMAN 3: SURVEI AUTO-RUN (FIXED BUTTON) ---
        print("[3] Memulai Survei Otomatis...")
        
        while True:
            try:
                # A. Tunggu elemen input muncul
                wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='radio' or @type='checkbox']")))
                time.sleep(2)
                
                # B. Isi Jawaban
                all_inputs = driver.find_elements(By.XPATH, "//input[@type='radio' or @type='checkbox']")
                names = list(set([inp.get_attribute('name') for inp in all_inputs if inp.get_attribute('name')]))

                for name in names:
                    options = driver.find_elements(By.NAME, name)
                    if options:
                        driver.execute_script("arguments[0].click();", options[0])
                        if options[0].get_attribute('type') == 'checkbox' and len(options) > 1:
                            driver.execute_script("arguments[0].click();", options[1])

                # C. Cek Tombol 'Hitung Nilai' (Berhenti jika ada)
                btn_hitung = driver.find_elements(By.XPATH, "//*[contains(text(), 'Hitung Nilai')]")
                if len(btn_hitung) > 0 and btn_hitung[0].is_displayed():
                    print("🎯 Halaman terakhir terdeteksi (Hitung Nilai).")
                    break

                # D. KLIK TOMBOL SELANJUTNYA (ID: trigger-next)
                print("   [>] Mencoba klik tombol Selanjutnya...")
                
                # Mencari elemen berdasarkan ID trigger-next atau Class trigger-next
                try:
                    # Gunakan JavaScript click pada ID trigger-next karena lebih akurat
                    btn_next = driver.find_element(By.ID, "trigger-next")
                    if btn_next.is_displayed():
                        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn_next)
                        time.sleep(0.5)
                        driver.execute_script("arguments[0].click();", btn_next)
                        print("   ✅ Tombol Selanjutnya diklik.")
                    else:
                        print("   [!] Tombol ada tapi tidak terlihat, mungkin sudah habis.")
                        break
                except:
                    # Backup jika ID tidak ditemukan, cari berdasarkan teks
                    try:
                        btn_next_alt = driver.find_element(By.XPATH, "//a[contains(text(), 'Selanjutnya')]")
                        driver.execute_script("arguments[0].click();", btn_next_alt)
                        print("   ✅ Tombol Selanjutnya (alt) diklik.")
                    except:
                        print("   [!] Tombol Selanjutnya benar-benar tidak ditemukan.")
                        break
                
                time.sleep(3) # Tunggu transisi halaman

            except Exception as e:
                print(f"   [!] Loop terhenti: {e}")
                break

        print(f"\n✅ SELESAI UNTUK: {row['Nama']}")
        input(">> Tekan ENTER untuk lanjut ke DATA BERIKUTNYA...")

    except Exception as e:
        print(f"⚠️ Error: {e}")
        input("Tekan ENTER untuk lanjut...")

driver.quit()

