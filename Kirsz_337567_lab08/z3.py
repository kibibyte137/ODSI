import getpass
import os
import secrets

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

DANE = "pliki-dla-studentow"
LOGIN = "kibibyte137"
NONCE = 12
TAG = 16
OAEP = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)


class BladFormatu(Exception):
    pass


def czytaj(sciezka):
    with open(sciezka, "rb") as f:
        return f.read()


def zapisz(sciezka, dane):
    with open(sciezka, "wb") as f:
        f.write(dane)


def rozbierz(dane, dlugosc_modulu):
    if len(dane) < 2:
        raise BladFormatu("plik krótszy niż 2 B nagłówka")
    L = int.from_bytes(dane[:2], "big")
    if L != dlugosc_modulu:
        raise BladFormatu(f"L = {L}, a moduł RSA ma {dlugosc_modulu} B")
    if len(dane) < 2 + L + NONCE + TAG:
        raise BladFormatu(f"plik ucięty: {len(dane)} B < {2 + L + NONCE + TAG} B")
    zaszyfrowany_klucz = dane[2:2 + L]
    nonce = dane[2 + L:2 + L + NONCE]
    kryptogram = dane[2 + L + NONCE:]
    return L, zaszyfrowany_klucz, nonce, kryptogram


def odszyfruj(dane, priv):
    L, zaszyfrowany_klucz, nonce, kryptogram = rozbierz(dane, priv.key_size // 8)
    klucz = priv.decrypt(zaszyfrowany_klucz, OAEP)
    return L, AESGCM(klucz).decrypt(nonce, kryptogram, None)


def zaszyfruj(tekst, pub):
    klucz = secrets.token_bytes(32)
    nonce = secrets.token_bytes(NONCE)
    zaszyfrowany_klucz = pub.encrypt(klucz, OAEP)
    kryptogram = AESGCM(klucz).encrypt(nonce, tekst, None)
    return len(zaszyfrowany_klucz).to_bytes(2, "big") + zaszyfrowany_klucz + nonce + kryptogram


print("Odszyfrowanie paczka.bin")
haslo = getpass.getpass("Hasło klucza prywatnego: ").encode("utf-8")
priv = serialization.load_pem_private_key(czytaj(os.path.join(DANE, "klucz_prywatny.pem")), password=haslo)
paczka = czytaj(os.path.join(DANE, "paczka.bin"))
L, tekst = odszyfruj(paczka, priv)
tekst = tekst.decode("utf-8")
print(f"L = {L}, rozmiar pliku = {len(paczka)} B")
print(tekst)

print("\nUtworzenie odpowiedz.bin")
for linia in tekst.splitlines():
    if linia.startswith("Słowo kontrolne"):
        slowo = linia.split(":")[1].strip()
pub = serialization.load_pem_public_key(czytaj(os.path.join(DANE, "klucz_prowadzacego.pem")))
odpowiedz = zaszyfruj(f"{slowo}\n{LOGIN}".encode("utf-8"), pub)
zapisz("odpowiedz.bin", odpowiedz)
print(f"L = {int.from_bytes(odpowiedz[:2], 'big')}, rozmiar pliku = {len(odpowiedz)} B")

print("\nOdszyfrowanie uszkodzonych kopii paczka.bin")
zmieniona = bytearray(paczka)
zmieniona[2 + L + NONCE] ^= 0x01
ucieta = paczka[:2 + L + NONCE + 10]
for nazwa, dane in [("zmieniony bajt kryptogramu", bytes(zmieniona)), ("ucięty plik", ucieta)]:
    try:
        odszyfruj(dane, priv)
        print(f"{nazwa}: PRZYJĘTO")
    except InvalidTag:
        print(f"{nazwa}: ODRZUCONO (błędny tag)")
    except (BladFormatu, ValueError) as e:
        print(f"{nazwa}: ODRZUCONO ({e})")