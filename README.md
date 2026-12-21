# HMBTN OTA & Offline Update Server (`HMBT20002`)

Server distribusi resmi aset **Delta HD Pack** untuk **Harvest Moon: Back to Nature ID v2.0 Native HD 1080p + Auto-OTA (`HMBT20002`)** di PS4, serta aplikasi downloader Windows **1 set lengkap (HD + Gameplay Penyu)** untuk PS4 offline.

## Endpoint Resmi
- **HD Delta-PAK OTA (Primer — GitHub Pages):** `https://agoy507.github.io/HMBTN_OTA_HD_Server/hd_manifest.json`
- **HD Delta-PAK OTA (Fallback — Raw GitHub):** `https://raw.githubusercontent.com/agoy507/HMBTN_OTA_HD_Server/main/hd_manifest.json`
- **Penyu Gameplay OTA:** `https://sipenyu.attractively.site/files/hmbtn-loader.json`

## Isi Paket HD OTA Saat Ini (`pack_revision: 10`, `latest: 02.17`)
> OTA #10 (v02.17): Aligned 14 Adult Horse frames (bpp=4 & bpp=8) + aligned 56 Cow sprites (incl. 6/6 LOAD_COW) + harmonized Puppy (5 bright orange drop/walk frames) & Adult Dog fur colors (incl. f0f8b4df mahogany outlier) + OTA reliability upgrade

Total **16 layer** (`381.87 MiB` di server; masing-masing layer `<= 25 MiB`):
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

---

## 1. Instalasi Pertama Kali di PS4 (Release **`v02.17`**)

- **Download PKG (`v02.17`):** [`UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.17.pkg`](https://github.com/agoy507/HMBTN_OTA_HD_Server/releases/tag/v02.17) (`616,431,616` byte, `SHA-256: 40ef87c4eea932b930350271ff4fd7ebc520f5f75af2ceae8b8db0ba931769df`)
- Seluruh layer OTA hingga **`pack_revision: 10`** sudah tertanam langsung di `/app0/hd_overrides_1080p.pak` (`V20_BAKED_HD_REV = 10u`, `V20_HD_MAX_LAYERS = 24u`).

### Info Versi Launcher
| Item | Nilai |
| --- | --- |
| Versi launcher terbaru | **`02.17`** (`V2.17`) |
| Versi minimum untuk OTA HD | **`02.08`** (`min_launcher_ver`) |
| Revisi HD bawaan PKG | **`pack_revision: 10`** (`V20_BAKED_HD_REV = 10u`) |
| Kapasitas maks. layer OTA | **`24` layer** (`V20_HD_MAX_LAYERS = 24u`) |
| Perubahan jaringan `v02.17` | Buffer baca `64 KiB`, `sceNetPoolCreate` `128 KiB`, timeout HD `30s`, fallback per-layer (`github.io` → `raw.githubusercontent.com`), checkpoint `state.ini` per-layer |

- **Cara cek versi launcher yang terpasang:** lihat teks status saat splash screen (format `V2.17 | PENYU ... | HD R10 ...`) atau baris pertama `/data/HMBTN_V20_OTA/launcher.log`.
- **Saat update launcher:** cukup install PKG versi terbaru langsung menimpa `HMBT20002` — folder data dan save di `/data/HMBTN_V20_OTA/` tetap aman.
- **Versi Launcher terpisah (`HMBT00003`):** jika mencari **versi launcher** sebelumnya (`UP0000-HMBT00003_00-HMBTNLAUNCHER001.pkg`, rilis terbaru `v1.17.0`), lihat repositori terpisah di [agoy507/Launcher_HMBTN_Penyu_PS4](https://github.com/agoy507/Launcher_HMBTN_Penyu_PS4).

Langkah instalasi:
1. Aktifkan **GoldHEN** di PS4, lalu install `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.17.pkg` lewat **GoldHEN -> Package Installer** (atau Remote Package Installer).
2. Paket ini memakai **`Title ID: HMBT20002`** dan folder data **`/data/HMBTN_V20_OTA/`**.

---

## 2. Update Otomatis (PS4 Terhubung Internet)

Jika PS4 terhubung ke internet:
1. Buka game **Harvest Moon : BTN Remake (`HMBT20002`)**.
2. Launcher otomatis mengecek **Penyu Gameplay OTA** (`hmgame.dll`, `patch_id.hmp`, `patch_en.hmp`) dan **HMBTN_OTA_HD_Server** (`hd_layers/*.pak`), memverifikasi ukuran, header `HDPK`, dan `SHA-256` sebelum diterapkan.
3. **Mode Offline Cepat:** tahan tombol **`R1`** saat splash screen muncul untuk langsung melewati pemeriksaan internet.
4. **Matikan HD OTA Permanen:** ubah atau tambahkan baris `ota_hd_enabled=0` pada `/data/HMBTN_V20_OTA/launcher_settings.cfg`.

---

## 3. Update Manual untuk PS4 Offline (`HMBTN_Offline_OTA_Downloader.exe`)

Jika PS4 tidak memiliki akses internet, gunakan aplikasi Windows standalone **`HMBTN_Offline_OTA_Downloader.exe`** (`1,428,992` byte, `SHA-256: e67df4cb10ea51cc30eab2885c590a71afafaf4af1b7c055b686013f6f94d963`) di PC untuk mengunduh **1 set lengkap** (HD Delta Layers + update gameplay Penyu) beserta file indeks versinya (`state.ini`, `ver.txt`, `pver_id.txt`, `pver_en.txt`).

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
