# HMBTN OTA & Offline Update Server (`HMBT20002`)

Server distribusi resmi aset **Delta HD Pack** untuk **Harvest Moon: Back to Nature ID v2.0 Native HD OTA (`HMBT20002`)** di PS4, serta aplikasi downloader Windows **1 set lengkap (HD + Gameplay Penyu)** untuk PS4 yang tidak terhubung ke internet (offline).

## Endpoint Resmi
- **HD Delta-PAK OTA (Primer — GitHub Pages):** `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json`
- **HD Delta-PAK OTA (Fallback — Raw GitHub):** `https://raw.githubusercontent.com/agoy507/HMBTN_OTA_HD_Server/main/hd_manifest.json`
- **Penyu Gameplay OTA:** `https://sipenyu.attractively.site/files/hmbtn-loader.json`

## Isi Paket HD OTA Saat Ini (`pack_revision: 2`)
Total **1.418 sprite AI HD** (`~41,5 MiB`) yang ditumpuk langsung di atas Base PKG tanpa reinstall:
1. `layers/hd_layer_01_b2_harbour.pak` — NPC & hewan Harbourtown (`B01–B13, B15`, `252` sprite, `18,33 MiB`)
2. `layers/hd_layer_02_ab_claire_animals.pak` — Claire, Aja, kuda/poni, & hewan ternak (`V01–V31`, `854` sprite, `19,23 MiB`)
3. `layers/hd_layer_03_c_items_crops.pak` — Item, kristal, hidangan, tanaman, biji, & perkakas (`C01–C13`, `312` sprite / `502` varian palet, `3,93 MiB`)

---

## 1. Instalasi Pertama Kali di PS4 (Base PKG `v02.07`)

> **Status Rilis PKG:** File Base PKG (`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.07.pkg`, `565.444.608` byte, `SHA-256: 393ac28e137a1baffa69bb80524fa39af6cc5399fc7a7355c8525839bac8cd73`) saat ini masih **diarsipkan privat (belum dirilis publik)**. Jika Anda sudah mendapatkan file PKG tersebut:

1. Aktifkan **GoldHEN** di PS4, lalu install `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.07.pkg` lewat **GoldHEN -> Package Installer** (atau Remote Package Installer).
2. Paket ini memakai **`Title ID: HMBT20002`** dan folder data **`/data/HMBTN_V20_OTA/`**, sehingga aman berdampingan dan tidak menimpa instalasi maupun save lama `HMBT20001` (`/data/HMBTN_V20/`).
3. *(Opsional) Pindahkan Save dari Versi Lama `HMBT20001`:*
   - Salin isi `/data/HMBTN_V20/saves/` ke `/data/HMBTN_V20_OTA/saves/` melalui **PS4-Xplorer** atau **FTP**.

---

## 2. Update Otomatis (PS4 Terhubung Internet)

Jika PS4 terhubung ke internet:
1. Buka game **Harvest Moon: Back to Nature ID v2.0 HD OTA**.
2. Launcher otomatis mengecek **Penyu Gameplay OTA** (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) dan **HMBTN_OTA_HD_Server** (`hd_layers/*.pak`), memverifikasi ukuran, header `HDPK`, dan `SHA-256` sebelum diterapkan.
3. **Mode Offline Cepat:** tahan tombol **`R1`** saat splash screen muncul untuk langsung melewati pemeriksaan internet.
4. **Matikan HD OTA Permanen:** ubah atau tambahkan baris `ota_hd_enabled=0` pada `/data/HMBTN_V20_OTA/launcher_settings.cfg`.

---

## 3. Update Manual untuk PS4 Offline (Aplikasi Downloader 1 Set: HD + Penyu)

Jika PS4 tidak memiliki akses internet, gunakan aplikasi Windows standalone **`HMBTN_Offline_OTA_Downloader.exe`** di PC untuk mengunduh **1 set lengkap** (HD Delta Layers + update gameplay Penyu `hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) beserta file indeks versinya (`state.ini`, `ver.txt`, `pver_id.txt`, `pver_en.txt`).

### Download Aplikasi Downloader (Windows x64)
- **Download Langsung:** [`HMBTN_Offline_OTA_Downloader.exe`](https://github.com/agoy507/HMBTN_OTA_HD_Server/raw/main/downloader/HMBTN_Offline_OTA_Downloader.exe)
- **Mirror (GitHub Pages):** [`HMBTN_Offline_OTA_Downloader.exe`](https://agoy507.github.io/HMBTN_OTA_HD_Server/downloader/HMBTN_Offline_OTA_Downloader.exe)

### Langkah Pemakaian di PC
1. Jalankan **`HMBTN_Offline_OTA_Downloader.exe`** (tidak perlu install apa pun).
2. Pastikan kedua kotak centang tetap aktif (**1 set**):
   - `[x]` **HD Delta Layers** (`hd_layers/*.pak` + `state.ini`)
   - `[x]` **Update Gameplay Penyu** (`code/hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`, `ver.txt`, `pver_id.txt`, `pver_en.txt`)
3. Klik **`Pilih Folder...`** jika ingin menyimpan hasil unduhan langsung ke Flashdisk USB (atau biarkan di folder `HMBTN_V20_OTA`), lalu klik **`Download Update (1 Set)`**.
4. Tunggu hingga status menampilkan **SELESAI** (seluruh file otomatis diverifikasi `HDPK v1` dan `SHA-256`). Di folder tujuan akan terbentuk:
   - `hd_layers\` (`*.pak` + `state.ini`)
   - `code\` (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`, `ver.txt`, `pver_id.txt`, `pver_en.txt`)
   - `CARA_INSTALL_OFFLINE.txt`

### Transfer ke PS4 Offline (Pilih Salah Satu)

#### Cara A — Flashdisk USB (100% Tanpa Jaringan)
1. Colokkan Flashdisk berisi folder `hd_layers` dan `code` ke PS4 (format **exFAT** atau **FAT32**).
2. Buka **PS4-Xplorer** (atau file manager PS4 lain), masuk ke `/mnt/usb0/HMBTN_V20_OTA/` (atau folder tempat Anda menyimpannya).
3. Salin (`Copy` -> `Paste` & timpa) folder **`hd_layers`** dan **`code`** ke dalam **`/data/HMBTN_V20_OTA/`**.
4. Jalankan game (tahan **`R1`** saat boot bila WiFi PS4 mati).

#### Cara B — Kirim Langsung via FTP LAN (Tanpa Internet, via GoldHEN FTP)
1. Di PS4, aktifkan **GoldHEN -> Settings -> Server -> Enable FTP Server** (catat alamat IP PS4 dan Port default **`2121`**).
2. Hubungkan PC dan PS4 ke WiFi/router/hotspot lokal yang sama (tidak perlu kuota/internet).
3. Pada aplikasi **`HMBTN_Offline_OTA_Downloader.exe`**, isi **IP PS4** dan **Port `2121`**, lalu klik **`Kirim ke PS4 via FTP`**.
4. Aplikasi otomatis membuat direktori `/data/HMBTN_V20_OTA/hd_layers/` dan `/data/HMBTN_V20_OTA/code/` lalu mengunggah seluruh file secara biner.
5. Buka game di PS4 dan cek `/data/HMBTN_V20_OTA/launcher.log` bila ingin memverifikasi status load layer.
