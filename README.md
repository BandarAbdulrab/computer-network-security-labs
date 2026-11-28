# Computer and Network Security — Practicum Labs (Modules 09–12)

A structured collection of hands-on security engineering labs completed for the **Computer and Network Security (*Keamanan Komputer dan Jaringan*)** course at **UIN Prof. K.H. Saifuddin Zuhri Purwokerto** (Department of Informatics, Faculty of Science and Technology, 5th Semester).

This repository brings together four progressive practicum modules covering virtualized Linux server administration over SSH, client-side steganography and watermarking, application-level vulnerability remediation (C, Python, SQLite), and dynamic memory safety alongside malware triage and endpoint antivirus verification.

---

## Practicum Index

| Module | Topic | Stack & Tools | Report |
| :--- | :--- | :--- | :--- |
| [**Practice 09**](./practice-09-ssh-remote-server/) | **Remote Server & SSH Administration** | VirtualBox 7.2.22, Ubuntu Server 26.04.1 LTS, OpenSSH, Netplan, PowerShell | [Report PDF](./practice-09-ssh-remote-server/Laporan_Praktikum_KKJ_Bandar_244110601013.pdf) |
| [**Practice 10**](./practice-10-steganography-watermarking/) | **Steganography & Watermarking** | HTML5 Canvas, Vanilla JavaScript (client-side), Lossless PNG | [Report PDF](./practice-10-steganography-watermarking/hasil_analisis.pdf) |
| [**Practice 11**](./practice-11-program-security/) | **Computer Program Security** | C (GCC / MinGW-w64), Python 3, SQLite 3 | [Report PDF](./practice-11-program-security/04_DOKUMENTASI/hasil_pengujian.pdf) |
| [**Practice 12**](./practice-12-memory-malware/) | **Dynamic Memory Management & Malware Analysis** | C (GCC / MinGW-w64), Python 3, SHA-256, Windows AMSI, McAfee | [Report PDF](./practice-12-memory-malware/04_DOKUMENTASI/laporan_praktikum_12.pdf) |

---

## Repository Structure

```text
computer-network-security-labs/
├── .gitignore
├── README.md
├── practice-09-ssh-remote-server/
│   └── Laporan_Praktikum_KKJ_Bandar_244110601013.pdf
├── practice-10-steganography-watermarking/
│   ├── praktikum10.html
│   ├── hasil_analisis.pdf
│   ├── samples/
│   │   ├── gambar_asli.png
│   │   ├── gambar_pesan_steganografi.png
│   │   └── gambar_watermark.png
│   └── screenshots/
│       ├── 01_penyisipan_pesan.png
│       ├── 02_ekstraksi_pesan.png
│       └── 03_watermark.png
├── practice-11-program-security/
│   ├── 01_STRING/
│   │   ├── string_vulnerability.py
│   │   ├── string_secure.py
│   │   ├── string_c.c
│   │   └── task1_name.py
│   ├── 02_BUFFER_OVERFLOW/
│   │   ├── buffer_demo.c
│   │   ├── buffer_secure.c
│   │   └── task2_buffer20.c
│   ├── 03_SQL_INJECTION/
│   │   ├── database_setup.py
│   │   ├── sql_injection_vulnerable.py
│   │   ├── sql_injection_secure.py
│   │   ├── sql_injection_exploration.py
│   │   ├── kampus.db
│   │   └── kampus_exploration.db
│   └── 04_DOKUMENTASI/
│       ├── screenshot/
│       └── hasil_pengujian.pdf
└── practice-12-memory-malware/
    ├── 01_DYNAMIC_MEMORY/
    │   ├── malloc.c
    │   ├── calloc.c
    │   ├── realloc.c
    │   ├── memory_leak.c
    │   └── use_after_free.c
    ├── 02_VIRUS_MALWARE/
    │   ├── simulasi_malware.py
    │   ├── deteksi_file.py
    │   ├── hash_file.py
    │   ├── document.txt
    │   └── test_data/
    ├── 03_ASSIGNMENTS/
    │   ├── task1_grades.c
    │   ├── task4_file_detector.py
    │   └── test_data_task4/
    └── 04_DOKUMENTASI/
        ├── screenshot/
        └── laporan_praktikum_12.pdf
```

---

