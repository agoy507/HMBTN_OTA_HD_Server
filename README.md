# HMBTN OTA & Offline Update Server (`HMBT20002`)

Server distribusi resmi aset **Delta HD Pack** untuk **Harvest Moon: Back to Nature ID v2.0 Native HD 1080p + Auto-OTA (`HMBT20002`)** di PS4, serta aplikasi downloader Windows **1 set lengkap (HD + Gameplay Penyu)** untuk PS4 offline.

## Endpoint Resmi
- **HD Delta-PAK OTA (Primer — GitHub Pages):** `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json`
- **HD Delta-PAK OTA (Fallback — Raw GitHub):** `https://raw.githubusercontent.com/agoy507/HMBTN_OTA_HD_Server/main/hd_manifest.json`
- **Penyu Gameplay OTA:** `https://sipenyu.attractively.site/files/hmbtn-loader.json`

## Isi Paket HD OTA Saat Ini (`pack_revision: 9`, `latest: 02.16`)
> OTA #9 (v02.16): 32 friendship portraits + 12 Harbour Town 20x20 scroll rects, 38 missing Adult Horse walking/riding frames (51/51), 13 Jack lying frames unified pocketless & boot/speck fix + 4 oversized 32x56 scaled, 2 held Dog/Puppy sprites restored from C24 + 54 oversized Puppy sprites scaled (all 3 palettes), 18 animated S01 Sprinklers (36 incl+excl), Cow palettes harmonized (healthy cream + sick HD tint + pw=15 fix), Field Stick & broken stick pw=16 HD fix, Dog Ball restored from BASE, T04 title logo lifted +60px HD

Total **16 layer** (`380.89 MiB` di server; masing-masing layer `<= 25 MiB`):
1. `layers/hd_layer_03_c_items_crops.pak` — v6, prio `100`, `1183` tex, `23.58 MiB`
2. `layers/hd_layer_04_world_env_p1.pak` — v4, prio `110`, `399` tex, `23.56 MiB`
3. `layers/hd_layer_04_world_env_p2.pak` — v4, prio `112`, `205` tex, `23.54 MiB`
4. `layers/hd_layer_04_world_env_p3.pak` — v6, prio `114`, `668` tex, `23.58 MiB`
5. `layers/hd_layer_04_world_env_p4.pak` — v5, prio `116`, `810` tex, `23.54 MiB`
6. `layers/hd_layer_04_world_env_p5.pak` — v5, prio `118`, `417` tex, `23.57 MiB`
7. `layers/hd_layer_04_world_env_p6.pak` — v4, prio `120`, `374` tex, `23.54 MiB`
8. `layers/hd_layer_09_e_chars_p1.pak` — v5, prio `130`, `724` tex, `24.41 MiB`
9. `layers/hd_layer_09_e_chars_p2.pak` — v6, prio `132`, `1021` tex, `24.01 MiB`
10. `layers/hd_layer_09_e_chars_p3.pak` — v5, prio `134`, `740` tex, `24.47 MiB`
11. `layers/hd_layer_02_ab_claire_animals.pak` — v5, prio `150`, `1019` tex, `24.48 MiB`
12. `layers/hd_layer_01_b2_harbour.pak` — v5, prio `200`, `483` tex, `23.80 MiB`
13. `layers/hd_layer_12_p_portraits_p1.pak` — v5, prio `210`, `441` tex, `23.54 MiB`
14. `layers/hd_layer_12_p_portraits_p2.pak` — v2, prio `212`, `277` tex, `23.55 MiB`
15. `layers/hd_layer_15_r_revisions_p1.pak` — v5, prio `240`, `246` tex, `23.89 MiB`
16. `layers/hd_layer_15_r_revisions_p2.pak` — v6, prio `242`, `470` tex, `23.84 MiB`

---

## 1. Instalasi Pertama Kali di PS4 (Release **`v02.16`**)

- **Download PKG (`v02.16`):** [`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.16.pkg`](https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/tag/v02.16) (`616,103,936` byte, `SHA-256: 8f93cbf1458b39dd101a9cc852d3d76334fe3faa62d764a4c596188b97855143`)
- Seluruh layer OTA hingga **`pack_revision: 9`** sudah tertanam langsung di `/app0/hd_overrides_1080p.pak` (`V20_BAKED_HD_REV = 9u`).

