#!/usr/bin/env python3

import hashlib
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed


def md5(text: str):
    return hashlib.md5(text.encode()).hexdigest()


def file_load(file: str) -> list[str]:
    try:
        with open(file, 'r', encoding='utf-8', errors='ignore') as f:
            return [line.strip() for line in f.readlines()]
    except Exception as e:
        print(f"Error loading file {file}: {e}")
        return None


def single_brute_md5(target_hash: str, wordlist: list) -> str:
    print(f'Hash target: {target_hash}')
    words = file_load(wordlist)
    if words is None:
        print('Not loaded wordlist.')
        return None
    print(f'Loaded {len(words)} words from {wordlist}')

    for word in words:
        if md5(word) == target_hash:
            print(f'Found match: {word}')
            return word
    print('No match found in wordlist.')
    return None


def multi_brute_md5(target_hash: str, wordlist: list, threads: int=12):
    print(f'Hash target: {target_hash}')
    words = file_load(wordlist)
    if words is None:
        print('Not loaded wordlist.')
    print(f'Loaded {len(words)} words from {wordlist}, threads={threads}')

    target = target_hash.lower()

    def check_word(word: str):
        if md5(word) == target_hash:
            return word
        return None

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(check_word, w): w for w in words}
        for future in as_completed(futures):
            result = future.result()
            if result is not None:
                print(f'Found password: {result}')
                executor.shutdown(wait=False, cancel_futures=True)
                return result
    print('Password no match found in wordlist.')
    return None

def main():
    if len(sys.argv) < 3:
        print('Usage: python3 brute_md5.py <hash> <wordlist> [--threads N]')
        sys.exit(1)

    target_hash = sys.argv[1]
    wordlist = sys.argv[2]
    threads = 1

    if '--threads' in sys.argv:
        try:
            idx = sys.argv.index('--threads')
            threads = int(sys.argv[idx + 1])
        except (IndexError, ValueError) as e:
            print(f"Need number of threads to use after --threads")
            sys.exit(1)

    if threads > 1:
        single_brute_md5(target_hash, wordlist)
    else:
        multi_brute_md5(target_hash, wordlist)

if __name__ == '__main__':
    main()