## Module Highlights

### Practice 09 — Remote Server & SSH Administration
* **Environment Provisioning:** Built an isolated **Ubuntu Server 26.04.1 LTS** (64-bit, kernel `7.0.0-30-generic`) virtual machine (`Ubuntu-Server-Praktikum`, hostname `server-ssh`, 4 GB RAM, 2 vCPU, 25 GB SATA VDI) in Oracle VM VirtualBox 7.2.22.
* **Networking & Secure Shell:** Configured VirtualBox NAT with TCP port forwarding (`127.0.0.1:2222 → guest:22`), verified `ssh.service` (`sshd`) listening on port 22, and established encrypted remote sessions from Windows PowerShell.
* **Troubleshooting Documented:**
  * Resolved a Subiquity installer crash (`Exit code: 100` during `installing kernel`) by enabling SATA **Use Host I/O Cache** and completing installation offline from the local ISO.
  * Resolved post-install SSH `kex_exchange_identification: Connection reset` errors by writing a persistent Netplan config (`/etc/netplan/01-netcfg.yaml`, `dhcp4: true`) on `enp0s3` to assign `10.0.2.15/24`.
* **Hardening & CLI Verification:** Executed remote diagnostics (`whoami`, `hostname`, `pwd`, `ls -l`), created `~/praktikum_ssh/identitas.txt`, and restricted POSIX permissions with `chmod 600` (`-rw-------`).

