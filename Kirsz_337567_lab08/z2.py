import glob
import os

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

DANE = "pliki-dla-studentow"
LOGIN = "kibibyte137"
PRYWATNY = "prywatne/moj_klucz_prywatny.pem"
PUBLICZNY = "moj_klucz_publiczny.pem"
PSS = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32)

def czytaj(sciezka):
    with open(sciezka, "rb") as f:
        return f.read()

def zapisz(sciezka, dane):
    with open(sciezka, "wb") as f:
        f.write(dane)

def weryfikuj(klucz, dane, podpis):
    try:
        klucz.verify(podpis, dane, PSS, hashes.SHA256())
        return True
    except (InvalidSignature, ValueError):
        return False

def status(ok):
    return "OK" if ok else "BŁĄD"

print("Weryfikacja dokumentów")
klucz_podpisu = serialization.load_pem_public_key(czytaj(os.path.join(DANE, "klucz_podpisu.pem")))
for doc in sorted(glob.glob(os.path.join(DANE, "dokumenty", "*.txt"))):
    ok = weryfikuj(klucz_podpisu, czytaj(doc), czytaj(doc + ".sig"))
    print(f"{os.path.basename(doc)}: {status(ok)}")

print("\nWłasna para kluczy i podpis")
if os.path.exists(PRYWATNY):
    priv = serialization.load_pem_private_key(czytaj(PRYWATNY), password=None)
    print(f"użyto istniejącego klucza {PRYWATNY}")
else:
    os.makedirs(os.path.dirname(PRYWATNY), exist_ok=True)
    priv = rsa.generate_private_key(public_exponent=65537, key_size=3072)
    pem_prywatny = priv.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    zapisz(PRYWATNY, pem_prywatny)
    os.chmod(PRYWATNY, 0o600)
    print(f"wygenerowano nowy klucz RSA 3072 b: {PRYWATNY}")

pub = priv.public_key()
pem_publiczny = pub.public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
zapisz(PUBLICZNY, pem_publiczny)
tresc = f"Laboratorium 8: {LOGIN}".encode("utf-8")
zapisz("podpis.txt", tresc)
podpis = priv.sign(tresc, PSS, hashes.SHA256())
zapisz("podpis.txt.sig", podpis)
print(f"zapisano podpis.txt, podpis.txt.sig ({len(podpis)} B), {PUBLICZNY}")

print("\nWeryfikacja przed i po zmianie jednego bajtu")
dane = czytaj("podpis.txt")
podpis = czytaj("podpis.txt.sig")
kopia = bytearray(dane)
kopia[-1] ^= 0x01
kopia = bytes(kopia)
zapisz("prywatne/podpis_kopia.txt", kopia)
print(f"przed zmianą: {status(weryfikuj(pub, dane, podpis))}")
print(f"po zmianie ({dane[-1:].decode()} -> {kopia[-1:].decode()}): {status(weryfikuj(pub, kopia, podpis))}")