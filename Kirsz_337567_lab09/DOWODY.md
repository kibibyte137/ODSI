```text
kinia@kawk2 pliki-dla-studentow % docker compose build web
[+] Building 4.8s (12/12) FINISHED
 => [internal] load local bake definitions                                 0.0s
 => => reading from stdin 595B                                             0.0s
 => [internal] load build definition from Dockerfile                       0.0s
 => => transferring dockerfile: 232B                                       0.0s
 => [internal] load metadata for docker.io/library/httpd:2.4-alpine        1.5s
 => [internal] load .dockerignore                                          0.0s
 => => transferring context: 54B                                           0.0s
 => [1/5] FROM docker.io/library/httpd:2.4-alpine@sha256:1552368e778f980c  2.0s
 => => resolve docker.io/library/httpd:2.4-alpine@sha256:1552368e778f980c  0.0s
 => => sha256:918c405d492a1bc01bfb84e56928959b0b20db4e5b907c8 289B / 289B  0.1s
 => => sha256:2fd8f44e7012a5e26f67be39093ae39995f8df80a4b 5.93MB / 5.93MB  0.5s
 => => sha256:fca588cc2d6a167e62e3398bf1d1f71520170e156 11.16MB / 11.16MB  0.9s
 => => sha256:5e6a6621d2723165f9bbb576546af232ffe6a505b17aff3 146B / 146B  0.5s
 => => sha256:adbaecaa007c95a8afbc666e51332238116e712637c59e8 945B / 945B  0.3s
 => => sha256:9da433b04da59ef99c04cb4adb18de4b272fa6f5116 4.21MB / 4.21MB  1.1s
 => => extracting sha256:9da433b04da59ef99c04cb4adb18de4b272fa6f5116efa4e  0.1s
 => => extracting sha256:adbaecaa007c95a8afbc666e51332238116e712637c59e81  0.0s
 => => extracting sha256:5e6a6621d2723165f9bbb576546af232ffe6a505b17aff3b  0.0s
 => => extracting sha256:4f4fb700ef54461cfa02571ae0db9a0dc1e0cdb5577484a6  0.0s
 => => extracting sha256:fca588cc2d6a167e62e3398bf1d1f71520170e156d63b1fd  0.2s
 => => extracting sha256:2fd8f44e7012a5e26f67be39093ae39995f8df80a4bef1ab  0.1s
 => => extracting sha256:918c405d492a1bc01bfb84e56928959b0b20db4e5b907c8f  0.0s
 => [internal] load build context                                          0.0s
 => => transferring context: 1.89kB                                        0.0s
 => [2/5] RUN apk add --no-cache openssl curl                              0.7s
 => [3/5] COPY httpd.conf /usr/local/apache2/conf/httpd.conf               0.0s
 => [4/5] COPY www/ /usr/local/apache2/htdocs/                             0.0s
 => [5/5] COPY www-mtls/ /usr/local/apache2/htdocs-mtls/                   0.0s
 => exporting to image                                                     0.4s
 => => exporting layers                                                    0.0s
 => => exporting manifest sha256:ea607ca35d9d4fa7fb7e1e573e69f058f66591b8  0.0s
 => => exporting config sha256:bfdc2d29581077b8c077494575719ed576c15540b7  0.0s
 => => exporting attestation manifest sha256:8f5260bf73ed0de0f9532b599421  0.0s
 => => exporting manifest list sha256:f9445a5e16cc1f89613215a3ea7ef63fa84  0.0s
 => => naming to docker.io/library/ochrona-danych-lab09:local              0.0s
 => => unpacking to docker.io/library/ochrona-danych-lab09:local           0.3s
 => resolving provenance for metadata file                                 0.0s
[+] build 1/1
 ✔ Image ochrona-danych-lab09:local Built                                   4.8s
kinia@kawk2 pliki-dla-studentow % docker compose up -d web
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
[+] up 1/1
 ✔ Container pliki-dla-studentow-web-1 Started                              0.2s
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia version
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-67bd248fad98 Creating
Container pliki-dla-studentow-narzedzia-run-67bd248fad98 Created
OpenSSL 3.5.10 1 Dec 2026 (Library: OpenSSL 3.5.10 1 Dec 2026)
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -aes256 -out ca.key
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-15f2a7e32630 Creating
Container pliki-dla-studentow-narzedzia-run-15f2a7e32630 Created
Enter PEM pass phrase:
Verifying - Enter PEM pass phrase:
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia req -new -x509 -key ca.key -sha256 -days 30 -subj "/CN=Lab9 CA kibibyte137" -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" -out ca.crt
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-2c66bcb7f9b0 Creating
Container pliki-dla-studentow-narzedzia-run-2c66bcb7f9b0 Created
Enter pass phrase for ca.key:
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia x509 -in ca.crt -noout -text
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-61c16a1529fd Creating
Container pliki-dla-studentow-narzedzia-run-61c16a1529fd Created
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            3f:30:3e:9c:94:e4:60:2b:b2:6a:e9:a0:ea:5c:9b:03:9b:6b:29:f3
        Signature Algorithm: ecdsa-with-SHA256
        Issuer: CN=Lab9 CA kibibyte137
        Validity
            Not Before: Dec  8 15:43:20 2026 GMT
            Not After : Jan  7 15:43:20 2027 GMT
        Subject: CN=Lab9 CA kibibyte137
        Subject Public Key Info:
            Public Key Algorithm: id-ecPublicKey
                Public-Key: (256 bit)
                pub:
                    04:39:ef:99:a9:64:73:79:87:f7:09:d2:8b:1b:26:
                    1f:54:bc:91:87:95:87:53:f9:14:4e:74:4b:44:b7:
                    bd:82:4a:85:88:db:ad:49:37:72:f7:73:e3:9c:df:
                    02:23:94:67:5b:0a:40:b0:06:b4:d6:0b:1d:93:4f:
                    76:a8:f7:d7:c0
                ASN1 OID: prime256v1
                NIST CURVE: P-256
        X509v3 extensions:
            X509v3 Subject Key Identifier:
                81:C6:48:FE:EF:00:AC:77:D8:85:F3:75:AD:E6:45:FD:F9:47:54:0A
            X509v3 Authority Key Identifier:
                81:C6:48:FE:EF:00:AC:77:D8:85:F3:75:AD:E6:45:FD:F9:47:54:0A
            X509v3 Basic Constraints: critical
                CA:TRUE
            X509v3 Key Usage: critical
                Certificate Sign, CRL Sign
    Signature Algorithm: ecdsa-with-SHA256
    Signature Value:
        30:45:02:21:00:b9:42:0b:e8:d7:1b:92:8f:f5:95:a1:3e:1b:
        f2:32:95:f3:f2:96:b6:28:2e:1a:e5:a5:f2:26:24:a0:b3:17:
        e9:02:20:38:19:0a:bc:90:a4:de:d6:fb:54:b7:64:63:13:61:
        cf:f1:90:36:b3:8b:86:be:7b:9c:ba:6c:7a:b6:c6:de:4f
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out serwer.key
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-b32cd168e4f5 Creating
Container pliki-dla-studentow-narzedzia-run-b32cd168e4f5 Created
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia req -new -key serwer.key -subj "/CN=localhost" -out serwer.csr
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-f0be3c9b58ff Creating
Container pliki-dla-studentow-narzedzia-run-f0be3c9b58ff Created
kinia@kawk2 pliki-dla-studentow % cat > pki/serwer.ext <<'EOF'
subjectAltName = DNS:localhost
extendedKeyUsage = serverAuth
keyUsage = critical, digitalSignature
basicConstraints = critical, CA:FALSE
EOF
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia x509 -req -in serwer.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile serwer.ext -out serwer.crt
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-a3df6c6e6ba9 Creating
Container pliki-dla-studentow-narzedzia-run-a3df6c6e6ba9 Created
Certificate request self-signature ok
subject=CN=localhost
Enter pass phrase for ca.key:
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslserver serwer.crt
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-70c2398ee6a4 Creating
Container pliki-dla-studentow-narzedzia-run-70c2398ee6a4 Created
serwer.crt: OK
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia x509 -in serwer.crt -noout -text
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-0a865096e877 Creating
Container pliki-dla-studentow-narzedzia-run-0a865096e877 Created
Certificate:
    Data:
        Version: 3 (0x2)
        Serial Number:
            6d:de:36:f9:39:2a:c0:f2:07:84:19:fb:21:fc:07:93:9e:4a:05:19
        Signature Algorithm: ecdsa-with-SHA256
        Issuer: CN=Lab9 CA kibibyte137
        Validity
            Not Before: Dec  8 15:44:17 2026 GMT
            Not After : Jan  7 15:44:17 2027 GMT
        Subject: CN=localhost
        Subject Public Key Info:
            Public Key Algorithm: id-ecPublicKey
                Public-Key: (256 bit)
                pub:
                    04:78:d7:17:77:ee:04:6b:92:46:fa:de:6d:1f:fc:
                    cb:96:13:47:7e:21:9a:52:d3:40:a7:09:aa:a2:f4:
                    f4:1a:70:20:74:39:8b:0c:4a:bd:c5:4f:18:f9:d5:
                    8a:3c:05:68:a1:76:29:fc:3c:fb:88:15:85:a4:ba:
                    aa:04:09:23:2a
                ASN1 OID: prime256v1
                NIST CURVE: P-256
        X509v3 extensions:
            X509v3 Subject Alternative Name:
                DNS:localhost
            X509v3 Extended Key Usage:
                TLS Web Server Authentication
            X509v3 Key Usage: critical
                Digital Signature
            X509v3 Basic Constraints: critical
                CA:FALSE
            X509v3 Subject Key Identifier:
                4B:C2:A2:9E:0D:54:53:A7:ED:FA:C9:94:67:93:48:56:36:6E:24:A0
            X509v3 Authority Key Identifier:
                81:C6:48:FE:EF:00:AC:77:D8:85:F3:75:AD:E6:45:FD:F9:47:54:0A
    Signature Algorithm: ecdsa-with-SHA256
    Signature Value:
        30:45:02:21:00:c5:31:43:c9:dc:4e:6f:af:b1:65:bd:ae:7d:
        9d:e4:99:78:4c:3d:ae:20:15:67:f2:f0:e8:33:d3:cc:47:81:
        d1:02:20:74:20:7a:a6:9c:45:0d:15:b7:c9:df:14:0d:a0:9d:
        3c:26:0f:c8:dc:a3:cc:ed:4f:90:b6:54:13:89:7c:dc:b5
kinia@kawk2 pliki-dla-studentow % cat > konfiguracja/tls.conf <<'EOF'
# Wlasna konfiguracja TLS (zadanie 2) i mTLS (zadanie 3) wpisz ponizej.
# Klucze i certyfikaty sa w kontenerze w katalogu /pki. Format logu: tls.

Listen 8443
<VirtualHost *:8443>
    ServerName localhost
    SSLEngine on
    SSLCertificateFile /pki/serwer.crt
    SSLCertificateKeyFile /pki/serwer.key
    SSLProtocol -all +TLSv1.2 +TLSv1.3
    CustomLog /proc/self/fd/1 tls
</VirtualHost>
EOF
kinia@kawk2 pliki-dla-studentow % docker compose exec web httpd -t
Syntax OK
kinia@kawk2 pliki-dla-studentow % docker compose restart web
[+] restart 0/1
 ⠹ Container pliki-dla-studentow-web-1 Restarting                           1.3s
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://localhost:8443/; echo "exit=$?"'
200
exit=0
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" https://localhost:8443/; echo "exit=$?"'
curl: (60) SSL certificate OpenSSL verify result: unable to get local issuer certificate (20)
More details here: https://curl.se/docs/sslcerts.html

curl failed to verify the legitimacy of the server and therefore could not
establish a secure connection to it. To learn more about this situation and
how to fix it, please visit the webpage mentioned above.
000
exit=60
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://127.0.0.1:8443/; echo "exit=$?"'
curl: (60) SSL: no alternative certificate subject name matches target IPv4 address '127.0.0.1'
More details here: https://curl.se/docs/sslcerts.html

curl failed to verify the legitimacy of the server and therefore could not
establish a secure connection to it. To learn more about this situation and
how to fix it, please visit the webpage mentioned above.
000
exit=60
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c "openssl s_client -connect localhost:8443 -CAfile /pki/ca.crt -verify_hostname localhost -verify_return_error -brief </dev/null"
Connecting to ::1
Can't use SSL_get_servername
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN=localhost
Hash used: SHA256
Signature type: ecdsa_secp256r1_sha256
Verification: OK
Verified peername: localhost
Negotiated TLS1.3 group: X25519MLKEM768
DONE
kinia@kawk2 pliki-dla-studentow % docker compose logs --tail 30 web
web-1  | [Tue Dec 08 15:40:08.965132 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:40:08.965684 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:40:08.965707 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:40:08.966363 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:40:08.966418 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:40:08.966425 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:40:08.966935 2026] [mpm_event:notice] [pid 1:tid 1] AH00489: Apache/2.4.71 (Unix) OpenSSL/3.5.10 configured -- resuming normal operations
web-1  | [Tue Dec 08 15:40:08.966942 2026] [core:notice] [pid 1:tid 1] AH00094: Command line: 'httpd -D FOREGROUND'
web-1  | [Tue Dec 08 15:45:32.142146 2026] [mpm_event:notice] [pid 1:tid 1] AH00492: caught SIGWINCH, shutting down gracefully
web-1  | [Tue Dec 08 15:45:33.391982 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:45:33.392450 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:45:33.392455 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:45:33.393848 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:45:33.394187 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:45:33.394822 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:45:33.394860 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:45:33.394864 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:45:33.395239 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:45:33.395445 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:45:33.395738 2026] [mpm_event:notice] [pid 1:tid 1] AH00489: Apache/2.4.71 (Unix) OpenSSL/3.5.10 configured -- resuming normal operations
web-1  | [Tue Dec 08 15:45:33.395745 2026] [core:notice] [pid 1:tid 1] AH00094: Command line: 'httpd -D FOREGROUND'
web-1  | [Tue Dec 08 15:45:41.110024 2026] [ssl:info] [pid 10:tid 28] [client ::1:54880] AH01964: Connection to child 129 established (server localhost:443)
web-1  | ::1 [08/Dec/2026:15:45:41 +0000] "GET / HTTP/1.1" 200 TLSv1.3 klient="-" weryfikacja=NONE
web-1  | [Tue Dec 08 15:45:45.920886 2026] [ssl:info] [pid 10:tid 31] [client ::1:54886] AH01964: Connection to child 130 established (server localhost:443)
web-1  | [Tue Dec 08 15:45:54.922488 2026] [ssl:info] [pid 9:tid 14] [client 127.0.0.1:50938] AH01964: Connection to child 64 established (server localhost:443)
web-1  | [Tue Dec 08 15:46:01.741721 2026] [ssl:info] [pid 9:tid 16] [client ::1:58216] AH01964: Connection to child 65 established (server localhost:443)
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out klient.key
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-8509a852b102 Creating
Container pliki-dla-studentow-narzedzia-run-8509a852b102 Created
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia req -new -key klient.key -subj "/CN=student-kibibyte137" -out klient.csr
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-650185950669 Creating
Container pliki-dla-studentow-narzedzia-run-650185950669 Created
kinia@kawk2 pliki-dla-studentow % cat > pki/klient.ext <<'EOF'
extendedKeyUsage = clientAuth
keyUsage = critical, digitalSignature
basicConstraints = critical, CA:FALSE
EOF
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia x509 -req -in klient.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile klient.ext -out klient.crt
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-f89ef6953873 Creating
Container pliki-dla-studentow-narzedzia-run-f89ef6953873 Created
Certificate request self-signature ok
subject=CN=student-kibibyte137
Enter pass phrase for ca.key:
kinia@kawk2 pliki-dla-studentow % docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslclient klient.crt
WARN[0000] Found orphan containers (pliki-dla-studentow-zbieracz-1) for this project. If you removed or renamed this service in your compose file, you can run this command with the --remove-orphans flag to clean it up.
Container pliki-dla-studentow-narzedzia-run-3d946c04905a Creating
Container pliki-dla-studentow-narzedzia-run-3d946c04905a Created
klient.crt: OK
kinia@kawk2 pliki-dla-studentow % cat >> konfiguracja/tls.conf <<'EOF'

Listen 9443
<VirtualHost *:9443>
    ServerName localhost
    DocumentRoot /usr/local/apache2/htdocs-mtls
    SSLEngine on
    SSLCertificateFile /pki/serwer.crt
    SSLCertificateKeyFile /pki/serwer.key
    SSLProtocol -all +TLSv1.2 +TLSv1.3
    SSLCACertificateFile /pki/ca.crt
    SSLVerifyClient require
    SSLVerifyDepth 1
    CustomLog /proc/self/fd/1 tls
</VirtualHost>
EOF
kinia@kawk2 pliki-dla-studentow % docker compose exec web httpd -t
Syntax OK
kinia@kawk2 pliki-dla-studentow % docker compose restart web
[+] restart 0/1
 ⠹ Container pliki-dla-studentow-web-1 Restarting                           1.3s
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://localhost:9443/; echo "exit=$?"'
curl: (56) OpenSSL SSL_read: OpenSSL/3.5.10: error:0A00045C:SSL routines::tlsv13 alert certificate required, errno 0
000
exit=56
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt --cert /pki/klient.crt --key /pki/klient.key https://localhost:9443/; echo "exit=$?"'
200
exit=0
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt --cert /pki/obce/klient-obcy.crt --key /pki/obce/klient-obcy.key https://localhost:9443/; echo "exit=$?"'
curl: (56) OpenSSL SSL_read: OpenSSL/3.5.10: error:0A000418:SSL routines::tlsv1 alert unknown ca, errno 0
000
exit=56
kinia@kawk2 pliki-dla-studentow % docker compose logs --tail 40 web
web-1  | [Tue Dec 08 15:45:33.394822 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:45:33.394860 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:45:33.394864 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:45:33.395239 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:45:33.395445 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:45:33.395738 2026] [mpm_event:notice] [pid 1:tid 1] AH00489: Apache/2.4.71 (Unix) OpenSSL/3.5.10 configured -- resuming normal operations
web-1  | [Tue Dec 08 15:45:33.395745 2026] [core:notice] [pid 1:tid 1] AH00094: Command line: 'httpd -D FOREGROUND'
web-1  | [Tue Dec 08 15:45:41.110024 2026] [ssl:info] [pid 10:tid 28] [client ::1:54880] AH01964: Connection to child 129 established (server localhost:443)
web-1  | ::1 [08/Dec/2026:15:45:41 +0000] "GET / HTTP/1.1" 200 TLSv1.3 klient="-" weryfikacja=NONE
web-1  | [Tue Dec 08 15:45:45.920886 2026] [ssl:info] [pid 10:tid 31] [client ::1:54886] AH01964: Connection to child 130 established (server localhost:443)
web-1  | [Tue Dec 08 15:45:54.922488 2026] [ssl:info] [pid 9:tid 14] [client 127.0.0.1:50938] AH01964: Connection to child 64 established (server localhost:443)
web-1  | [Tue Dec 08 15:46:01.741721 2026] [ssl:info] [pid 9:tid 16] [client ::1:58216] AH01964: Connection to child 65 established (server localhost:443)
web-1  | [Tue Dec 08 15:48:22.026400 2026] [mpm_event:notice] [pid 1:tid 1] AH00492: caught SIGWINCH, shutting down gracefully
web-1  | [Tue Dec 08 15:48:23.280533 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:48:23.281237 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:48:23.281246 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:48:23.283128 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:48:23.283558 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:48:23.284054 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:48:23.284285 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:48:23.284988 2026] [ssl:info] [pid 1:tid 1] AH01883: Init: Initialized OpenSSL library
web-1  | [Tue Dec 08 15:48:23.285040 2026] [ssl:info] [pid 1:tid 1] AH01887: Init: Initializing (virtual) servers for SSL
web-1  | [Tue Dec 08 15:48:23.285045 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:48:23.285543 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:48:23.285751 2026] [ssl:info] [pid 1:tid 1] AH01914: Configuring server localhost:443 for SSL protocol
web-1  | [Tue Dec 08 15:48:23.286090 2026] [ssl:info] [pid 1:tid 1] AH02568: Certificate and private key localhost:443:0 configured from /pki/serwer.crt and /pki/serwer.key
web-1  | [Tue Dec 08 15:48:23.286288 2026] [ssl:info] [pid 1:tid 1] AH01876: mod_ssl/2.4.71 compiled against Server: Apache/2.4.71, Library: OpenSSL/3.5.10
web-1  | [Tue Dec 08 15:48:23.286581 2026] [mpm_event:notice] [pid 1:tid 1] AH00489: Apache/2.4.71 (Unix) OpenSSL/3.5.10 configured -- resuming normal operations
web-1  | [Tue Dec 08 15:48:23.286588 2026] [core:notice] [pid 1:tid 1] AH00094: Command line: 'httpd -D FOREGROUND'
web-1  | [Tue Dec 08 15:48:33.089670 2026] [ssl:info] [pid 10:tid 20] [client ::1:45672] AH01964: Connection to child 128 established (server localhost:443)
web-1  | [Tue Dec 08 15:48:33.091285 2026] [ssl:info] [pid 10:tid 20] [client ::1:45672] AH02008: SSL library error 1 in handshake (server localhost:443)
web-1  | [Tue Dec 08 15:48:33.091305 2026] [ssl:info] [pid 10:tid 20] SSL Library Error: error:0A0000C7:SSL routines::peer did not return a certificate -- No CAs known to server for verification?
web-1  | [Tue Dec 08 15:48:33.091309 2026] [ssl:info] [pid 10:tid 20] [client ::1:45672] AH01998: Connection closed to child 128 with abortive shutdown (server localhost:443)
web-1  | [Tue Dec 08 15:48:37.606469 2026] [ssl:info] [pid 10:tid 23] [client ::1:45674] AH01964: Connection to child 129 established (server localhost:443)
web-1  | ::1 [08/Dec/2026:15:48:37 +0000] "GET / HTTP/1.1" 200 TLSv1.3 klient="student-kibibyte137" weryfikacja=SUCCESS
web-1  | [Tue Dec 08 15:48:43.582466 2026] [ssl:info] [pid 9:tid 18] [client ::1:34658] AH01964: Connection to child 64 established (server localhost:443)
web-1  | [Tue Dec 08 15:48:43.584043 2026] [ssl:info] [pid 9:tid 18] [client ::1:34658] AH02276: Certificate Verification: Error (20): unable to get local issuer certificate [subject: CN=klient-obcy / issuer: CN=Obce CA (fikcyjne) / serial: 73DE64320ABDCEA8E25AC55B22D42E1E51399E6B / notbefore: Nov  2 17:55:34 2026 GMT / notafter: Oct 30 17:55:34 2036 GMT]
web-1  | [Tue Dec 08 15:48:43.584075 2026] [ssl:info] [pid 9:tid 18] [client ::1:34658] AH02008: SSL library error 1 in handshake (server localhost:443)
web-1  | [Tue Dec 08 15:48:43.584091 2026] [ssl:info] [pid 9:tid 18] SSL Library Error: error:0A000086:SSL routines::certificate verify failed
web-1  | [Tue Dec 08 15:48:43.584098 2026] [ssl:info] [pid 9:tid 18] [client ::1:34658] AH01998: Connection closed to child 64 with abortive shutdown (server localhost:443)
kinia@kawk2 pliki-dla-studentow % docker compose exec web sh -c 'curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://localhost:8443/; echo "exit=$?"'
200
exit=0
```