Langkah instalasi:
1. Aktifkan **GoldHEN** di PS4, lalu install `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.16.pkg` lewat **GoldHEN -> Package Installer** (atau Remote Package Installer).
2. Paket ini memakai **`Title ID: HMBT20002`** dan folder data **`/data/HMBTN_V20_OTA/`**, sehingga aman berdampingan dan tidak menimpa instalasi maupun save lama `HMBT20001` (`/data/HMBTN_V20/`).
3. *(Opsional) Pindahkan Save dari Versi Lama `HMBT20001`:* salin isi `/data/HMBTN_V20/saves/` ke `/data/HMBTN_V20_OTA/saves/` melalui **PS4-Xplorer** atau **FTP**.

---

## 2. Update Otomatis (PS4 Terhubung Internet)

Jika PS4 terhubung ke internet:
1. Buka game **Harvest Moon : BTN Remake (`HMBT20002`)**.
2. Launcher otomatis mengecek **Penyu Gameplay OTA** (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) dan **HMBTN_OTA_HD_Server** (`hd_layers/*.pak`), memverifikasi ukuran, header `HDPK`, dan `SHA-256` sebelum diterapkan.
3. **Mode Offline Cepat:** tahan tombol **`R1`** saat splash screen muncul untuk langsung melewati pemeriksaan internet.
4. **Matikan HD OTA Permanen:** ubah atau tambahkan baris `ota_hd_enabled=0` pada `/data/HMBTN_V20_OTA/launcher_settings.cfg`.

---

## 3. Update Manual untuk PS4 Offline (`HMBTN_Offline_OTA_Downloader.exe`)

Jika PS4 tidak memiliki akses internet, gunakan aplikasi Windows standalone **`HMBTN_Offline_OTA_Downloader.exe`** (`1,428,992` byte, `SHA-256: 946760714121398c7c4a56d4160dff830cb143e97c67215b103fa7e11c5c0b4c`) di PC untuk mengunduh **1 set lengkap** (HD Delta Layers + update gameplay Penyu) beserta file indeks versinya (`state.ini`, `ver.txt`, `pver_id.txt`, `pver_en.txt`).

### Download Aplikasi Downloader (Windows x64)
- **Download Langsung:** [`HMBTN_Offline_OTA_Downloader.exe`](https://github.com/agoy507/HMBTN_OTA_HD_Server/raw/main/downloader/HMBTN_Offline_OTA_Downloader.exe)
- **Mirror (GitHub Pages):** [`HMBTN_Offline_OTA_Downloader.exe`](https://agoy507.github.io/HMBTN_OTA_HD_Server/downloader/HMBTN_Offline_OTA_Downloader.exe)

### Langkah Pemakaian di PC
1. Jalankan **`HMBTN_Offline_OTA_Downloader.exe`** (tidak perlu install apa pun).
2. Pastikan kedua kotak centang aktif (**1 set**): `[x]` **HD Delta Layers** dan `[x]` **Update Gameplay Penyu**.
3. Klik **`Pilih Folder...`** jika ingin menyimpan langsung ke Flashdisk USB (atau biarkan di folder `HMBTN_V20_OTA`), lalu klik **`Download Update (1 Set)`**.
4. Tunggu hingga status menampilkan **SELESAI** (seluruh file otomatis diverifikasi `HDPK v1` dan `SHA-256`).

### Transfer ke PS4 Offline (Pilih Salah Satu)
- **Cara A — Flashdisk USB (exFAT / FAT32):** salin folder `hd_layers` dan `code` ke `/data/HMBTN_V20_OTA/` lewat **PS4-Xplorer**, lalu jalankan game (tahan **`R1`** saat boot bila WiFi PS4 mati).
- **Cara B — FTP LAN (GoldHEN port `2121`):** aktifkan **GoldHEN -> Settings -> Server -> Enable FTP Server**, isi **IP PS4** dan **Port `2121`** pada downloader, lalu klik **`Kirim ke PS4 via FTP`**.
