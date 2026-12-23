# Quiz Dewulf-Sobry

Familiequiz. Open de pagina op een tablet, laptop of tv: die toont een QR-code. Spelers scannen die met hun telefoon, vullen hun naam in en beantwoorden tegelijk elke vraag binnen de tijd.

- Alles zit in `index.html`, er is geen eigen server nodig. Telefoons verbinden rechtstreeks met het grote scherm (WebRTC via PeerJS) of via een publieke MQTT-relay.
- De standaardvragen staan bovenaan het script in de lijst `STD`, de Franse vertalingen in `STD_FR`.
- Eigen vragen voeg je toe via "Vragen beheren" op het grote scherm (bewaard in die browser).
- De vaste groep voor het klassement stel je in via de knop "Klassement". Zonder namen is er geen klassement.
- Laat het tabblad op het grote scherm open tijdens de quiz: dat is de spelleider.
