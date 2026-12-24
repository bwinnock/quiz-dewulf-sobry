# Quiz Dewulf-Sobry

Zelfstandige kopie (december 2026) van een bestaande quiz, voor de familie. Voertaal: Nederlands (Vlaams).

- De app is één statisch bestand (plus de vlagbeelden in `vlaggen/`, uit flag-icons, MIT): `index.html` (groot scherm en telefoon in één; `?join=CODE` = speler). Geen build.
- Eigen voorvoegsels, NIET terugzetten naar die van het origineel: localStorage `dsq_`, PeerJS `dewulfsobryquiz-v1-`, MQTT `dewulfsobryquiz-v1/`. Beide quizzen staan op hetzelfde github.io-domein en delen dus de browseropslag.
- Vragen: `bron/vragen-bron.py` (categorie|vraag|juist|fout|fout|fout) en `bron/vragen-fr.txt` (de Franse vertaling, regel voor regel in dezelfde volgorde). Vlagvragen met een beeld uit de map `vlaggen/`: `bron/vlaggen-bron.txt` (bestand|vraag en 4 antwoorden NL|vraag en 4 antwoorden FR, juiste antwoord eerst). Pas die bestanden aan en draai `python3 bron/bijwerken.py`: dat controleert alles, telt per categorie en zet `STD`, `STD_FR` en `VLAG` in `index.html`.
- Elke categorie heeft minstens 500 vragen (wens van Barrie). Geen vragen over La Roche of de Ardennen, geen kindercategorie.
- Vragen zijn breed, met een Belgische focus. Gestelde vragen komen nooit terug (`dsq_used`, per browser). Bij het laden worden ook de gestelde vragen van de oorspronkelijke quiz in dezelfde browser overgenomen (alleen lezen, `dsq_usedElders`).
- Klassement: 3-1-0 punten, telt alleen als precies de vaste groep online is bij de start. De groep is standaard leeg (`LG_DEF`).
- Lokaal testen zonder internetdiensten: `?srv=host:poort` (eigen PeerServer) en `?mqtt=ws://...` (eigen broker), `?nopeer` schakelt WebRTC uit.
