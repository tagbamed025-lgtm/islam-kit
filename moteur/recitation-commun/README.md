# Moteur récitation (reels REC, 9:16)
Ouverture directe sur la récitation, carte sourate 2,5 s puis « Abonne-toi », tous deux silencieux. Aucun son ajouté sous le Coran.

1. `cfg_lot_12_26.py` : un `dict` par contenu (référence, récitateur, titre, miniature `th`, fichiers audio `a`, coupe `c`, segments `seg` = début, arabe, français). `('v', n, s)` = s secondes après le début du n-ième fichier.
2. `python3 build.py <cfg.py> <dossier audio> <dossier travail> [ID…]` crée `rec.wav`, `data.json`, `index.html`.
3. `python3 render.py <dossier> snap 1 5 10` : images de contrôle ; `thumb` : miniatures.
4. `bash final.sh <dossier>` : rendu, −14 LUFS (volume seul), MP4 et miniatures dans `out/`.

Audios : `https://everyayah.com/data/Alafasy_128kbps/SSSVVV.mp3`, `Abu_Bakr_Ash-Shaatree_128kbps` ; Al-Yamani par sourate entière sur `cdn.mp3quran.net`.
Contrôler chaque coupe à l'oreille ou par transcription avant le rendu.
