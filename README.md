# HMBTN OTA & Offline Update Server (`HMBT20002`)

Server distribusi resmi aset **Delta HD Pack** untuk **Harvest Moon: Back to Nature ID v2.0 Native HD 1080p + Auto-OTA (`HMBT20002`)** di PS4, serta aplikasi downloader Windows & Android **1 set lengkap (HD + Gameplay Penyu)** untuk PS4 offline.

- **Riwayat Perubahan Lengkap:** lihat **[`CHANGELOG.md`](CHANGELOG.md)**

## Endpoint Resmi
- **HD Delta-PAK OTA (Primer — GitHub Pages):** `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json`
- **HD Delta-PAK OTA (Fallback — Raw GitHub):** `https://raw.githubusercontent.com/agoy507/HMBTN_OTA_HD_Server/main/hd_manifest.json`
- **Penyu Gameplay OTA:** `https://sipenyu.attractively.site/files/hmbtn-loader.json`

## Alur Update (`v02.19+`)
| Jenis Update | Cara Update | Perlu Install PKG? |
| :--- | :--- | :--- |
| Tekstur HD baru (`rev 13+`, maks. 50 layer) | Otomatis lewat **OTA HD** (atau downloader PC/APK) | **Tidak** |
| Gameplay Penyu (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) | Otomatis lewat **OTA Penyu** (atau downloader PC/APK) | **Tidak** *(kecuali `eboot.bin` perlu diperbarui)* |
| Launcher PS4 (`eboot.bin`: fix AOB/getar, fitur baru) | Install **Patch PKG kecil** (`v02.20_patch.pkg`, dst.) di atas `v02.19_base.pkg` | **Ya (Patch saja, tidak perlu uninstall base)** |

