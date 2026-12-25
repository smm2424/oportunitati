# TEG - pagini publice fără date

Pagina de la rădăcină (`index.html`) doar trimite spre https://ecosistem.teg.ro/#oportunitati: licitațiile și finanțările sunt doar în Ecosistem (din 12.12.2026).
Paginile de aici nu se indexează (`noindex`) și nu conțin date.

## vanzari/2026/ și vanzari/2027/ (din 26.10.2026)
Paginile dashboard-ului de vânzări CODRU (2026 încheiat, 2027 deschis). Nici ele nu conțin date: cer dashboard-ul de la un web app Apps Script („CODRU - Dashboard vanzari (web app)”, contul sebastian@teg.ro), doar cu cheia personală din link (`#k=…`); fără cheie validă, web app-ul răspunde „acces refuzat”.

## colector/ (din 27.10.2026)
Copii zilnice ale unor pagini publice care refuză serverele Google (fonduri-structurale.ro — API-ul public al site-ului; primariatm.ro — știrile și achizițiile directe), făcute de workflow-ul `Colector` (GitHub Actions, `colector/colector.py`, fără secrete). Le citesc scripturile Apps Script TEG Oportunități (scraperul Finanțări și hub-ul Licitații). Conțin doar informație publicată deja de acele site-uri.

## cockpit/ (din 09.11.2026)
Lansatorul Cockpit-ului lui Sebastian: o pagină fără date, cu logo-ul Cockpit ca iconiță (filă, bookmark, ecranul principal pe iPhone), care deschide după 0,7 s artifactul Cockpit de pe claude.ai (privat, cere contul lui). Bookmark-ul se face pe https://smm2424.github.io/oportunitati/cockpit/.

## ecosistem/ (din 24.11.2026; din 25.12.2026 doar trimitere)
Platforma „Ecosistem TEG” e la ecosistem.teg.ro (repo-ul smm2424/ecosistem). Aici a rămas doar trimiterea: copia veche (0.16.1) a fost scoasă la auditul de securitate din 25.12.2026, ca să nu mai existe o versiune neactualizată.
