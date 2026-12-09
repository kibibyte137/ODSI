import os
import time
import hashlib
import statistics
from concurrent.futures import ProcessPoolExecutor
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding

KEY = bytes.fromhex("603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4")
IV = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
NONCE = bytes.fromhex("f0f1f2f3f4f5f6f7")
CHUNK = 65536
WORKERS = 4
MiB = 1024 * 1024
BENCH_SIZE = 8 * MiB
BENCH_CHUNK = 1 * MiB
REPEATS = 3

def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]

def distinct_blocks(b):
    return len({b[i:i + 16] for i in range(0, len(b), 16)})

def chunks(data, size):
    return [data[i:i + size] for i in range(0, len(data), size)]

def unpad(b):
    u = padding.PKCS7(128).unpadder()
    return u.update(b) + u.finalize()

def ecb_enc(chunk):
    e = Cipher(algorithms.AES(KEY), modes.ECB()).encryptor()
    return e.update(chunk) + e.finalize()

def cbc_dec(args):
    chunk, iv = args
    d = Cipher(algorithms.AES(KEY), modes.CBC(iv)).decryptor()
    return d.update(chunk) + d.finalize()

def ctr_enc(args):
    chunk, offset = args
    ctr = NONCE + (offset // 16).to_bytes(8, "big")
    e = Cipher(algorithms.AES(KEY), modes.CTR(ctr)).encryptor()
    return e.update(chunk) + e.finalize()

def warmup(_):
    time.sleep(0.05)
    return os.getpid()

def ctr_tasks(data, size):
    return [(data[o:o + size], o) for o in range(0, len(data), size)]

def zadanie1():
    with open("dane.bin", "rb") as f:
        data = f.read()
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        par = b"".join(pool.map(ecb_enc, chunks(data, CHUNK)))
    seq = ecb_enc(data)
    print("=== Zadanie 1 ===")
    print("rozmiar danych:", len(data), "B")
    print("rownolegle == sekwencyjnie:", par == seq)
    print("SHA-256:", sha16(seq))
    print("rozne bloki:", distinct_blocks(seq), "/", len(seq) // 16)
    print()

def zadanie2():
    with open("cbc.bin", "rb") as f:
        ct = f.read()
    assert len(ct) % 16 == 0
    tasks = [(ct[o:o + CHUNK], IV if o == 0 else ct[o - 16:o]) for o in range(0, len(ct), CHUNK)]
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        joined = b"".join(pool.map(cbc_dec, tasks))
    par = unpad(joined)
    seq = unpad(cbc_dec((ct, IV)))
    text = par.decode("utf-8")
    print("=== Zadanie 2 ===")
    print("rownolegle == sekwencyjnie:", par == seq)
    print("dlugosc tekstu:", len(par), "B")
    print("SHA-256:", sha16(par))
    print("ostatni wiersz:", text.splitlines()[-1])
    print()

def bench_pool(buf, n):
    t0 = time.perf_counter()
    pool = ProcessPoolExecutor(max_workers=n)
    list(pool.map(warmup, range(n)))
    t1 = time.perf_counter()
    out = b"".join(pool.map(ctr_enc, ctr_tasks(buf, BENCH_CHUNK)))
    t2 = time.perf_counter()
    pool.shutdown(wait=True)
    t3 = time.perf_counter()
    return t2 - t1, t3 - t0, out

def zadanie3():
    with open("dane.bin", "rb") as f:
        data = f.read()
    with ProcessPoolExecutor(max_workers=WORKERS) as pool:
        par = b"".join(pool.map(ctr_enc, ctr_tasks(data, CHUNK)))
    seq = ctr_enc((data, 0))
    print("=== Zadanie 3 ===")
    print("rownolegle == sekwencyjnie:", par == seq)
    print("SHA-256:", sha16(seq))
    print("rozne bloki:", distinct_blocks(seq), "/", len(seq) // 16)
    print()

    buf = os.urandom(BENCH_SIZE)
    ref = ctr_enc((buf, 0))
    size_mib = BENCH_SIZE / MiB

    seq_times = []
    seq_ok = True
    for _ in range(REPEATS):
        t0 = time.perf_counter()
        out = ctr_enc((buf, 0))
        seq_times.append(time.perf_counter() - t0)
        seq_ok = seq_ok and out == ref

    rows = [("sekwencyjnie", statistics.median(seq_times), None, seq_ok)]
    for n in (1, 4):
        proc_times, total_times, ok = [], [], True
        for _ in range(REPEATS):
            p, t, out = bench_pool(buf, n)
            proc_times.append(p)
            total_times.append(t)
            ok = ok and out == ref
        rows.append((f"pula {n}", statistics.median(proc_times), statistics.median(total_times), ok))

    print(f"Pomiar: {size_mib:.0f} MiB, porcja {BENCH_CHUNK // 1024} KiB, {REPEATS} powtorzenia (mediana)")
    print("rdzenie (os.cpu_count):", os.cpu_count())
    print()
    print("| wariant | przetwarzanie [ms] | MiB/s | calosc [ms] | MiB/s | = seq |")
    print("|---|---|---|---|---|---|")
    for name, p, t, ok in rows:
        tot = f"{t * 1000:.1f}" if t is not None else "-"
        tot_tp = f"{size_mib / t:.1f}" if t is not None else "-"
        print(f"| {name} | {p * 1000:.1f} | {size_mib / p:.1f} | {tot} | {tot_tp} | {ok} |")
    print()

if __name__ == "__main__":
    zadanie1()
    zadanie2()
    zadanie3()