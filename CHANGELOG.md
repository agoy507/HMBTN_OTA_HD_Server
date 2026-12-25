# Changelog — HMBTN ID v2.0 Native HD + Auto-OTA (`HMBT20002`)

Seluruh catatan perubahan berdasarkan riwayat rilis repositori `HMBTN_OTA_HD_Server`, `hd_manifest.json`, `hmbtn-loader.json` Penyu, dan log verifikasi PS4.

---

## `v02.20` (2026-12-26) — Patch PKG Perbaikan Flexible Memory PS4 (Ubin Abu-Abu / Crash) & Pruning Layer Baked Ganda

- **Patch PKG:** `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.20_patch.pkg` (`6,094,848` byte / `5.81 MiB`, `SHA-256: 1ef98956843a51b49567f0ffefcdd636072a04ad9b5c084d9d7a3d6a624be869`, `CATEGORY=gp`, `APP_VER=02.20`, dipasang langsung di atas `v02.19_base.pkg` tanpa uninstall base). Menggantikan `v02.19_patch.pkg` dan tetap menyertakan popup konfirmasi update Penyu (`X`: Update / `O`: Tunda).
- **Akar masalah:** musl `malloc` OpenOrbis memakai `mmap64` (Flexible Memory PS4) untuk alokasi `>= 224 KiB`. Pada `v02.19`, gabungan `sh_VirtualAlloc` + cache tekstur HD + layer baked ganda menghabiskan Flexible Memory, menyebabkan tekstur gagal di-decode (ubin abu-abu polos `#808080` di Town Square/kandang ayam) lalu crash keluar ke XMB.
- **Perbaikan `v20_win_shims.c`:** `sh_VirtualAlloc` (`>= 2 MiB`) dipindahkan ke **Direct Memory PS4** (`ORBIS_KERNEL_WB_ONION`, `memset` nol) dengan fallback `mmap` dan cleanup pada `sh_VirtualFree` serta `v20_shims_shutdown`.
- **Perbaikan `v20_hd_override_pack.c`:** `HDPK_DECODED_CACHE_BUDGET` `192 → 96 MiB`, `HDPK_JACK_VAR_BUDGET` `48 → 16 MiB`, `HDPK_DMEM_THRESHOLD` `16 → 2 MiB` (layer `>= 2 MiB` termasuk `hd_layer_17_p606_portraits.pak` masuk Direct Memory), serta eviksi agresif & retry saat `malloc` gagal.
- **Perbaikan `v20_hd_renderer.c`:** `V20_TEX_CACHE_BUDGET_BYTES` `64 → 32 MiB`, eviksi + flush retry saat `malloc` gagal di `resolve_cached_ps1_texture()`, serta pengamanan `ensure_cmd_capacity()` agar `r->cmds` dan `r->cmd_spans` tetap sinkron jika `realloc` gagal.
- **Perbaikan `v20_ota.c`:** `v20_hd_ota_purge_stale_baked()` kini menyaring & menghapus layer baked redundan meski `local_rev > baked_rev`; `v20_hd_ota_sync_with_tmpl()` mengecek `v20_hd_ota_is_baked_layer()` sebelum `up_to_date` dan membersihkan file `.pak`/`.part` redundan.

---

## OTA #12 (`pack_revision: 12`, 2026-12-23) — 46 Potret Harbour Town Penyu v2.5 (`p606`)

- **Layer baru:** `layers/hd_layer_17_p606_portraits.pak` (`v1`, priority `252`, `46` tekstur, `6,405,743` byte / `6.11 MiB`, `SHA-256: 40c127690dbfa8de3f73e7ce339e32196b2f4c9634954bd287feeef7851783e1`).
- **Cakupan aset:** seluruh **46** paket potret Harbour Town baru/diperbarui pada `patch_id-b606.hmp` (`0d 10 02 00`, `80×80` 8bpp, CLUT 256 warna) dari 6 sheet redraw (`U01`–`U06`: karakter topi baret, kumis, bandana, jaket hijau, topi jerami, dan rambut pirang).
  - Hasil audit `p547` → `p606`: 41 potret lama sudah cocok 41/41 di `hd_layer_12_p_portraits_p1/p2.pak`; 46 potret sisanya ditambahkan di layer ini.
  - Tidak ada bank gambar baru lain di `A_FILE.BIN` (`STR/01..04.XA` identik).