## Isi Paket HD OTA Saat Ini (`pack_revision: 12`, `latest: 02.20`, `min_launcher_ver: 02.17`)
> v02.20 (Patch PKG 5.81 MiB di atas v02.19_base.pkg + OTA #12 rev 12): Perbaikan kehabisan Flexible Memory PS4 (penyebab ubin abu-abu & keluar sendiri di Town Square/kandang ayam), pemindahan `sh_VirtualAlloc` & layer >=2 MiB ke Direct Memory, eviksi OOM, dan pembersihan layer baked ganda.

Total **18 layer** (`388.89 MiB` di server; masing-masing layer `<= 25 MiB`):
1. `layers/hd_layer_03_c_items_crops.pak` — v8, prio `100`, `1183` tex, `23.60 MiB`
2. `layers/hd_layer_04_world_env_p1.pak` — v4, prio `110`, `399` tex, `23.56 MiB`
3. `layers/hd_layer_04_world_env_p2.pak` — v4, prio `112`, `205` tex, `23.54 MiB`
4. `layers/hd_layer_04_world_env_p3.pak` — v6, prio `114`, `668` tex, `23.58 MiB`
5. `layers/hd_layer_04_world_env_p4.pak` — v5, prio `116`, `810` tex, `23.54 MiB`
6. `layers/hd_layer_04_world_env_p5.pak` — v5, prio `118`, `417` tex, `23.57 MiB`
7. `layers/hd_layer_04_world_env_p6.pak` — v4, prio `120`, `374` tex, `23.54 MiB`
8. `layers/hd_layer_09_e_chars_p1.pak` — v6, prio `130`, `735` tex, `24.64 MiB`
9. `layers/hd_layer_09_e_chars_p2.pak` — v8, prio `132`, `1021` tex, `24.03 MiB`
10. `layers/hd_layer_09_e_chars_p3.pak` — v5, prio `134`, `740` tex, `24.47 MiB`
11. `layers/hd_layer_02_ab_claire_animals.pak` — v5, prio `150`, `1019` tex, `24.48 MiB`
12. `layers/hd_layer_01_b2_harbour.pak` — v5, prio `200`, `483` tex, `23.80 MiB`
13. `layers/hd_layer_12_p_portraits_p1.pak` — v5, prio `210`, `441` tex, `23.54 MiB`
14. `layers/hd_layer_12_p_portraits_p2.pak` — v2, prio `212`, `277` tex, `23.55 MiB`
15. `layers/hd_layer_15_r_revisions_p1.pak` — v5, prio `240`, `246` tex, `23.89 MiB`
16. `layers/hd_layer_15_r_revisions_p2.pak` — v7, prio `242`, `484` tex, `24.55 MiB`
17. `layers/hd_layer_16_hotfix_ota11.pak` — v1, prio `250`, `21` tex, `931.01 KiB` *(hotfix Jeff, Greg, 9 frame kuda, 5 tas ransel Jack, & 5 tanah Hot Spring)*
18. `layers/hd_layer_17_p606_portraits.pak` — v1, prio `252`, `46` tex, `6.11 MiB` *(46 potret Harbour Town baru/diperbarui Penyu v2.5 `p606`)*

---

## 1. Instalasi Pertama Kali di PS4 (Base **`v02.19`** + Patch **`v02.20`**)

- **Base PKG (`v02.19`):** [`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.19_base.pkg`](https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/tag/v02.19) (`615,907,328` byte, `SHA-256: 4c11d7f6dbb823a8c372e917d0a6d31ece31f3cb08567b8afb696e878ed4c458`) — isi `V2.19` + Penyu `b614`/`p606` + HD `rev=11` (17 layer, `8,973` tekstur), dibangun dengan `orbis-pub-cmd.exe` (`CATEGORY=gd`, `APP_VER=01.00`) agar mendukung update Patch PKG kecil mulai `v02.20` dan seterusnya.
- **Patch PKG (`v02.20` — direkomendasikan):** [`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.20_patch.pkg`](https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/tag/v02.20) (`6,094,848` byte / `5.81 MiB`, `SHA-256: 1ef98956843a51b49567f0ffefcdd636072a04ad9b5c084d9d7a3d6a624be869`) — menggantikan `v02.19_patch.pkg`. Menyertakan popup konfirmasi update Penyu (`X`: Update / `O`: Tunda) sekaligus **perbaikan kehabisan Flexible Memory PS4 (ubin abu-abu / crash keluar sendiri) & pembersihan layer baked ganda**. XMB menampilkan **`Version 2.20`**.
- Seluruh layer OTA hingga **`pack_revision: 11`** sudah tertanam langsung di `/app0/hd_overrides_1080p.pak` (`V20_BAKED_HD_REV = 11u`, **`V20_HD_MAX_LAYERS = 50u`**).

Langkah instalasi:
1. Aktifkan **GoldHEN** di PS4, lalu install **`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.19_base.pkg`** lewat **GoldHEN -> Package Installer** (atau Remote Package Installer).
2. *(Direkomendasikan — tanpa uninstall base bila sudah pasang `v02.19`)* Install **`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.20_patch.pkg`** setelah base selesai agar perbaikan memori `v02.20` aktif dan informasi versi di XMB PS4 tampil **`Version 2.20`**.
3. **Catatan penting Penyu v2.5 (`b614`):** simpan game melalui **Diary** terlebih dahulu sebelum upgrade karena **Save State** dari build lama tidak kompatibel.
4. **Catatan upgrade dari `v02.18` lama:** uninstall aplikasi `v02.18` lama sekali saja sebelum memasang `v02.19_base.pkg` (save game, memory card, dan file OTA di `/data/HMBTN_V20_OTA/` tetap aman). Mulai `v02.20` dan seterusnya, cukup install file **Patch PKG** kecil tanpa perlu uninstall base.
5. **Catatan tampilan versi di XMB PS4:** menu **Options → Information → Version** membaca `APP_VER=02.20` (**`2.20`**), sedangkan label kecil Title ID GoldHEN di bawah ikon XMB menampilkan Master Version (`VERSION=01.00`) — perilaku ini normal pada semua game PS4 yang memakai Patch PKG.
6. Paket ini memakai **`Title ID: HMBT20002`** dan folder data **`/data/HMBTN_V20_OTA/`**. Daftar perubahan lengkap tiap versi ada di [`CHANGELOG.md`](CHANGELOG.md).

---

## 2. Update Otomatis (PS4 Terhubung Internet)

Jika PS4 terhubung ke internet:
1. Buka game **Harvest Moon : BTN Remake (`HMBT20002`)**.
2. Launcher otomatis mengecek **Penyu Gameplay OTA** (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) dan **HMBTN_OTA_HD_Server** (`hd_layers/*.pak`), memverifikasi ukuran, header `HDPK`, dan `SHA-256` sebelum diterapkan.
3. **Mode Offline Cepat:** tahan tombol **`R1`** saat splash screen muncul untuk langsung melewati pemeriksaan internet.
4. **Matikan HD OTA Permanen:** ubah atau tambahkan baris `ota_hd_enabled=0` pada `/data/HMBTN_V20_OTA/launcher_settings.cfg`.

---

## 3. Update Manual untuk PS4 Offline (`HMBTN_Offline_OTA_Downloader.exe`)

Jika PS4 tidak memiliki akses internet, gunakan aplikasi Windows standalone **`HMBTN_Offline_OTA_Downloader.exe`** (`1,432,064` byte, `SHA-256: b5d3aa7af8febca1190e7e0c83a5acd32329261a7fb6c11dfd34fc6e00245322`, support `50` layer) di PC untuk mengunduh **1 set lengkap** (HD Delta Layers + update gameplay Penyu) beserta file indeks versinya (`state.ini`, `ver.txt`, `pver_id.txt`, `pver_en.txt`).

### Download Aplikasi Downloader (Windows x64)
- **Download Langsung:** [`HMBTN_Offline_OTA_Downloader.exe`](https://github.com/agoy507/HMBTN_OTA_HD_Server/raw/main/downloader/HMBTN_Offline_OTA_Downloader.exe)
- **Mirror (GitHub Pages):** [`HMBTN_Offline_OTA_Downloader.exe`](https://agoy507.github.io/HMBTN_OTA_HD_Server/downloader/HMBTN_Offline_OTA_Downloader.exe)

### Download Aplikasi Downloader (Android APK)
- **File:** [`HMBTN_OTA_Downloader.apk`](https://github.com/agoy507/HMBTN_OTA_HD_Server/raw/main/downloader/HMBTN_OTA_Downloader.apk) (`41,817` byte, `SHA-256: 9a91c51ce5a35f4f7cbfc99eebd59c60140921fb2cff199c439bff34db2aab38`, Android 7.0+ / API 24–34)
- **Mirror (GitHub Pages):** [`HMBTN_OTA_Downloader.apk`](https://agoy507.github.io/HMBTN_OTA_HD_Server/downloader/HMBTN_OTA_Downloader.apk)
- **Fitur (2 Mode):** **HD Delta Layers** (`agoy507` GitHub + fallback Raw) dan **Penyu Code & Patch** (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`), verifikasi header `HDPK v1` + `SHA-256`, **Kirim FTP ke PS4** (GoldHEN port `2121`), dan **Export Folder / OTG**.

### Langkah Pemakaian di PC
1. Jalankan **`HMBTN_Offline_OTA_Downloader.exe`** (tidak perlu install apa pun).
2. Pastikan kedua kotak centang aktif (**1 set**): `[x]` **HD Delta Layers** dan `[x]` **Update Gameplay Penyu**.
3. Klik **`Pilih Folder...`** jika ingin menyimpan langsung ke Flashdisk USB (atau biarkan di folder `HMBTN_V20_OTA`), lalu klik **`Download Update (1 Set)`**.
4. Tunggu hingga status menampilkan **SELESAI** (seluruh file otomatis diverifikasi `HDPK v1` dan `SHA-256`).

### Transfer ke PS4 Offline (Pilih Salah Satu)
- **Cara A — Flashdisk USB (exFAT / FAT32):** salin folder `hd_layers` dan `code` ke `/data/HMBTN_V20_OTA/` lewat **PS4-Xplorer**, lalu jalankan game (tahan **`R1`** saat boot bila WiFi PS4 mati).
- **Cara B — FTP LAN (GoldHEN port `2121`):** aktifkan **GoldHEN -> Settings -> Server -> Enable FTP Server**, isi **IP PS4** dan **Port `2121`** pada downloader, lalu klik **`Kirim ke PS4 via FTP`**.

---

## 4. Cara Memakai / Import Memory Card `.mcr` (PS1)

Game ini menyimpan kartu memori dalam format `card1_sipenyu.sav` / `card2_sipenyu.sav` di `/data/HMBTN_V20_OTA/saves/`, tetapi **`hmgame.dll` otomatis mengimpor file `.mcr` maupun `.mcd`** saat boot jika file `cardN_sipenyu.sav` untuk slot tersebut belum ada.

### Langkah Import `.mcr` ke PS4
1. Siapkan file memory card PS1 mentah (`131,072` byte / `128 KB`), lalu **ganti namanya** sesuai slot:
   - Slot 1 → **`card1.mcr`** *(atau `card1.mcd`)*
   - Slot 2 → **`card2.mcr`** *(atau `card2.mcd`)*
2. Hubungkan ke PS4 lewat **FTP (GoldHEN port `2121`)** atau **PS4-Xplorer**, lalu buka folder:
   ```text
   /data/HMBTN_V20_OTA/saves/
   ```
3. **Penting — Jika `card1_sipenyu.sav` sudah ada:** game selalu memprioritaskan `card1_sipenyu.sav` dan **mengabaikan** `card1.mcr`. **Backup / pindahkan** (atau rename, mis. ke `card1_sipenyu.sav.lama`) file `card1_sipenyu.sav` *(dan `card1_sipenyu.sav.bak`)* terlebih dahulu. Lakukan hal yang sama untuk slot 2 bila mengimpor `card2.mcr`.
4. Salin `card1.mcr` *(dan/atau `card2.mcr`)* ke `/data/HMBTN_V20_OTA/saves/`.
5. Pastikan game sedang tertutup, lalu **jalankan game**. `hmgame.dll` otomatis membaca `card1.mcr` / `card2.mcr` dan mengonversinya menjadi `card1_sipenyu.sav` / `card2_sipenyu.sav` *(file asli `.mcr` tetap disimpan; salinan cadangan `.mcd` berada di `saves/backup_mcd/`)*.
6. *(Catatan)* Jika kamu memakai **Save State** (`state_id_1.sav`..`state_id_5.sav`), memuat save state akan mengembalikan isi RAM saat state tersebut dibuat — untuk melihat save dari `.mcr` baru, pilih **Continue / Load** dari menu Memory Card di dalam game.

### Urutan Pencarian File Kartu Memori (`hmgame.dll`)
Untuk setiap slot (`%d` = `1` atau `2`) di `/data/HMBTN_V20_OTA/saves/`:
1. `card%d_sipenyu.sav` *(utama — selalu diprioritaskan jika ada)*
2. `card%d.mcd`
3. `card%d.mcd.tmp`
4. `card%d.mcr`
5. Fallback pola `_%d.mcd` di folder `saves/`

*(Di versi Windows Penyu, fitur dialog **Impor kartu memori (kartu 1)** juga mendukung `.sav`, `.mcd`, `.mcr`, `.gme`, `.vmp`, `.mc`, dan `.ddf`; di PS4 gunakan langkah salin `card1.mcr` / `card2.mcr` di atas.)*

---

## 5. Panduan Tombol DualShock 4 (DS4)

### Shortcut Launcher & Menu Overlay
| Tombol DS4 | Fungsi |
| :--- | :--- |
| Tahan **`R1`** *(saat splash screen boot)* | Lewati pemeriksaan internet OTA (mode offline cepat) |
| **`L3 + R3`** atau **`L1 + R1 + Touchpad`** *(di dalam game)* | Buka menu overlay launcher |
| **`D-Pad Atas / Bawah`** *(di menu)* | Pindah pilihan menu |
| **`D-Pad Kiri / Kanan`** *(di menu)* | Ubah nilai opsi / ganti slot Save State (`1`–`5`) |
| **`X` (Cross)** *(di menu)* | Konfirmasi / buka submenu / **Save State** *(pada baris Save / Load State)* |
| **`Kotak` (Square)** *(pada baris Save / Load State)* | **Load State** |
| **`O` (Circle)** *(di menu)* | Kembali ke menu utama / tutup menu overlay |

### Isi Menu Overlay Launcher
- **Resolusi 3D (`1`–`4`, 16:9)**, **Filter 1080p**, **Frameskip (`0`–`2`)**, **Show FPS**, **Volume (`0`–`100%`)**, **Getaran DualShock 4**
- **Save / Load State (slot `1`–`5`):** **`Kiri/Kanan`** pilih slot, **`X`** simpan, **`Kotak`** muat
- **Submenu Cheats:** 2 toggle permanen + 6 cheat sekali pakai (`Gold +50,000`, `Lumber +100`, hati Bachelorette penuh, `Fodder & Chicken Feed +100`, hati Kurcaci penuh, hati Ternak penuh)
- **Bahasa Game (`ID` / `EN`)** *(aktif setelah restart game)*, **Bahasa Menu (`ID` / `EN`)**, **Resume**, **Quit**

### Mapping Tombol DS4 ke Game (`hmgame.dll`)
- **`X` / `O` / `Kotak` / `Segitiga`**, **`D-Pad`**, **`L1` / `R1` / `L2` / `R2` / `L3` / `R3`**: tombol & trigger standar
- **`Touchpad`**: `Select / Back`
- **`Options`**: `Start`

---

## Riwayat
Repositori [agoy507/Launcher_HMBTN_Penyu_PS4](https://github.com/agoy507/Launcher_HMBTN_Penyu_PS4) (`HMBT00003`, rilis terakhir `v1.17.0`) disimpan hanya sebagai arsip sejarah pendahulu dari rilis **Native HD (`HMBT20002`)** di repositori ini.
