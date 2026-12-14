# HMBTN_OTA_HD_Server

Server Delta-PAK resmi untuk update aset **Harvest Moon: Back to Nature ID v2.0 Native HD OTA (`HMBT20002`)** di PS4 tanpa reinstall PKG. Sistem **Dual-OTA** ini berjalan berdampingan dan tetap mendukung penuh update gameplay **Penyu** (`sipenyu.attractively.site`).

## Endpoint Resmi
- **Penyu Gameplay OTA (tidak diubah):** `https://sipenyu.attractively.site/files/hmbtn-loader.json`
- **HD Delta-PAK OTA (Primer — GitHub Pages):** `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json`
- **HD Delta-PAK OTA (Fallback — Raw GitHub):** `https://raw.githubusercontent.com/agoy507/HMBTN_OTA_HD_Server/main/hd_manifest.json`

---

## 1. Petunjuk Instalasi Pertama Kali di PS4 (Pemain)

### Prasyarat
- PS4 dengan **GoldHEN** aktif.
- Koneksi internet di PS4 hanya diperlukan saat ingin mengecek/mengunduh update OTA (game tetap bisa dimainkan **100% offline** setelah layer tersimpan lokal).

### Langkah Instalasi
1. **Unduh Base PKG pertama kali** di halaman **GitHub Releases**:
   - **Link Download:** `https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/latest`
   - File: `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.07.pkg` (`565,444,608` byte / ~539 MiB, sudah membungkus Base `hd_overrides_1080p.pak` `314.6 MiB` + aset `data/` + `eboot.bin` + seed `code/` Penyu).
   - Verifikasi `SHA-256`: `393ac28e137a1baffa69bb80524fa39af6cc5399fc7a7355c8525839bac8cd73`
2. **Install Base PKG** tersebut melalui **GoldHEN -> Package Installer** (atau Remote Package Installer).
   - Paket ini memakai `Title ID: HMBT20002` dan direktori `/data/HMBTN_V20_OTA/`, sehingga **terpisah aman** dan tidak menimpa instalasi maupun save `HMBT20001` (`/data/HMBTN_V20/`) yang lama.
3. **Jalankan game pertama kali**:
   - Launcher otomatis menyiapkan `/data/HMBTN_V20_OTA/`, menyinkronkan file awal `code/` (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`), mengecek **Penyu Gameplay OTA**, lalu mengecek **`HMBTN_OTA_HD_Server`** dan mengunduh delta layer HD aktif ke `/data/HMBTN_V20_OTA/hd_layers/`.
   - Setiap file layer berukuran kecil (`<= 25 MiB`) dengan verifikasi ukuran, header `HDPK`, dan `SHA-256` penuh sebelum diterapkan.
4. **(Opsional) Pindah Save dari Versi Lama `HMBT20001` via FTP**:
   - Hubungkan FTP ke PS4, lalu salin isi `/data/HMBTN_V20/saves/` ke `/data/HMBTN_V20_OTA/saves/`.

### Kontrol & Troubleshooting di PS4
- **Lewati Cek OTA Seketika (Mode Offline Cepat):** tahan tombol **`R1`** saat layar splash muncul di awal boot.
- **Matikan HD OTA Secara Permanen:** tambahkan atau ubah baris berikut di `/data/HMBTN_V20_OTA/launcher_settings.cfg`:
  ```ini
  ota_hd_enabled=0
  ```
- **Cek Log Status OTA & Texture Pack:** lihat `/data/HMBTN_V20_OTA/launcher.log`.

---

## 2. Petunjuk Setup Server Pertama Kali di GitHub (Maintainer)

1. Push isi repository ini ke `https://github.com/agoy507/HMBTN_OTA_HD_Server` pada branch `main`.
2. Aktifkan **GitHub Pages** sekali saja:
   - Buka repository di GitHub -> **Settings** -> **Pages**.
   - Pada bagian **Build and deployment**, pilih **Source: Deploy from a branch**.
   - Pilih branch **`main`** dan folder **`/ (root)`**, lalu klik **Save**.
3. Pastikan file **`.nojekyll`** tetap ada di root agar file statis `.pak` dan `.json` dikirim langsung (`HTTP 200`). **Jangan aktifkan Git LFS** untuk `.pak` atau `.json` karena endpoint `raw.githubusercontent.com` tidak menyajikannya sebagai payload langsung.
4. **Upload Base PKG (~539 MiB) ke GitHub Releases** (karena branch Git dibatasi 100 MiB/file, sedangkan Releases menampung hingga 2 GiB/file):
   - Buka `https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/new`.
   - Buat tag `v02.07` (judul misal `HMBTN v2.0 HD OTA Launcher v02.07`), lampirkan `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.07.pkg` pada **Attach binaries**, lalu klik **Publish release**.
5. Verifikasi endpoint di browser setelah Pages aktif (±1–2 menit): buka `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json` dan pastikan JSON tampil normal.

---

## 3. Alur Rilis Update Delta Layer & Hotfix/Tombstone

1. **Kemas folder sprite PNG (`texpage-P*.png`)** menjadi delta `.pak` (otomatis dipecah `_p1.pak`, `_p2.pak` bila melebihi batas `--max-mb 25`):
   ```bash
   python tools/build_delta_layer.py --input-dir path/ke/sprites_b2 --out layers/hd_layer_01_b2_harbour.pak --max-mb 25
   ```
   Untuk menonaktifkan tekstur bermasalah di Base PKG tanpa reinstall PKG, tambahkan `--tombstones path/ke/tombstones.json` (berisi daftar nama `texpage-...` atau hash target untuk membuat entri `0x0`).
2. **Daftarkan atau naikkan versi** di `layers_config.json` (`pack_revision`, `priority`, `version`, `enabled`, `file`), lalu generate ulang `hd_manifest.json`:
   ```bash
   python tools/publish_manifest.py
   ```
   - Gunakan prioritas tinggi (misal `priority: 990` untuk `layer_99_hotfix`) agar tambalan menang di atas seluruh layer & Base PKG.
   - Set `"enabled": 0` jika suatu layer sudah dilebur ke Base PKG baru agar PS4 otomatis membersihkan file usangnya (`prune_unlisted: 1`).
3. **Jalankan verifikasi lokal lalu push ke GitHub:**
   ```bash
   python tests/test_server_tools.py
   python tools/publish_manifest.py --verify-only
   git add .
   git commit -m "ota: release layer update"
   git push origin main
   ```
   GitHub Actions (`.github/workflows/verify-ota.yml`) akan memvalidasi `hd_manifest.json`, ukuran `<= 25 MiB`, header `HDPK v1`, dan kecocokan `SHA-256` secara otomatis.
