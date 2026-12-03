# cw.vossiek.io

Passwortgeschützte Videoseite (GitHub Pages). Video, Standbild und Titel liegen nur verschlüsselt im Repo
(AES-256-GCM, Schlüssel per PBKDF2-SHA256 aus dem Passwort). Der Browser entschlüsselt nach Passworteingabe
lokal; ohne Passwort ist der Inhalt auch über die Dateien direkt nicht lesbar.

- `index.html` – Passwortabfrage, Entschlüsselung (Web Crypto), Player (`playsinline`)
- `params.json` – Salt und Iterationszahl
- `meta.enc`, `poster.enc`, `video.enc` – verschlüsselte Inhalte (je 12 Byte IV + Chiffretext)

Neu verschlüsseln (z. B. anderes Passwort oder Video): Quelldateien `video.mp4` (H.264/AAC, `+faststart`)
und `poster.jpg` vorbereiten und mit `python3 tools/encrypt.py PASSWORT QUELLORDNER .` neu erzeugen; dabei entsteht ein neues Salt.

## Veröffentlichung

GitHub Pages: Source „Deploy from a branch“, `main`, `/ (root)`. Custom Domain `cw.vossiek.io` (Datei `CNAME`),
DNS: CNAME `cw` → `vossiek.github.io`.
