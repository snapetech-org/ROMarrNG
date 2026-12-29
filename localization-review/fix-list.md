# Localization fix list

Audit of 2026-12-28. This was the list of what to fix.

## Status, 2026-12-29

Machine fixes by `gpt-6-luna` were applied: 1,892 translations changed. 101 listed items were judged correct as they stand (mostly names and loanwords) and left alone. Variables and alphabets were checked by script; no native speaker has reviewed the wording. The findings below are the original audit.

## How this was checked

- **Scripted checks, every string:** 104,860 translations across 35 locales.
- **Model review, sample only:** `gpt-6-luna` read 1,400 translations (1.3% of the total). Strings outside the sample have not been reviewed for meaning.
- Findings are machine judgements. Confirm each before changing it.
- `fix-list.json` beside this file lists every item.

## Summary

| Check | Translations | Distinct strings |
| --- | ---: | ---: |
| Missing | 473 | 29 |
| Left in English or wrong script | 157 | 11 |
| Model review: high | 4 | |
| Model review: medium | 21 | |
| Model review: low | 7 | |

## Model review findings

| Severity | Locale | Key | English | Now | Problem | Suggested |
| --- | --- | --- | --- | --- | --- | --- |
| high | fi | `host setup` | `host setup` | `isäntäympäristön asennusohjeesta` | The Finnish means “from the host setup guide,” not “host setup.” | `isäntäasetukset` |
| high | tr | `to use both at the same time. Each grab goes to a client tha…` | `to use both at the same time. Each grab goes to a client that accepts its protocol.` | `sayfasında yapılandırın. Her indirme isteği, ilgili protokolü destekleyen bir istemciye gö…` | Adds an unrelated instruction about configuring a page and omits using both at once. | `İkisini aynı anda kullanmak için. Her indirme, ilgili protokolü kabul eden bir istemciye g…` |
| high | uz | `to use both at the same time. Each grab goes to a client tha…` | `to use both at the same time. Each grab goes to a client that accepts its protocol.` | `bo‘limidan foydalaning. Shunda ikkalasi bir vaqtda ishlaydi. Har bir yuklab olish vazifasi…` | Adds an unrelated section reference and changes the sentence’s meaning. | `Ikkalasidan bir vaqtda foydalanish uchun. Har bir yuklab olish vazifasi tegishli protokoln…` |
| high | zh-hant | `, or add the file to` | `, or add the file to` | `，或透過提取要求將檔案加入` | Adds “via pull request,” which is absent from the source. | `，或將檔案加入` |
| medium | ar | `goes to your Usenet client, a` | `goes to your Usenet client, a` | `يُرسل إلى برنامج Usenet، وملف` | Adds “file” and a conjunction absent from the English fragment. | `يُرسل إلى عميل Usenet الخاص بك،` |
| medium | bg | `goes to your Usenet client, a` | `goes to your Usenet client, a` | `се изпраща към клиента ви за Usenet, а файл във формат` | Adds an unrelated file-format clause absent from the English fragment. | `се изпраща към клиента ви за Usenet` |
| medium | bn | `goes to your Usenet client, a` | `goes to your Usenet client, a` | `যাবে আপনার Usenet ক্লায়েন্টে,` | Adds no new meaning, but omits the source fragment’s trailing “a” connector. | `যাবে আপনার Usenet ক্লায়েন্টে, একটি` |
| medium | cs | `Fill gaps: use one only where no dump is in your regions` | `Fill gaps: use one only where no dump is in your regions` | `Doplnit chybějící hry: použít překlad, jen když není kopie z žádného z vašich regionů` | Adds “games” and narrows “dump” to a copy; the source means fill missing entries using a translation only when needed. | `Doplnit mezery: použít překlad pouze tam, kde ve vašich regionech žádný dump není` |
| medium | da | `Fill gaps: use one only where no dump is in your regions` | `Fill gaps: use one only where no dump is in your regions` | `Udfyld huller: brug kun en oversættelse, hvis der ikke er en dump fra en af dine regioner` | “En dump” is ungrammatical Danish, and the condition is phrased as no dump from any region. | `Udfyld huller: brug kun en oversættelse, hvis der ikke findes et dump i dine regioner` |
| medium | de | `Shows the latest grab, import or failure on a Domoticz Text …` | `Shows the latest grab, import or failure on a Domoticz Text device and can add it to the D…` | `Zeigt den letzten Abruf, Import oder Fehler auf einem Domoticz-Gerät vom Typ Text an und k…` | “Abruf” means retrieval/request, not a download grab. | `Zeigt den letzten Download, Import oder Fehler auf einem Domoticz-Gerät vom Typ Text an un…` |
| medium | el | `That tab then shows` | `That tab then shows` | `Στη συνέχεια, η καρτέλα εμφανίζει το μήνυμα` | Adds “the message”; the English only says what the tab shows. | `Στη συνέχεια, η καρτέλα εμφανίζει` |
| medium | el | `Update checks follow the installed build:` | `Update checks follow the installed build:` | `Ο έλεγχος για ενημερώσεις ακολουθεί το κανάλι της εγκατεστημένης έκδοσης:` | Changes the installed build to its release channel, which is more specific than the source. | `Οι έλεγχοι ενημερώσεων ακολουθούν την εγκατεστημένη έκδοση:` |
| medium | he | `Stage selected files` | `Stage selected files` | `העברה להכנה לייבוא` | The translation says files are moved for import, changing the meaning of “stage.” | `הכנת הקבצים שנבחרו` |
| medium | hi | `Stage selected files` | `Stage selected files` | `चुनी हुई फ़ाइलें अस्थायी तौर पर रखें` | “Temporarily keep” omits preparing files for the next workflow step. | `चुनी हुई फ़ाइलें तैयार करें` |
| medium | hu | `Keep it healthy` | `Keep it healthy` | `Karbantartás` | “Maintenance” loses the meaning of keeping something healthy. | `Tartsd jó állapotban` |
| medium | id | `Health, Library Doctor & support bundle` | `Health, Library Doctor & support bundle` | `Kesehatan, Dokter Koleksi & paket dukungan` | “Dokter Koleksi” reads as a literal doctor, not a library diagnostic tool. | `Kesehatan, Diagnostik Koleksi & paket dukungan` |
| medium | id | `They share a record number, which only means something insid…` | `They share a record number, which only means something inside one library, so they may be …` | `Keduanya punya nomor entri yang sama, tetapi nomor itu hanya berlaku di pustaka masing-mas…` | “Masing-masing” suggests each record has its own library; the source says one shared library. | `Keduanya punya nomor entri yang sama, tetapi nomor itu hanya bermakna di dalam satu pustak…` |
| medium | ms | `Pushes grabs, imports and failures from your LINE Official A…` | `Pushes grabs, imports and failures from your LINE Official Account to you or a group, thro…` | `Menghantar pemberitahuan tentang pengambilan, import dan kegagalan daripada LINE Official …` | “Pengambilan” means taking or collecting; it doesn’t convey grabs as downloads. | `Menghantar pemberitahuan tentang muat turun, import dan kegagalan daripada LINE Official A…` |
| medium | nb | `Pushes grabs, imports and failures from your LINE Official A…` | `Pushes grabs, imports and failures from your LINE Official Account to you or a group, thro…` | `Sender varsler om nedlastinger, importer og feil fra din LINE Official Account til deg ell…` | “Nedlastinger” means downloads, while “grabs” refers to acquisitions here. | `Sender varsler om anskaffelser, importer og feil fra din LINE Official Account til deg ell…` |
| medium | nb | `Save & Open Shell` | `Save & Open Shell` | `Lagre og åpne skallet` | “Skallet” means the physical shell, not a command-line shell. | `Lagre og åpne terminalen` |
| medium | nl | `Find, verify, and organize your games in minutes. Press` | `Find, verify, and organize your games in minutes. Press` | `Vind, controleer en organiseer je games in een paar minuten. Klik op` | “Klik op” means click on, but the English only says press. | `Vind, controleer en organiseer je games in een paar minuten. Druk op` |
| medium | nl | `Pushes grabs, imports and failures from your LINE Official A…` | `Pushes grabs, imports and failures from your LINE Official Account to you or a group, thro…` | `Stuurt meldingen over gestarte downloads, imports en fouten vanuit je LINE Official Accoun…` | “Gestarte downloads” means started downloads, which narrows the meaning of grabs. | `Stuurt meldingen over opgehaalde games, imports en fouten vanuit je LINE Official Account …` |
| medium | pl | `Pushes grabs, imports and failures from your LINE Official A…` | `Pushes grabs, imports and failures from your LINE Official Account to you or a group, thro…` | `Wysyła powiadomienia o pobraniach, importach i błędach z twojego konta LINE Official Accou…` | “Pobrania” means downloads, which may not cover all acquisitions meant by grabs. | `Wysyła powiadomienia o pozyskanych grach, importach i błędach z Twojego konta LINE Officia…` |
| medium | sv | `Optical drive emulators and console loaders` | `Optical drive emulators and console loaders` | `Optiska enhetsemulatorer och konsolladdare` | “Konsolladdare” means console chargers, not game loaders. | `Emulatorer för optiska enheter och konsolladdare för spel` |
| medium | th | `I understand offload deletes each local file after it is upl…` | `I understand offload deletes each local file after it is uploaded and checked` | `ฉันเข้าใจว่าการย้ายไปยังคลาวด์จะลบไฟล์แต่ละไฟล์ในเครื่องหลังจากอัปโหลดและตรวจสอบแล้ว` | “Offload” is translated as moving to the cloud, which may incorrectly imply cloud storage. | `ฉันเข้าใจว่าการถ่ายโอนจะลบไฟล์แต่ละไฟล์ในเครื่องหลังจากอัปโหลดและตรวจสอบแล้ว` |
| low | cs | `Lists the library servers, players, frontends, feeds and DAT…` | `Lists the library servers, players, frontends, feeds and DAT projects ROMarr works with, w…` | `Uvádí knihovní servery, přehrávače, herní rozhraní, kanály a projekty DAT, se kterými ROMa…` | “Přehrávače” means media players, not game players or frontends. | `Uvádí knihovní servery, herní klienty, frontendy, kanály a projekty DAT, se kterými ROMarr…` |
| low | cs | `Shows the game ROMarr launched, its platform and play time i…` | `Shows the game ROMarr launched, its platform and play time in your Discord status, and cle…` | `Ve stavu na Discordu zobrazuje hru spuštěnou přes ROMarr, její platformu a dobu hraní. Jak…` | “Jakmile přestanete hrát” says when you stop playing, while the status clears when the game stops. | `Ve stavu na Discordu zobrazuje hru spuštěnou přes ROMarr, její platformu a dobu hraní. Po …` |
| low | da | `Output folder (optional)` | `Output folder (optional)` | `Destinationsmappe (valgfri)` | “Destinationsmappe” means destination folder, not output folder. | `Outputmappe (valgfri)` |
| low | de | `Installed plugin details` | `Installed plugin details` | `Details zu installierten Plugins` | Plural “Plugins” conflicts with the singular English label. | `Details zum installierten Plugin` |
| low | de | `Lists the library servers, players, frontends, feeds and DAT…` | `Lists the library servers, players, frontends, feeds and DAT projects ROMarr works with, w…` | `Listet kompatible Bibliotheksserver, Player, Frontends, Feeds und DAT-Projekte auf und gib…` | “Player” suggests media players, rather than game players or frontends. | `Listet kompatible Bibliotheksserver, Spielclients, Frontends, Feeds und DAT-Projekte auf u…` |
| low | hu | `Used host-side by ROM Hub plugins (such as GameFAQs, ModDB, …` | `Used host-side by ROM Hub plugins (such as GameFAQs, ModDB, and CurseForge web) when an up…` | `A ROM Hub bővítményei (például a GameFAQs, a ModDB és a CurseForge web) a gazdagépen haszn…` | The parenthetical list is awkwardly attached to the sentence and “web” is untranslated. | `A ROM Hub bővítményei (például a GameFAQs, a ModDB és a CurseForge webes felülete) a gazda…` |
| low | pl | `ROMarr acquires, verifies and files games. For household dis…` | `ROMarr acquires, verifies and files games. For household discovery, covers and a request q…` | `ROMarr pozyskuje, weryfikuje i porządkuje gry. Aby domownicy mogli przeglądać gry i okładk…` | “Połącz go” refers to ROMarr in masculine form, but the noun is feminine in Polish. | `ROMarr pozyskuje, weryfikuje i porządkuje gry. Aby domownicy mogli przeglądać gry i okładk…` |