- **Tanpa install PKG baru:** launcher **`v02.19`** (dan `v02.17+`) otomatis mengunduh hanya layer `hd_layer_17_p606_portraits.pak` (`6.11 MiB`) lewat OTA HD. Total server kini **18 layer** (`388.89 MiB`, masing-masing `<= 25 MiB`).
- **Rebuild downloader Windows:** `downloader/HMBTN_Offline_OTA_Downloader.exe` diperbarui (`1,432,064` byte, `SHA-256: b5d3aa7af8febca1190e7e0c83a5acd32329261a7fb6c11dfd34fc6e00245322`).

---

## `v02.19` (2026-12-22) — Sony FPKG Base + Patch Support, Penyu v2.5 (`b614`/`p606`), Fix Getar DS4 & OTA Penyu

- **Migrasi ke format Sony FPKG (`orbis-pub-cmd.exe` v3.87):**
  - Base PKG: `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.19_base.pkg` (`615,907,328` byte, `SHA-256: 4c11d7f6dbb823a8c372e917d0a6d31ece31f3cb08567b8afb696e878ed4c458`, `CATEGORY=gd`, `APP_VER=01.00`, `storage_type=digital50`, menyertakan `sce_sys/keystone`).
  - Patch PKG: `UP0000-HMBT20002_00-HMBTNIDV20OTA001_v02.19_patch.pkg` (`6,094,848` byte / `5.81 MiB`, `SHA-256: bea3708f5c880f1504b7fc59bdf561269b2e8b7e2d2913da79cf66f762420bcc`, `CATEGORY=gp`, `APP_VER=02.19`, `storage_type=digital25`, tanpa `keystone`).
  - Update launcher mulai `v02.20` dan seterusnya cukup memasang **Patch PKG** kecil tanpa uninstall base.
- **Pembaruan Penyu v2.5 (`b614` / `p606`):**
  - `hmgame.dll` `b614` (`18,932,736` byte) + `patch_id.hmp` & `patch_en.hmp` `p606`.
  - **Penting (catatan Penyu):** simpan permainan di **Diary** sebelum update karena **Save State** dari build lama tidak kompatibel.
- **Perbaikan AOB getaran DualShock 4 (`v20_aob_hooks.c`):**
  - Pola `k_sig_wasm_mem_base_b521` diperbaiki agar kompatibel pada `b549` maupun `b614`.
  - Diverifikasi live di PS4: `V2.19 | PENYU B614 P606 | HD R11 (PKG)`, `imports=217 missing=0`, `matched=1`, `gp0_matched=1`, `vibe(wmem=0x233b2dc68 wsz=0x233b2dc64 pad1=[0x4bc010,0x4b8bc0] n=2)`, `59.94 FPS`.
- **Perbaikan OTA Penyu (`v20_ota.c`):**
  - Menambahkan fallback key JSON `"id"`/`"en"` selain `"patch-id"`/`"patch-en"` di bawah objek `"patch"` agar cocok dengan `hmbtn-loader.json`.
  - Menambahkan **popup konfirmasi sebelum download update Penyu** (`X`: Update sekarang, `O`: Tunda dulu, beserta pengingat simpan di Diary). Jika ditunda, **OTA HD tetap berjalan normal**.
  - Menambahkan logging verifikasi dan commit lengkap untuk unduhan Penyu.
