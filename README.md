# 🔅 brute_md5.py

A small tool for recovering passwords from an MD5 hash using a wordlist. Supports single-threaded and multi-threaded modes to speed up cracking.

## 📚 Features

- Takes an MD5 hash and a path to a wordlist file as input.
- Reads the wordlist line by line, computes the MD5 of each word, and compares it with the target hash.
- Prints the recovered password when a match is found.
- Can run either in single-threaded mode or in multi-threaded mode to speed up cracking.

## ✅ Requirements

- Python 3.11+ (uses `ThreadPoolExecutor.shutdown(cancel_futures=True)`)
- Standard library (`hashlib`, `sys`, `concurrent.futures`)

## 🔎 Usage

```bash
python3 brute_md5.py <hash> <wordlist> [--threads N]
```
## Arguments

| Argument | Description |
|----------|----------|
| `<hash>` | Target MD5 hash (in hex format) |
| `<wordlist>` | Path to the wordlist file (one word per line) |
| `--threads N` | (Optional) Number of threads. 0 or a negative value — single-threaded mode. Default is 1. |

## Examples

Single-threaded cracking:
```bash

python3 brute_md5.py 5f4dcc3b5aa765d61d8327deb882cf99 rockyou.txt --threads 0
```
Multi-threaded cracking (12 threads):
```bash

python3 brute_md5.py 5f4dcc3b5aa765d61d8327deb882cf99 rockyou.txt --threads 12
```
## Example output:
```text
Hash target: 5f4dcc3b5aa765d61d8327deb882cf99
Loaded 14344391 words from rockyou.txt, threads=12
Found password: password
```

## 📌 Notes and limitations

- Using ThreadPoolExecutor does not provide real speedup for CPU-bound tasks in CPython due to the GIL. For significant acceleration, consider ProcessPoolExecutor or specialized tools (Hashcat, John the Ripper).
- MD5 is a cryptographically outdated algorithm; this tool is intended for educational purposes.
- The wordlist is loaded entirely into memory — very large files may require a lot of RAM.
- Target hash case: in single-threaded mode the hash is compared as-is, so pass it in lowercase (as hashlib outputs it).