## Missing

No translation; users see english.

By locale: th 24, bg 21, uk 20, ru 19, el 19, he 18, zh 17, zh-hant 17, ko 17, kk 17, ja 17, hi 17, bn 17, ar 17, fa 16, sv 12, pt 12, fi 12, de 12, cs 12, uz 11, tr 10, nb 10, hu 10, vi 9, ro 9, pl 9, nl 9, ms 9, it 9, id 9, fr 9, es 9, da 9, az 9

| Catalog | Key | English | Locales |
| --- | --- | --- | --- |
| `web` | `docker pull gaseousgames/gaseous-server:latest` | `docker pull gaseousgames/gaseous-server:latest` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `docker pull ghcr.io/snapetech-org/romarrng:latest` | `docker pull ghcr.io/snapetech-org/romarrng:latest` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `docker pull josh5/steam-headless:latest` | `docker pull josh5/steam-headless:latest` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `docker pull lizardbyte/sunshine:latest` | `docker pull lizardbyte/sunshine:latest` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `docker pull rommapp/romm:latest` | `docker pull rommapp/romm:latest` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `psx = chd, cue, bin` | `psx = chd, cue, bin` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `{"collections":{"blocks":[{"all":["Favourites"],"none":["Hac…` | `{"collections":{"blocks":[{"all":["Favourites"],"none":["Hacks"]}],"scope":"platforms"},"a…` | ar, az, bg, bn, cs, da, de, el +27 |
| `web` | `docker pull ghcr.io/games-on-whales/wolf:stable` | `docker pull ghcr.io/games-on-whales/wolf:stable` | ar, az, bg, bn, cs, de, el, es +26 |
| `web` | `docker pull grimsi/gameyfin:latest` | `docker pull grimsi/gameyfin:latest` | ar, az, bg, bn, cs, da, de, el +25 |
| `web` | `Epic Games · '+esc(data.region)+'` | `Epic Games · '+esc(data.region)+'` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `japan = 100 usa = 40 europe = 20` | `japan = 100 usa = 40 europe = 20` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `npm install -g igir@5.8.1` | `npm install -g igir@5.8.1` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `npm install js-dos` | `npm install js-dos` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `npm install nostalgist` | `npm install nostalgist` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `openid profile email` | `openid profile email` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `romm-ios-app` | `romm-ios-app` | ar, bg, bn, el, fa, he, hi, ja +7 |
| `web` | `gba, snes, psx` | `gba, snes, psx` | ar, bg, bn, el, he, hi, ja, kk +6 |
| `web` | `, and` | `, and` | bg, cs, da, de, el, hu, it, nb +4 |
| `web` | `, or any custom web app) right inside ROMarr.` | `, or any custom web app) right inside ROMarr.` | bg, cs, de, fi, hu, pt, ru, sv +2 |
| `web` | `, or paste a URL to open it here.` | `, or paste a URL to open it here.` | bg, de, fi, pt, ru, sv, th |
| `web` | `, or add the file to` | `, or add the file to` | cs, el, fi, uk |
| `web` | `, or paste it into the box, then` | `, or paste it into the box, then` | bg, uk |
| `web` | `, ROMarr can run SteamPrefill, EpicPrefill and BattleNetPref…` | `, ROMarr can run SteamPrefill, EpicPrefill and BattleNetPrefill to download your games thr…` | th |
| `web` | `, or connect Prowlarr to use the indexers configured there. …` | `, or connect Prowlarr to use the indexers configured there. Prowlarr manages your sources;…` | uk |
| `web` | `, which is the redirect URI to register with your provider.` | `, which is the redirect URI to register with your provider.` | th |
| `web` | `. A different profile takes effect only when you finish.` | `. A different profile takes effect only when you finish.` | th |
| `web` | `. If you use Docker, mount your ROM folder into the containe…` | `. If you use Docker, mount your ROM folder into the container first. Use` | th |
| `web` | `. The source's releases appear with the others.` | `. The source's releases appear with the others.` | th |
| `web` | `usa,world,europe,japan` | `usa,world,europe,japan` | he |