- **HD Pack rev 11 tetap tertanam:**
  - Seluruh **17 layer OTA #11** (`8,973` tekstur) tertanam langsung di `/app0/hd_overrides_1080p.pak` (`V20_BAKED_HD_REV = 11u`, `V20_HD_MAX_LAYERS = 50u`).
  - Update tekstur HD berikutnya (`rev 12+`) tetap otomatis via OTA HD tanpa perlu install PKG.
- **Catatan tampilan versi di XMB PS4:**
  - **Options → Information → Version** membaca `APP_VER=02.19` (**`2.19`**).
  - Label kecil Title ID GoldHEN di bawah ikon XMB membaca Master Version (`VERSION=01.00`), sehingga tetap tampil `01.00` meski patch sudah aktif (perilaku normal pada game PS4 ber-patch).

---

## `v02.18` (2026-12-21 – 2026-12-22) — OTA #11 (`pack_revision: 11`), 50 Layer Max, Fix HD OTA PS4, Android APK

- **Perbaikan 4 bug HD OTA PS4:**
  - Mengganti pembacaan `struct stat.st_size` OpenOrbis (yang terdampak ABI offset kernel PS4) dengan `fseek`/`ftell` di `v20_ota.c`.
  - Menambahkan daftar layer bawaan (`v20_baked_layers.h`, `V20_BAKED_LAYERS_REV = 11`) sehingga 17 layer yang sudah tertanam di PKG tidak diunduh ulang saat update `rev 11 → 12`.
  - Memperbaiki urutan pemilihan base pack `/app0/hd_overrides_1080p.pak` agar tetap dimuat bersama delta layer (tidak turun menjadi `1 textures`).
  - Menambahkan logging detail error (`errno`, ukuran, header, SHA-256, rename, HTTP memory) serta fail-fast setelah 2 kegagalan layer beruntun.
- **OTA #11 (`hd_layer_16_hotfix_ota11.pak`):**
  - Perbaikan foto potret Jeff (`p1:59`) dan Greg (`p1:172`).
  - Penyelarasan IoU 9 frame kuda dewasa.
  - Perbaikan kancing tutup tas ransel 5 frame Jack.
  - Perbaikan 5 tekstur tanah Hot Spring (`g40` seamless, `g26`/`g20`/`g30`/`g22` diselaraskan).
- **Kapasitas layer dinaikkan:** `V20_HD_MAX_LAYERS` ditingkatkan menjadi **50 layer**.
- **Rilis downloader Android APK (`HMBTN_OTA_Downloader.apk`):**
  - Mendukung 2 mode (**HD Delta Layers** + **Penyu Code & Patch**), verifikasi `HDPK v1` + `SHA-256`, upload **FTP GoldHEN (port `2121`)**, dan **Export Folder / OTG**.
  - Downloader Windows (`HMBTN_Offline_OTA_Downloader.exe`) turut diperbarui untuk dukungan 50 layer.
- **Dokumentasi `README.md`:**
  - Menambahkan panduan import Memory Card `.mcr`/`.mcd` untuk PS4.
  - Menambahkan panduan tombol DualShock 4 dan isi menu overlay launcher.

---

## `v02.17` (2026-12-21) — OTA #10 (`pack_revision: 10`)

- Penyelarasan frame kuda makan dan sapi loading.
- Penyatuan warna bulu anjing dan anak anjing.
- Rebuild downloader offline PC.

---

## `v02.16` (2026-12-21) — OTA #9 (`pack_revision: 9`)

- 32 potret karakter + 12 potret/aset Harbour.
- 51/51 frame kuda, Jack berbaring + `32x56`.
- Anjing/anak anjing digendong + 54 frame diskalakan.
- Perbaikan sprinkler `S01`, penyelarasan sapi, stick + bola anjing, logo `T04` `+60px`.

---

## `v02.15` (2026-12-21) — OTA #8 (`pack_revision: 8`)

- Pemisahan 423 `tex_hash` multi-palet di base pack agar tidak saling menimpa antar palet.
- Perbaikan potret May.
- Penyesuaian warna kulit Jack (6 iterasi).
- Penyelarasan tekstur tanah Farm.