### Practice 10 — Steganography & Watermarking
* **Client-Side Web App:** Uses [`praktikum10.html`](./practice-10-steganography-watermarking/praktikum10.html), running 100% locally in the browser via HTML5 Canvas with no backend server.
* **LSB Steganography:** Embedded a 59-byte UTF-8 message (`PESAN RAHASIA Bandar Qaid Ahmed Abdulrab - INFORMATIKA 2026`) into a `1920 × 1440` PNG (`samples/gambar_asli.png` → `samples/gambar_pesan_steganografi.png`) with zero perceptible visual change, then verified exact 59-byte lossless extraction.
* **Visible Watermarking:** Generated `samples/gambar_watermark.png` with `© Bandar Abdulrab - Informatika 2026` (bottom-right, size 28, 75% opacity) and analyzed visibility vs. crop-resistance trade-offs alongside steganography vs. encryption distinctions.
* **Live Demo (GitHub Pages):** [Launch `praktikum10.html`](https://bandarabdulrab.github.io/computer-network-security-labs/practice-10-steganography-watermarking/praktikum10.html) *(active once GitHub Pages is enabled on `main` / `/root`)*.

### Practice 11 — Computer Program Security
* **String Vulnerability (`01_STRING/`):** Demonstrated unbounded input acceptance up to 1,000 characters (`string_vulnerability.py`), added empty and length validation (`string_secure.py`, `task1_name.py` with a 25-character limit), and replaced unbounded C `scanf("%s")` with width-limited `scanf("%9s", name)` (`string_c.c`).
* **Buffer Overflow Prevention (`02_BUFFER_OVERFLOW/`):** Demonstrated safe truncation on a 10-byte buffer with `fgets()` (`buffer_demo.c`) and strict length rejection with `strcspn()` newline stripping and `stdin` flushing (`buffer_secure.c` max 10 chars, `task2_buffer20.c` max 20 chars).
* **SQL Injection (`03_SQL_INJECTION/`):** Built a local SQLite database (`kampus.db`), demonstrated authentication bypass with `admin' --` on `sql_injection_vulnerable.py`, mitigated it using `?` parameter binding in `sql_injection_secure.py`, and implemented a full parameterized CLI student system supporting Registration, Login, and Search (`sql_injection_exploration.py`).

### Practice 12 — Dynamic Memory Management & Malware Analysis
* **Dynamic Memory in C (`01_DYNAMIC_MEMORY/` & `03_ASSIGNMENTS/task1_grades.c`):** Practiced `malloc()`, zero-initialized `calloc()`, safe `realloc()` resizing via a temporary pointer, leak-free loops (`memory_leak.c` before/after), dangling-pointer prevention (`use_after_free.c`), and dynamic grade averaging (`task1_grades.c`, computing `86.80` across 5 scores).
* **Malware Triage & File Integrity (`02_VIRUS_MALWARE/` & `03_ASSIGNMENTS/task4_file_detector.py`):** Implemented harmless activity simulation (`simulasi_malware.py`), extension-based file screening (`deteksi_file.py` and 10-file detector `task4_file_detector.py` flagging 5 high-risk extensions), and SHA-256 integrity checks (`hash_file.py`) demonstrating the avalanche effect when altering a single word:
  * Before (`Computer security practicum data.`): `92ee0fc675b8baedfcc8c47516cf4d45a7e902448bfe6ebdd92627282e4694d0`
  * After (`Network security practicum data.`): `bb9fe21590017c326048fd96c0b1085ab71a7767fbf0058fe8585b0ca174ea3a`
* **Safe Antivirus Verification:** Verified live real-time detection using the harmless standard EICAR test string—intercepted instantaneously by **Windows PowerShell AMSI** (`ScriptContainedMaliciousContent`) and **McAfee Total Protection** (`EICAR!ams!141D179E7A77`, Status: `Blocked`).

---

## Quick Start

### Prerequisites
* **C Compiler:** GCC (WinLibs / MinGW-w64 on Windows, or standard `gcc` on Linux/macOS)
* **Python:** Python 3.10+ (uses Python standard library only: `sqlite3`, `hashlib`, `os` — no external dependencies)
* **Browser:** Chrome, Edge, or Firefox for Practice 10

### Practice 10 — Steganography & Watermarking
Open `practice-10-steganography-watermarking/praktikum10.html` in any modern browser. To verify LSB extraction immediately, select `practice-10-steganography-watermarking/samples/gambar_pesan_steganografi.png` under **5. Ekstraksi pesan** and click **6. Ekstrak Pesan**.

### Practice 11 — String, Buffer & SQLi Labs
```powershell
# Python string validation
python .\practice-11-program-security\01_STRING\string_secure.py
python .\practice-11-program-security\01_STRING\task1_name.py

# C buffer validation (max 20 chars)
gcc .\practice-11-program-security\02_BUFFER_OVERFLOW\task2_buffer20.c -o task2_buffer20.exe
.\task2_buffer20.exe

# SQLite SQL Injection lab
cd .\practice-11-program-security\03_SQL_INJECTION
python .\database_setup.py
python .\sql_injection_vulnerable.py   # Bypass test: Username = admin' --
python .\sql_injection_secure.py       # Blocked via '?' parameterized query
python .\sql_injection_exploration.py  # Secure Register / Login / Search CLI
```

### Practice 12 — Dynamic Memory & Malware Triage Labs
```powershell
# C dynamic memory labs
gcc .\practice-12-memory-malware\01_DYNAMIC_MEMORY\realloc.c -o realloc.exe
.\realloc.exe

gcc .\practice-12-memory-malware\03_ASSIGNMENTS\task1_grades.c -o task1_grades.exe
.\task1_grades.exe

# Python malware triage & SHA-256 verification
cd .\practice-12-memory-malware\02_VIRUS_MALWARE
python .\simulasi_malware.py
python .\deteksi_file.py
python .\hash_file.py

# Expanded 10-file suspicious extension detector
cd ..\03_ASSIGNMENTS
python .\task4_file_detector.py
```

*(On Linux/macOS, replace `python` with `python3`, omit `.exe`, and run compiled C binaries with `./binary_name`.)*

---

## Ethics & Controlled Testing Notice

* All security simulations (virtualized SSH server, buffer boundary tests, SQL Injection, bounded heap leak loops, and EICAR antivirus checks) were conducted **exclusively in isolated local environments** for academic learning.
* **No real malware or literal EICAR files** are stored in this repository; antivirus detection is documented solely via screenshots and analysis reports.
* Plaintext passwords in Practice 11's local SQLite demo exist only to illustrate SQL Injection mechanics; production applications must hash passwords with **Argon2id** or **bcrypt**.

---

## Author

**Bandar Qaid Ahmed Abdulrab** (NIM: `244110601013`)  
Department of Informatics — Faculty of Science and Technology  
UIN Prof. K.H. Saifuddin Zuhri Purwokerto  
Lecturer: Atipa Muji, M.Kom  
GitHub: [@BandarAbdulrab](https://github.com/BandarAbdulrab)