## Left in English or wrong script

Identical to english, or no characters of the language's script; check, some are names.

By locale: id 8, vi 7, uz 7, tr 7, sv 7, ro 7, pt 7, pl 7, nl 7, nb 7, ms 7, it 7, hu 7, fr 7, fi 7, es 7, de 7, da 7, cs 7, az 7, el 3, zh-hant 2, uk 1, th 1, ru 1, ko 1, kk 1, ja 1, hi 1, he 1, fa 1, bn 1, bg 1

| Catalog | Key | English | Locales |
| --- | --- | --- | --- |
| `web` | `Install title from DBIbackend` | `Install title from DBIbackend` | az, bg, bn, cs, da, de, el, es +25 |
| `web` | `gba, snes, psx` | `gba, snes, psx` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `japan = 100 usa = 40 europe = 20` | `japan = 100 usa = 40 europe = 20` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `npm install -g igir@5.8.1` | `npm install -g igir@5.8.1` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `npm install js-dos` | `npm install js-dos` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `npm install nostalgist` | `npm install nostalgist` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `openid profile email` | `openid profile email` | az, cs, da, de, es, fi, fr, hu +12 |
| `web` | `Full non-merged` | `Full non-merged` | el |
| `web` | `for troubleshooting.` | `for troubleshooting.` | el |
| `web` | `in a pull request. The` | `in a pull request. The` | zh-hant |
| `web` | `proto, beta, demo` | `proto, beta, demo` | id |
