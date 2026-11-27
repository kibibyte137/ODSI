import re
import time

PLIK = "pliki-dla-studentow/male_rsa.txt"

def potega_mod(podstawa, wykladnik, modul):
    if modul == 1:
        return 0
    wynik = 1
    podstawa %= modul
    while wykladnik > 0:
        if wykladnik & 1:
            wynik = (wynik * podstawa) % modul
        podstawa = (podstawa * podstawa) % modul
        wykladnik >>= 1
    return wynik

def testy_potegowania():
    assert potega_mod(4, 13, 497) == 445
    for n in (2, 7, 497):
        assert potega_mod(5, 0, n) == 1
    print("Testy potęgowania: OK")

def faktoryzuj(n):
    if n % 2 == 0:
        return 2, n // 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d, n // d
        d += 2
    raise ValueError("n jest liczbą pierwszą")

def wczytaj(sciezka):
    liczby = [int(x) for x in re.findall(r"\d+", open(sciezka, encoding="utf-8").read())]
    return liczby[0], liczby[1], liczby[2:]

testy_potegowania()
n, e, c = wczytaj(PLIK)
print(f"n = {n} ({n.bit_length()} bitów), e = {e}, bloków: {len(c)}")

t0 = time.perf_counter()
p, q = faktoryzuj(n)
czas = time.perf_counter() - t0
assert p * q == n
print(f"p = {p}\nq = {q}\nczas faktoryzacji: {czas:.3f} s")

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
assert (e * d) % phi == 1
print(f"phi(n) = {phi}\nd = {d}\n(e*d) mod phi = {(e * d) % phi}")

bajty = b"".join(potega_mod(blok, d, n).to_bytes(4, "big") for blok in c)
tekst = bajty.decode("utf-8")
print("Odszyfrowany tekst:", repr(tekst.rstrip(" ")))
