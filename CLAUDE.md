# Quiz Dewulf-Sobry

Zelfstandige kopie (december 2026) van een bestaande quiz, voor de familie. Voertaal: Nederlands (Vlaams).

- De app is één statisch bestand: `index.html` (groot scherm en telefoon in één; `?join=CODE` = speler). Geen build.
- Eigen voorvoegsels, NIET terugzetten naar die van het origineel: localStorage `dsq_`, PeerJS `dewulfsobryquiz-v1-`, MQTT `dewulfsobryquiz-v1/`. Beide quizzen staan op hetzelfde github.io-domein en delen dus de browseropslag.
- Vragen: `bron/vragen-bron.py` (categorie|vraag|juist|fout|fout|fout) drukt de lijst `STD` af. `bron/vragen-fr.txt` bevat de Franse vertaling, regel voor regel in dezelfde volgorde; die staan in `index.html` als `STD_FR`, met de Nederlandse vraag als sleutel. Een nieuwe vraag hoort op beide plaatsen.
- Vragen zijn breed, met een Belgische focus. Gestelde vragen komen nooit terug (`dsq_used`).
- Categorie "Kinderen" komt alleen aan bod als ze is aangevinkt, nooit in de volledige mix.
- Klassement: 3-1-0 punten, telt alleen als precies de vaste groep online is bij de start. De groep is standaard leeg (`LG_DEF`).
- Lokaal testen zonder internetdiensten: `?srv=host:poort` (eigen PeerServer) en `?mqtt=ws://...` (eigen broker), `?nopeer` schakelt WebRTC uit.
