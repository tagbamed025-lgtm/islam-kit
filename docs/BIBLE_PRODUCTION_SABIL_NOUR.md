# BIBLE DE PRODUCTION — Sabil Nour (سبيل النور)

Version 2 — **validée par Mo le 09/10/2026** (« ok bible »).
Cette bible REMPLACE `chaine-islam-reference.md` : tout ce qui y était a été repris, rien n'est perdu. Elle est mise à jour à la fin de chaque contenu.

---

## 1. Chaîne et objectifs
- Nom : **Sabil Nour** — « le chemin de la lumière ». Pseudo : @sabilnour (YouTube : @SabilNour0u).
- Accroches : « Des ténèbres vers la lumière. » · « Une histoire chaque vendredi ».
- Logo : porte en arc émeraude, lumière dorée au fond, petite étoile ; logo seul (sans texte), le texte va sur la bannière.
- Ce projet ne contient QUE le contenu religieux. Le personal branding (LinkedIn, TikTok Optimisme, Nokia…) a son propre projet.
- Objectif : faire grandir la chaîne avec une routine régulière (calendrier de 14 jours), contenu sourcé et sobre. Monétisation : pas décidée.
- Audience actuelle : francophone. Version anglaise prévue dans 3 à 5 mois, quand la routine quotidienne tient (voir §11).
- Noms écartés : Sabiluna, As-Sabil/Assabil, Qirtas, Zumurrud, toute formule « Fi sabil… ».
- Mo est à Dakar (heure du calendrier de publication = Dakar).

## 2. Identité visuelle (validée 30/09/2026) — une charte, deux ambiances
Toujours identique : polices **Anton** (titres), **Cormorant Garamond italique** (citations), **Amiri** (arabe), **Inter** (étiquettes) ; émeraude **#0F5B46** (signature) ; doré **#EDCB85 / #EBD9A4** en petite touche ; logo ; étiquette de série ; même écran « Abonne-toi » (fond crème, disque émeraude).

1. **Style Compagnons « apparition »** (reels « Moment de compagnon ») : fond blanc cassé **#F4F1EA** + grain papier, texte **#141414**, objets détourés (rembg `isnet-general-use`) avec ombre douce qui apparaissent, mots clés en émeraude. Niveau de rendu de référence : reel « La lampe des Ansâr » (zoom lent, nuit qui tombe, coupe au noir, flash de lumière, mot clé doré sur fond sombre).
2. **Rendu cinéma** (reels hadith et vidéos longues du vendredi ; modèles : « La natte » V3 et Mus'ab V2) : photos plein écran avec mouvements de caméra lents, poussière dans la lumière, fondus enchaînés, texte crème avec ombre, sous-titres courts (2–4 mots) mot à mot, bandeau émeraude incliné avec mot clé en doré, étiquette de série en pastille verte (« HADITHS · NN », « COMPAGNONS · NN »), carte de fin arabe + source sur vert profond, puis écran Abonne-toi.
3. **Récitation** : fond émeraude profond + halo doré, arche dorée qui se dessine, poussière dorée, étiquette « CORAN · SOURATE · N:V », arabe Amiri Quran crème-or, traduction Cormorant italique, dernier passage en doré avec ﴿numéro﴾, crédits (récitateur + traducteur), logo.
4. **Photos** (hadith / invocation / verset) : carré, arche verte sur fond crème, bandeau « HADITH » / « INVOCATION » vert, arabe vert, citation en Cormorant, source en petites capitales.
5. **Rappel (typographique + objets en mouvement, validé le 09/10/2026)** : sur les scènes de conseil, objets détourés (1 par scène, fond uni, aucun visage) qui apparaissent et bougent au-dessus du texte sur fond crème ; pas de photo plein écran. Fond crème #F4F1EA + grain pour les phrases d'accroche et de conseil (texte #141414, mot clé en émeraude, apparition mot à mot calée sur la voix) ; **fond émeraude profond avec arche dorée** pour les citations (hadith, verset, invocation) : arabe Amiri crème-or, traduction Cormorant italique, source en doré. Étiquette « RAPPEL · NN ».
- Le reel « Le chien et le puits » reste dans l'ancien style ; les hadiths suivants suivent le rendu cinéma.
- **Miniatures** : 1 visuel fort, 2 à 4 mots en Anton très gros, bandeau émeraude avec mot clé doré, logo discret, aucun visage de compagnon, aucune représentation du Prophète ﷺ. Formats 1080×1920 et 1280×720. Miniature récitation : fond émeraude + arche, mot arabe clé en or, accroche fidèle au verset, jamais trompeuse.

## 3. Voix off
- **Voix : « Sébastien – Narrator »** (français, parisien, masculin, voix professionnelle de la bibliothèque ElevenLabs).
- **voice_id : `5DgHTbl1HXudcxdBp5pQ`**
- **Modèle : Eleven v3** (`eleven_v3`), réglages laissés par défaut (Mo n'y a pas touché ; le curseur Stability est resté à sa valeur par défaut).
- Pas de balises `<break>` : les pauses dramatiques se font au montage.
- Le texte envoyé à la voix = le texte à dire, rien d'autre (pas d'indications de scène). Le calage du montage part toujours du texte réellement prononcé.
- **Qui génère la voix : Claude**, via le connecteur ElevenLabs, sur l'ordre de Mo (« ok voix »), une fois le script validé. Mo n'a plus à générer ni importer la voix lui-même.
  - Avant toute génération : estimation du coût en crédits (`estimate_only`), annoncée à Mo.
  - Jamais de génération « pour réessayer » sans accord de Mo (chaque génération coûte des crédits).
  - Nombre de variantes à choisir : **à décider** (1 = économique, 2 = confort pour choisir une prise).
- Fichier voix rangé dans le dépôt : `voix/fr/<ID>.mp3` (même ID que le contenu). Version anglaise : `voix/en/<ID>.mp3`.
- **Voix anglaise (choisie le 10/10/2026) : « Rafaga »** (voix professionnelle de la bibliothèque ElevenLabs, mûre, chaude, medium-profonde, accent neutre, calme et réfléchie — « quietly inspiring », adaptée au récit religieux).
  - **voice_id : `68sMPAsdt7bCNPLgaEmA`**
  - Mêmes règles que la voix FR : modèle Eleven v3, réglages par défaut, pas de balises `<break>`, 1 seule prise, estimation du coût avant toute génération, génération seulement sur l'ordre de Mo.
- **Variantes : toujours 1 seule prise** (Mo prend la « génération 1 »). Coût mesuré : ~385 crédits ElevenLabs (~0,07 $) pour ~25 s de voix.
- **Test du 09/10/2026 (RAP-01)** : génération OK via le connecteur (24,6 s). **Le téléchargement du fichier audio est bloqué depuis l'espace de travail de Claude** (le serveur de stockage ElevenLabs est refusé par le réseau). Conséquence : Claude génère la voix et note son identifiant, mais le fichier MP3 doit être **téléchargé par Mo depuis le lien du flow ElevenLabs** (un clic) puis déposé dans `voix/fr/<ID>.mp3` sur GitHub. Le montage lit ensuite le MP3 depuis le dépôt.
- **Récupération de l'audio : question fermée le 10/10/2026.** Vérification faite à la source (état du proxy réseau de la session) : `storage.googleapis.com` — le serveur où ElevenLabs stocke les MP3 — est **refusé par la politique réseau de l'organisation** (403 sur la connexion, « policy denial »). Ce n'est ni un bug, ni une question de modèle (testé en Sonnet et en Opus), et la documentation du proxy interdit explicitement de chercher une route de contournement. **Conclusion définitive : Claude ne peut jamais récupérer le MP3 lui-même.** Deux chemins, au choix de Mo, à chaque voix générée :
  1. Mo télécharge depuis le lien du flow ElevenLabs et dépose lui-même le fichier dans `voix/fr/<ID>.mp3` ou `voix/en/<ID>.mp3` sur GitHub.
  2. Mo télécharge et envoie le fichier **en pièce jointe dans le chat** : Claude le récupère alors, le range au bon chemin et le pousse sur GitHub (chemin recommandé, Mo ne touche pas à GitHub).
- **À tester** : balises d'expression v3.

### Rythme et pauses (règle de Mo, 09/10/2026)
- La voix générée par ElevenLabs paraît un peu rapide. Les pauses ne se règlent **pas dans la génération** (pas de `<break>`, le texte envoyé garde toute sa ponctuation) : elles s'ajoutent **au montage**, par Claude.
- **Ne plus raccourcir les silences naturels de la voix** pour les nouveaux contenus (l'ancien resserrage à 0,45 s max est abandonné). On ne fait qu'**allonger** quand le silence est plus court que le minimum ci-dessous.
- Pauses minimales de départ (à ajuster à l'écoute avec Mo) :
  | Moment | Pause minimale |
  |---|---|
  | virgule / respiration | 0,35 s |
  | fin de phrase | 0,7 s |
  | juste avant une citation (hadith, verset) | 1,0 s |
  | juste avant la dernière phrase / l'invocation finale | 1,2 s |
  | silence tenu après la dernière parole | 1,2 s |
- Une pause doit tomber dans une scène qui continue d'afficher son contenu (jamais d'écran vide), et le texte à l'écran suit la voix décalée (temps « pause-aware », voir §10).
- Si, malgré les pauses, Mo trouve encore la voix trop rapide : option à proposer, ralentir la voix de 4–5 % (`atempo`, sans changer la hauteur). Non appliqué par défaut.
- Fichier de test : `RAP-01-peches` (24,7 s ; silences naturels de 0,25 s à 1,2 s ; Mo a déposé le MP3 le 09/10/2026).

## 4. Sons (validé)
- Fond vocal sans instrument (fredonnement), baissé sous la voix, coupé sous le Coran.
- Pas de son sur chaque mot (« pas propre ») : son discret seulement sur les mots clés ; riser + impact sur la phrase clé ; boom grave en fin de phrase ; whoosh doux aux transitions ; ambiance (vent).
- Pauses dramatiques : silence + son de suspense avant le nom du compagnon ; pause + carton à chaque chapitre.
- Mixage : −14 LUFS, limiteur. Aucun son sous le Coran (ni fond vocal, ni effet, ni transition).
- Banque de sons : `sons/` (whoosh, riser, impact, boom, pop, tick, suspense, cinematic hit…).

## 5. Formats, codes de discussion et calendrier

| Code | Contenu | Durée | Par cycle de 14 jours |
|---|---|---|---|
| `#VID` | Vidéo du vendredi : histoire d'un compagnon, 16:9, chapitres + cartes animées | 4–5 min max | 2 (chaque vendredi, fixe) |
| `#COMPAGNON` | Reel « Moment de compagnon » 9:16, fond crème, un moment indépendant | 30–45 s | 2 |
| `#HADITH` | Reel hadith 9:16, rendu cinéma | 30–45 s | 2 |
| `#RECITATION` | Récitation du Coran + traduction animée | 30–40 s | 2 |
| `#PHOTO` | Image fixe : hadith / invocation / verset | — | 4 |
| `#RAPPEL` | **Nouveau (09/10/2026)** : conseil / rappel court, un seul message appuyé sur un hadith authentique ou un verset | ~40 s à 1 min | 1 |
| `#SCRIPT` | Écriture des scripts, légendes, prompts d'images + voix off (après « ok voix ») | — | par lot |
| `#EN` | Version anglaise d'un contenu existant | — | plus tard |

**Reels compagnons (30/09/2026)** : on ne découpe plus la vidéo du vendredi. Chaque reel = une situation (bataille, période, épisode), ce qu'a fait le compagnon, ce qu'on retient. Fin : carton « Ce qu'on retient » + source + « Une histoire chaque vendredi » + Abonne-toi.

**Calendrier de 14 jours (02/10/2026, complété le 09/10/2026 avec le Rappel)** — le vendredi reste fixe, le reste est réparti avec alternance image/vidéo et un jour de repos :

| Jour | Contenu |
|---|---|
| J1 Lun | Reel hadith |
| J2 Mar | Photo |
| J3 Mer | Reel compagnon |
| J4 Jeu | Photo |
| **J5 Ven** | **Vidéo du vendredi** |
| J6 Sam | Récitation |
| J7 Dim | Repos |
| J8 Lun | Photo |
| J9 Mar | Reel hadith |
| J10 Mer | Photo |
| J11 Jeu | Reel compagnon |
| **J12 Ven** | **Vidéo du vendredi** |
| J13 Sam | Récitation |
| J14 Dim | **Rappel** (remplace une photo) |

Total : 2 vidéos du vendredi, 2 reels compagnons, 2 reels hadith, 2 récitations, 4 photos, 1 rappel, 1 jour de repos.

**Heures de publication (hypothèse de départ, heure de Dakar, à tester 2 semaines)** : photos 7h30 ; reels 18h30 ; récitation samedi 20h ; vidéo du vendredi 9h. (France = +2 h.)

**Fin d'un Rappel** : carton source (références des citations) + « Une histoire chaque vendredi sur @sabilnour » + écran Abonne-toi. Pas de carton « Ce qu'on retient » (réservé aux reels compagnons).

**Format Rappel — règles** : un seul message ; appuyé sur un hadith authentique ou un verset avec source affichée ; aucun jugement sur des personnes ou des catégories ; aucun avis personnel, fiqh, fatwa ; pas de récit sans source ; ouverture par une phrase d'accroche. Premier Rappel validé par Mo (09/10/2026) : « Tout le monde commet des péchés… » (voir `scripts/fr/RAP-01-peches.md`).

### Plan Ramadan 2027 (demandé par Mo le 25/12/2026) — À NE PAS OUBLIER
- **Dates prévues** : début lundi 8 février 2027 (à un jour près, selon le croissant) ; Aïd el-Fitr le 9 ou 10 mars. À confirmer début février.
- **Décision de Mo** : ne pas attendre le début du Ramadan. Trois temps : préparation dès mi-janvier, Ramadan, puis quelques jours après.
- **Nombre de vidéos** : 60 (arrondi demandé par Mo) : les 58 du tableau, une par jour, + 2 récitations en deuxième vidéo du jour (20/02 et 06/03), donc 14 récitations.

| | Préparation (15/01–07/02) | Pendant (08/02–09/03) | Après (10–18/03) | Total |
|---|---|---|---|---|
| Hadith | 6 | 6 | 2 | 14 |
| Rappel (dont zikr) | 7 | 5 | 2 | 14 |
| Récitation | 4 | 7 | 1 | 12 |
| Compagnon | 2 | 5 | 2 | 9 |
| Récit 3D | 1 | 3 | 1 | 5 |
| Vidéo du vendredi | lot 1 | 4 | lot 1 | 4 |

- **Thèmes donnés par Mo** : préparation = lecture du Coran, jeûne, paroles inutiles, rattrapage des jours avant le nouveau Ramadan, tawba ; pendant = motivation à jeûner, Coran, zikr.
- **Ne pas numéroter les vidéos « Jour 1, Jour 2… »** (conseil de Claude) : le début peut différer d'un jour selon les pays.
- **Production** : la préparation d'abord, prête et relue avant le 12 janvier ; le reste avant le 31 janvier. Si un récit 3D n'est pas prêt, un hadith le remplace.
- **Dossiers** : `3 mois a venir\FR\Ramadan 2027\` → `1 Preparation Ramadan`, `2 Pendant le Ramadan`, `3 Apres le Ramadan` ; un sous-dossier par vidéo.
- **Lot 1 décalé** : il sort normalement jusqu'au 14 janvier (vendredis jusqu'au 5 février), reprend le 12 mars pour les vidéos longues et le 20 mars pour les reels, et finit le 6 mai 2027. Calendrier à jour : `docs/PLANNING_YOUTUBE.csv`.
- **Contenu** : mêmes règles que §8. Pas de fiqh (ce qui annule le jeûne, cas particuliers) ni d'avis. Beaucoup de hadiths faibles circulent pendant le Ramadan : vérifier chaque texte et son degré sur sunnah.com avant d'écrire.
- **Application de Mo (Kalima Adhkar, rappels de zikr)** : Mo veut la finaliser et la relancer avant le Ramadan, et en faire la publicité pendant ce mois. Forme de la publicité : à décider avec Mo ; jamais pendant une récitation du Coran.

### Sixième format : Récits 3D (demandé par Mo le 25/12/2026)
- Formats de la chaîne : hadith, rappel, compagnon, récitation, vidéo du vendredi, **récit 3D**.
- **Quoi** : histoires tirées de hadiths authentiques, avec personnages, animaux et villes en 3D, vertical, environ 1 à 2 min. Vidéos longues en 3D plus tard, si le temps le permet.
- **Modèle validé** : épisode 01 « Le Nuage » (Muslim 2984, 72 s, étiquette « RÉCITS · 01 »), sur le PC de Mo : `01 SABIL NOUR\Recits 3D\01 Le Nuage\` (vidéo, miniatures, textes, `Sources\Le Nuage V9 sources.zip`). Épisode 02 « Les mille dinars » (Bukhârî 2291) : script de tournage prêt dans `Recits 3D\02 Les mille dinars\`.
- **Méthode** : Claude écrit le script sourcé et le découpage à la seconde → ChatGPT fait la scène 3D en partant des sources de l'épisode précédent → Claude finit (décors, voix, son, charte, miniature).
- **Rythme annoncé par Mo** : format plus lent, 4 ou 5 vidéos en 2 jours.
- **Personnages** : **visages nets pour les personnages anonymes (décision de Mo, 25/12/2026)**. Seulement des anonymes. Jamais le Prophète ﷺ, un prophète, un ange ni un compagnon reconnaissable (§8). Coller au hadith, rien ajouter.
- **Doublons** : HAD-12 raconte la même histoire que l'épisode 01, HAD-11 la même que l'épisode 02. Décision de Mo (25/12/2026) : « Le Nuage » en 3D sort le 25/12/2026, le même jour que VID-09 ; HAD-12 reste au 31/12/2026. Pour les prochains épisodes, espacer les deux versions.

## 6. Code couleur des scripts (validé le 09/10/2026)
Dans les scripts remis par Claude :
- noir : texte de la voix off (le seul qui part à ElevenLabs) ;
- vert : texte affiché à l'écran ;
- doré : source (Coran / hadith) à afficher ;
- gris italique : indication de son ou de montage ;
- bleu : image à fournir, nommée `S<scène>_<sujet>_<n°>`.

## 7. Méthode : 3 types de discussions (validée le 09/10/2026)
Une discussion = une tâche. Le modèle est choisi au début et ne change plus. Les codes ci-dessus s'écrivent en début de message ; pas de numéro à taper.

1. **#SCRIPT (Sonnet)** — par lot (1 cycle de 14 jours, ou 2 cycles). Livrables : scripts sourcés ; texte voix off seul ; **découpage en scènes avec le texte affiché à l'écran (vert) et la source de chaque scène** ; style visuel du contenu (apparition / cinéma / typographique) ; liste des images nommées ; prompts d'images en anglais (un par ligne, bloc de style inclus) ; titres et légendes des photos ; titre + miniature suggérée. Après validation et « ok voix » : génération de la voix (estimation du coût d'abord) et rangement dans `voix/fr/`.
2. **Mo** — génère les images à partir des prompts et les dépose dans `images/par_contenu/<ID>/` (via GitHub, sans les coller dans le chat) ; seules les images vraiment nouvelles sont à générer (voir §9).
3. **#MONTAGE (Opus)** — une discussion par format (ex. les 2 reels hadith du cycle ; les 2 reels compagnons ; la vidéo du vendredi, validée partie par partie ~1 min). Lit la bible, récupère le dépôt, lit script + voix + images, monte, livre MP4 + miniatures, met à jour la bible et le catalogue.
- Les photos et les récitations sont légères : elles peuvent se faire dans la discussion #SCRIPT ou dans une discussion à part.
- À la fin de chaque contenu : bible → catalogue → dépôt GitHub (les rendus MP4 vont dans Google Drive, pas dans GitHub).

## 8. Règles validées

### Contenu religieux
1. Aucune représentation du Prophète ﷺ, des prophètes ni du visage d'un compagnon.
2. Sources : Coran (traduction Hamidullah, copiée depuis quran.com/fr sans modification) ; hadiths authentiques ; référence affichée à l'écran, vérifiée sur sunnah.com / quran.com.
3. Pas de récits populaires sans source solide ; hadiths faibles (da'if) écartés.
4. Aucun avis personnel : pas de fiqh, fatwa, takfir, politique, sujets de divergence. Jamais de jugement sur des personnes.
5. Aucun dialogue inventé attribué au Prophète ﷺ ou à un compagnon (paroles rapportées au discours indirect si le texte exact n'est pas dans la source ; ne pas nommer un personnage que la source ne nomme pas).
6. Pas de musique instrumentale ; aucun son sous le Coran.
7. Un propos du narrateur (ex. Ibn 'Umar) n'est jamais attribué au Prophète ﷺ.
8. Relecture par une personne de confiance avant publication.
9. Ne pas affirmer ce qu'on ne peut pas savoir (ex. « Allah accepte de toi »).

### Livrables
- **Vidéo** : MP4 final + miniatures (1080×1920 et 1280×720) + titre proposé. **Nom du fichier MP4 = titre proposé** (« | » → « – », pas de « ? », « : », « / »).
- **Photo** : le **titre court à copier-coller** (= nom du fichier image) + la légende complète à coller dans la description : phrase du hadith, une question de réflexion (jamais un avis ni un conseil religieux), source (narrateur + recueil + numéro), « Une histoire chaque vendredi sur @sabilnour », 3–4 hashtags. Pas de « Chers croyants… » : ton sobre.
- Toute vidéo se termine par « Ce qu'on retient » + source + « Une histoire chaque vendredi » + Abonne-toi (reels compagnons).
- Les vidéos longues ont le niveau professionnel des reels (pas de diaporama) et se valident partie par partie.

### Récitations du Coran
- Seul l'audio du récitateur, aucun son ajouté. Texte arabe Uthmani de quran.com, vérifié avec alquran.cloud ; traduction Hamidullah de quran.com/fr.
- Découpage selon les pauses réelles du récitateur ; ne pas couper un verset en plein milieu.
- Structure : (1) la vidéo s'ouvre directement sur la récitation ; (2) carte de la sourate ~2,5 s, silencieuse ; (3) écran « Abonne-toi — UN VERSET, UNE LUMIÈRE », silencieux.

**Méthode actuelle (validée par Mo le 25/12/2026) : Claude fait la récitation de A à Z.** Avant, Mo téléchargeait ou enregistrait l'audio, le découpait et l'envoyait. Ce n'est plus nécessaire : **ne pas demander d'audio à Mo**.

*Ce que Mo fait* : il valide la liste (sourate, versets, récitateur), puis les vidéos finales. Rien d'autre.

*Ce que Claude fait* :
1. **Proposer la liste** : versets, récitateur, titre, accroche de miniature. Regarder d'abord `audio/recitations/` et le catalogue pour ne pas refaire un verset.
2. **Alterner les trois récitateurs de Mo**, jamais deux fois le même de suite : Mishary Alafasy (le plus souvent), Abou Bakr Ash-Shâtirî, Wadee' Al-Yamani. Pas d'autre récitateur sans l'accord de Mo.
3. **Télécharger l'audio** (SSS = sourate, VVV = verset, sur 3 chiffres) :
   - Alafasy, par verset : `https://everyayah.com/data/Alafasy_128kbps/SSSVVV.mp3`
   - Ash-Shâtirî, par verset : `https://everyayah.com/data/Abu_Bakr_Ash-Shaatree_128kbps/SSSVVV.mp3`
   - Al-Yamani, sourate entière seulement : `https://cdn.mp3quran.net/audio/wadee-yamani/r1/SSS.mp3`, puis couper les versets voulus dans un silence.
   - Si un site est refusé (403) : Mo doit l'autoriser dans les paramètres de Claude sur le web (Capabilities / « Sites web autorisés »). Domaines nécessaires : `everyayah.com` et `cdn.mp3quran.net`. Ne pas essayer d'autres sites.
4. **Copier les textes** : arabe Uthmani et traduction Hamidullah (n° 31) via quran.com, sans rien modifier.
5. **Découper** : repérer les silences et transcrire l'arabe pour savoir quel mot tombe où ; vérifier que l'audio est complet et correspond au verset. Dire à Mo ce qui n'a pas pu être vérifié.
6. **Monter** avec `moteur/recitation-commun/` (lire son README ; un seul fichier de configuration pour tout un lot). Son : volume réglé à −14 LUFS, rien d'autre.
7. **Contrôler** : images clés, miniature, durée, volume, aucune coupure de mot.
8. **Livrer** : vidéos dans le chat, puis sur l'ordinateur de Mo, un sous-dossier par ID dans `3 mois a venir\FR\Recitations_Coran\` (MP4 nommé avec le titre, `Miniature_<ID>.png`, `Titre et description.txt`).
9. **Ranger** : audio dans `audio/recitations/<ID>.mp3`, script, miniatures, catalogue, bible, puis GitHub.

La même méthode sert à **insérer un verset récité dans une vidéo du vendredi** (exemple : 4:41 dans VID-15) : aucun autre son pendant le verset, nom du récitateur affiché. Premier lot fait ainsi : REC-12 à REC-26. La durée suit la récitation (18 à 59 s dans ce lot) : ne pas couper un verset pour tenir dans 40 s.

## 9. Stockage et nommage

### Principe
Tout est rangé dans le dépôt GitHub `tagbamed025-lgtm/islam-kit` pour que n'importe quelle nouvelle discussion retrouve une voix, des images, un script, et puisse refaire une vidéo (autre langue, autre format) sans rien régénérer. Avant de demander une nouvelle image à Mo, Claude regarde d'abord `images/banque/` et le catalogue.

### Dossiers
```
islam-kit/
  README.md
  docs/        bible, instructions, méthode (PDF)
  catalogue/   catalogue.json (tous les contenus : titre, statut, sources, voix, images, rendu)
  scripts/fr/  <ID>.md   script + texte voix off + écrans + sources + prompts
  scripts/en/  <ID>.md   version anglaise (plus tard)
  voix/fr/     <ID>.mp3  voix off ElevenLabs
  voix/en/     <ID>.mp3
  audio/recitations/  <ID>.mp3  audio du récitateur (récitations du Coran — téléchargé par Claude depuis le 25/12/2026, voir §8 ; jamais ElevenLabs)
  images/par_contenu/<ID>/   <ID>_S<scène>_<sujet>_<n°>.png   (+ cut_*.png détourées)
  images/banque/<thème>/     images réutilisables (maison, désert, nuit, pain, lampe…)
  moteur/      modèles HTML, scripts de montage, rendu, mixage
  sons/        banque de sons
  charte/      logo/ (logo seul, profils, filigrane, 4 logos), youtube/ (bannière, textes), grain_papier.png ; polices (Anton, Cormorant Garamond, Amiri, Inter)
  miniatures/  <ID>_1080x1920.png, <ID>_1280x720.png (nouveaux contenus)
  references/  vidéos MP4 de référence (une par format), miniatures et photos modèles + README
```
Les MP4 finaux « à publier » restent dans Google Drive (`Sabil Nour/Rendus/`), pas dans GitHub (poids). **Exception (demande de Mo, 09/10/2026) : `references/videos/`** contient une version finale de chaque format (reel compagnon, reel hadith, vidéo du vendredi, récitation) comme modèle. **Avant de monter un nouveau contenu, toute discussion regarde `references/README.md` et le MP4 du même format.**

### Nommage des contenus (ID)
`<TYPE>-<NN>-<sujet>` en minuscules sans accents :
`VID` vidéo du vendredi · `COMP` reel compagnon · `HAD` reel hadith · `REC` récitation · `PHO` photo · `RAP` rappel.
Exemples : `VID-03-musab`, `COMP-02-lampe-ansar`, `HAD-02-natte`, `REC-02-kahf-18-46`, `RAP-01-peches`.
Image : `COMP-02-lampe-ansar_S06_bols_01.png`. Voix : `COMP-02-lampe-ansar.mp3`.

## 10. Production technique
Script sourcé → texte voix off → (Claude) voix ElevenLabs v3 → calcul des pauses (`tighten.py` : **anciens contenus** plafond 0,45 s ; **nouveaux contenus** : pas de raccourcissement, pauses minimales du §3) → transcription horodatée (Whisper-small ONNX, 16 kHz mono, morceaux de 30 s) → calage de chaque mot sur le temps réel → animation HTML déterministe rendue avec Chromium/Playwright (2 segments en parallèle) → sons calés (`sfx.py`, `pad.py`) → mixage −14 LUFS (`mix.sh`) → encodage ffmpeg (x264, CRF 21, AAC 192k) → MP4 nommé avec le titre → miniatures.
- Temps « pause-aware » `N(t)=OFF+t+Σpauses` partagé entre `index.html`, `build_audio.py` et `sfx.py` ; une pause doit tomber dans une scène qui continue d'afficher son contenu (sinon image vide).
- Détourage : rembg `isnet-general-use` → `cut_*.png`.
- Toujours partir du texte réellement dit par la voix.

## 11. Version anglaise (plan)
- Attendre 3 à 5 mois de routine quotidienne avant de lancer un canal ou une piste anglophone.
- Dès maintenant : chaque script garde sa structure (mêmes sources, mêmes scènes) ; le Coran en anglais reconnu sera choisi le moment venu.
- Le montage étant du code, une version anglaise = nouveau texte + nouvelle voix + même images. Pour cela : voix/images/scripts sont rangés par ID dans le dépôt.
- Option à étudier le moment venu : plusieurs pistes audio sur une même vidéo YouTube plutôt qu'un 2e canal.

## 12. Contenus produits (catalogue résumé — détail dans `catalogue/catalogue.json`)
| ID | Titre | Statut |
|---|---|---|
| VID-01-khalid | Khalid ibn al-Walid (pilote, 27–28/09) | livré |
| VID-02-bilal | Bilal ibn Rabah (29/09) | livré, publié |
| VID-03-musab | « Le jeune homme le plus riche de La Mecque… mort sans linceul \| Mus'ab ibn Umayr » (30/09) | livré |
| HAD-01-chien-puits | Le chien et le puits (29/09, ancien style) | livré |
| HAD-02-natte | La natte (30/09, V3 cinéma) | livré |
| COMP-01-anas | Il sentait le parfum du Paradis avant la bataille – Anas ibn an-Nadr | livré |
| COMP-02-lampe-ansar | Ils ont éteint la lampe pour que leur invité mange – Les Ansâr (03/10) | livré |
| COMP-03-umm-ammara | Elle a fait bouclier de son corps pour protéger le Prophète ﷺ – Umm 'Ammarah | monté (11/10, apparition, 59,5 s) — relecture (sources Musnad Ahmad / Sîra) |
| COMP-04-julaybib | Personne ne voulait de lui… le Prophète ﷺ l'a porté dans ses bras – Julaybîb | monté (11/10, apparition, 84,8 s) — relecture (Muslim 2472) |
| COMP-05-abu-ayyub | Sa chamelle s'est arrêtée devant cette maison… par hasard – Abû Ayyûb al-Ansârî | monté (11/10, apparition, 70,6 s) — relecture (Sîra) |
| COMP-06-zayd | Son père est venu le libérer… il a choisi de rester esclave – Zayd ibn Hârithah | monté (11/10, apparition, 80,2 s) — relecture (Sîra d'Ibn Hishâm) |
| COMP-07-sad-muadh | À sa mort, le Trône d'Allah a tremblé – Sa'd ibn Mu'âdh | monté (25/12, 35.7 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 3803 et 463) |
| COMP-08-abderrahman | On lui offre la moitié d'une fortune… il refuse – 'Abd ar-Rahmân ibn 'Awf | monté (25/12, 45.0 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 3780) |
| COMP-09-talha | Il a protégé le Prophète ﷺ avec sa propre main – Talha | monté (25/12, 38.2 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 4063 et 3724) |
| COMP-10-khubayb | Avant d'être exécuté, il demande deux rak'as – Khubayb ibn 'Adî | monté (25/12, 40.6 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 3045) |
| COMP-11-hudhayfa | Seul vers le camp ennemi, une nuit glaciale – Hudhayfa | monté (25/12, 39.0 s) — validé par Mo le 25/12 (Sahîh Muslim 1788) |
| COMP-12-usayd | Il récite le Coran la nuit… et son cheval s'affole – Usayd ibn Hudayr | monté (25/12, 39.8 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 5018) |
| COMP-13-ubayy | Allah l'a cité par son nom… et il a pleuré – Ubayy ibn Ka'b | monté (25/12, 36.3 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 3809) |
| COMP-14-ukkacha | 70 000 entreront au Paradis sans compte… il a osé demander – 'Ukkâcha | monté (25/12, 42.3 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 5705) |
| COMP-15-rabia | « Demande. » Il pouvait tout demander – Rabî'a ibn Ka'b | monté (25/12, 40.5 s) — validé par Mo le 25/12 (Sahîh Muslim 489) |
| COMP-16-umayr | Il jette ses dattes : la vie est trop longue – 'Umayr ibn al-Humâm | monté (25/12, 43.2 s) — validé par Mo le 25/12 (Sahîh Muslim 1901) |
| COMP-17-abu-talha | Il donne le jardin qu'il aime le plus – Abû Talha | monté (25/12, 36.3 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 1461 ; Coran 3:92 (trad. Hamidullah)) |
| COMP-18-khadija | Allah lui a envoyé Son salut – Khadîja | monté (25/12, 38.4 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 3820) |
| COMP-19-asma | Elle coupe sa ceinture en deux pour l'Hégire – Asmâ' bint Abî Bakr | monté (25/12, 40.8 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 2979) |
| COMP-20-thabit | Il s'enferme chez lui, persuadé d'être perdu – Thâbit ibn Qays | monté (25/12, 35.7 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 4846) |
| COMP-21-fatima | Elle demande un serviteur… et reçoit bien mieux – Fâtima | monté (25/12, 42.3 s) — validé par Mo le 25/12 (Sahîh al-Bukhârî 5361) |
| COMP-22-abu-darda | Il jeûnait chaque jour… son frère l'a arrêté – Abû ad-Dardâ' | monté (25/12, 49.7 s, Ramadan 2027, publication 19/01/2027) — relecture (Sahîh al-Bukhârî 1968 (Abû Juhayfa)) |
| COMP-24-adi-fils | Un fil blanc, un fil noir… il a attendu toute la nuit – 'Adî ibn Hâtim | monté (25/12, 38.2 s, Ramadan 2027, publication 11/02/2027) — relecture (Sahîh al-Bukhârî 1916 ('Adî ibn Hâtim) ; Coran 2:187) |
| COMP-25-qays-sirma | Il s'est évanoui en jeûnant… et un verset est descendu – Qays ibn Sirma | monté (25/12, 39.6 s, Ramadan 2027, publication 17/02/2027) — relecture (Sahîh al-Bukhârî 1915 (al-Barâ' ibn 'Âzib) ; Coran 2:187) |
| COMP-26-abu-musa | Sa voix rappelait celle de la famille de Dâwûd – Abû Mûsâ | monté (25/12, 34.5 s, Ramadan 2027, publication 24/02/2027) — relecture (Sahîh al-Bukhârî 5048 (Abû Mûsâ al-Ash'arî)) |
| COMP-27-ibn-umar-reve | Un rêve l'a effrayé… depuis, il dormait peu la nuit – Ibn 'Umar | monté (25/12, 36.7 s, Ramadan 2027, publication 01/03/2027) — relecture (Sahîh al-Bukhârî 1121-1122 ('Abdullâh ibn 'Umar)) |
| COMP-29-abu-bakr-tout | Il voulait le dépasser… l'autre a tout donné – Abû Bakr | monté (25/12, 42.1 s, Ramadan 2027, publication 13/03/2027) — relecture (Sunan Abî Dâwud 1678 ('Umar ibn al-Khattâb), hasan (al-Albânî)) |
| COMP-30-abu-hurayra | Trois choses qu'il n'a jamais laissées – Abû Hurayra | monté (25/12, 34.9 s, Ramadan 2027, publication 18/03/2027) — relecture (Sahîh al-Bukhârî 1981 (Abû Hurayra)) |
| COMP-23-abdullah-amr | Il voulait tout faire… vieux, il a regretté – 'Abdullâh ibn 'Amr | monté (25/12, 45.7 s, Ramadan 2027, publication 02/02/2027) — relecture (Sahîh al-Bukhârî 5052 ('Abdullâh ibn 'Amr ibn al-'Âs)) |
| COMP-28-juwayriya | Assise depuis l'aube… quatre phrases ont pesé plus lourd – Juwayriya | monté (25/12, 43.7 s, Ramadan 2027, publication 07/03/2027) — relecture (Sahîh Muslim 2726a (Juwayriya bint al-Hârith)) |
| REC-01-hadid-57-20 | La vie d'ici-bas n'est qu'un jeu… \| Sourate Al-Hadîd 57:20 | livré |
| REC-02-kahf-18-46 | Tes biens, tes enfants… et ce qui dure vraiment \| Sourate Al-Kahf 18:46 | livré |
| PHO-S1 (×5) | Photos semaine 1 + invocation 2721 + richesse 6446 + verset 33:23 | livrées |
| RAP-01-peches | « Tout le monde commet des péchés… \| Rappel » (09/10, typographique + objets en mouvement, 31,5 s) | livré (v2) |
| RAP-02-patience | Tout est un bien pour le croyant… \| Rappel (Muslim 2999) | monté (11/10, 31,5 s) — relecture |
| RAP-03-pardon | Domine ta colère, pardonne… \| Rappel (Coran 3:134) | monté (11/10, 28,0 s) — relecture |
| RAP-04-bonne-parole | Dis du bien… ou tais-toi \| Rappel (Bukhârî 6018) | monté (11/10, 24,7 s) — relecture |
| RAP-05-repentir | Quel que soit ton passé, la porte reste ouverte \| Rappel (Muslim 2747) | monté (11/10, 22,6 s) — relecture |
| RAP-06-deux-graces | Deux bienfaits que tu as peut-être en ce moment… sans les voir – Rappel | monté (25/12, 34.14 s) — relecture (Sahîh al-Bukhârî 6412 (Ibn 'Abbâs)) |
| RAP-07-coeurs | Allah ne regarde pas ton apparence… Il regarde ceci – Rappel | monté (25/12, 30.78 s) — relecture (Sahîh Muslim 2564c (Abû Hurayra)) |
| RAP-08-petites-actions | Tes petites actions comptent plus que tu ne le crois – Rappel | monté (25/12, 27.37 s) — relecture (Sahîh al-Bukhârî 6464 ('Â'icha)) |
| RAP-09-misericorde | Fais miséricorde… et Allah te fera miséricorde – Rappel | monté (25/12, 32.69 s) — relecture (Jâmi' at-Tirmidhî 1924 ('Abdullâh ibn 'Amr), hasan sahîh) |
| RAP-10-priere-aube | Avant que le jour commence… place-toi sous Sa protection – Rappel | monté (25/12, 26.55 s) — relecture (Sahîh Muslim 657a (Jundab ibn 'Abdillâh)) |
| RAP-11-allah-proche | Tu crois que personne ne t'entend ? – Rappel | monté (25/12, 29.3 s) — relecture (Coran 2:186 (trad. Hamidullah)) |
| RAP-12-parents | Un seul mot peut blesser tes parents – Rappel | monté (25/12, 28.76 s) — relecture (Coran 17:23 (trad. Hamidullah)) |
| RAP-13-mere | « Ta mère… puis ta mère… puis ta mère » – Rappel | monté (25/12, 35.36 s) — relecture (Sahîh al-Bukhârî 5971 (Abû Hurayra)) |
| RAP-14-bien-cache | Ce que tu as perdu… était peut-être un bien – Rappel | monté (25/12, 27.14 s) — relecture (Coran 2:216 (trad. Hamidullah, extrait)) |
| RAP-15-oiseaux | Regarde les oiseaux… et apprends – Rappel | monté (25/12, 31.91 s) — relecture (Jâmi' at-Tirmidhî 2344 ('Umar ibn al-Khattâb), hasan sahîh) |
| RAP-16-aumone | Donner te rend-il plus pauvre ? – Rappel | monté (25/12, 33.1 s) — relecture (Sahîh Muslim 2588 (Abû Hurayra)) |
| RAP-17-premier-choc | La vraie patience, c'est au premier choc – Rappel | monté (25/12, 34.32 s) — relecture (Sahîh al-Bukhârî 1283 (Anas ibn Mâlik)) |
| RAP-18-monde-entier | Tu as peut-être déjà le monde entier – Rappel | monté (25/12, 30.53 s) — relecture (Jâmi' at-Tirmidhî 2346 ('Ubaydullâh ibn Mihsan), hasan) |
| RAP-19-deux-paroles | Deux paroles légères… lourdes dans la balance – Rappel | monté (25/12, 33.5 s) — relecture (Sahîh al-Bukhârî 7563 (Abû Hurayra)) |
| RAP-20-invoquez-moi | « Appelez-Moi, Je vous répondrai » – Rappel | monté (25/12, 29.28 s) — relecture (Coran 40:60 (trad. Hamidullah, extrait)) |
| RAP-21-intention | Dans quelques semaines, tu vas jeûner… mais pour qui ? – Rappel | monté (25/12, 28.6 s), prévu le 2027-01-16 — validé par Mo, relecture (Sahîh al-Bukhârî 1 ('Umar ibn al-Khattâb)) |
| RAP-22-une-lettre | Une seule lettre du Coran… et voici ce que tu gagnes – Rappel | monté (25/12, 33.1 s), prévu le 2027-01-20 — validé par Mo, relecture (Jâmi' at-Tirmidhî 2910 ('Abdullâh ibn Mas'ûd), hasan sahîh) |
| RAP-23-deux-recompenses | Tu lis le Coran avec difficulté ? Écoute ceci – Rappel | monté (25/12, 33.3 s), prévu le 2027-01-23 — validé par Mo, relecture (Sahîh Muslim 798a ('Â'icha)) |
| RAP-24-ceux-qui-reviennent | Trop de péchés pour accueillir le Ramadan ? – Rappel | monté (25/12, 29.2 s), prévu le 2027-01-26 — validé par Mo, relecture (Sunan Ibn Mâjah 4251 (Anas ibn Mâlik), hasan) |
| RAP-25-un-mot | Un seul mot dit sans réfléchir… – Rappel | monté (25/12, 37.0 s), prévu le 2027-01-31 — validé par Mo, relecture (Sahîh al-Bukhârî 6478 (Abû Hurayra)) |
| RAP-26-rancune | Cette rancune peut retarder ton pardon – Rappel | monté (25/12, 34.4 s), prévu le 2027-02-03 — validé par Mo, relecture (Sahîh Muslim 2565a (Abû Hurayra)) |
| RAP-27-ne-faiblis-pas | Le Ramadan arrive… tu as peur de ne pas tenir ? – Rappel | monté (25/12, 30.6 s), prévu le 2027-02-07 — validé par Mo, relecture (Sahîh Muslim 2664 (Abû Hurayra)) |
| RAP-28-deux-joies | Le jeûneur a deux joies… tu n'en connais qu'une – Rappel | monté (25/12, 34.4 s), prévu le 2027-02-10 — validé par Mo, relecture (Sahîh al-Bukhârî 1904 (Abû Hurayra)) |
| RAP-29-je-jeune | On t'énerve pendant que tu jeûnes ? Réponds ceci – Rappel | monté (25/12, 29.9 s), prévu le 2027-02-16 — validé par Mo, relecture (Sahîh al-Bukhârî 1904 (Abû Hurayra)) |
| RAP-30-nourrir | Gagne la récompense d'un jeûneur… en plus de la tienne – Rappel | monté (25/12, 37.9 s), prévu le 2027-02-22 — validé par Mo, relecture (Jâmi' at-Tirmidhî 807 (Zayd ibn Khâlid al-Juhanî), hasan sahîh) |
| RAP-31-dix-nuits | Quand les autres ralentissent… lui redoublait d'efforts – Rappel | monté (25/12, 35.5 s), prévu le 2027-02-28 — validé par Mo, relecture (Sahîh al-Bukhârî 2024 ('Â'icha)) |
| RAP-32-vivant | Ton cœur bat… mais est-il vivant ? – Rappel | monté (25/12, 33.8 s), prévu le 2027-03-06 — validé par Mo, relecture (Sahîh al-Bukhârî 6407 (Abû Mûsâ al-Ash'arî)) |
| RAP-33-reste-droit | Le Ramadan est terminé… qu'est-ce que tu gardes ? – Rappel | monté (25/12, 34.4 s), prévu le 2027-03-11 — validé par Mo, relecture (Sahîh Muslim 38 (Sufyân ibn 'Abdillâh ath-Thaqafî)) |
| RAP-34-il-s-echappe | Tu as fermé ton Coran depuis combien de jours ? – Rappel | monté (25/12, 27.7 s), prévu le 2027-03-17 — validé par Mo, relecture (Sahîh al-Bukhârî 5033 (Abû Mûsâ al-Ash'arî)) |
| REC-03-sharh-94-5-8 | Après chaque épreuve… il y a une facilité \| Sourate Ash-Sharh 94:5-8 | audio déposé (Alafasy), script à valider |
| REC-04-rad-13-28 | C'est par Son évocation que les cœurs se tranquillisent \| Sourate Ar-Ra'd 13:28 | audio déposé (Ash-Shâtirî), script à valider |
| REC-05-baqarah-2-153 | Cherche secours dans la patience et la prière \| Sourate Al-Baqarah 2:153 | audio déposé (Alafasy), script à valider |
| REC-06-zumar-39-53 | Ne désespère jamais de la miséricorde d'Allah \| Sourate Az-Zumar 39:53 | audio déposé (Alafasy), script à valider (remplace At-Talaq) |
| REC-07-mulk-67-1-2 | Il a créé la mort et la vie… pour vous éprouver \| Sourate Al-Mulk 67:1-2 | audio déposé (Alafasy), script à valider |
| REC-08-asr-103 | Par le Temps… l'homme est en perdition, sauf \| Sourate Al-'Asr | audio déposé (Wadee' Al-Yamani), script à valider |
| REC-09-ikhlas-112 | Une sourate qui vaut le tiers du Coran \| Sourate Al-Ikhlas | audio déposé (Alafasy), script à valider |
| REC-10-yunus-10-62 | Les alliés d'Allah n'ont ni crainte ni chagrin \| Sourate Yunus 10:62 | audio déposé (Wadee' Al-Yamani), script à valider |
| REC-11-takathur-102 | Tout ce que tu as reçu… on t'en demandera \| Sourate At-Takâthur | livré (11/10, sourate entière, Wadee' Al-Yamani, 43,2 s) |
| REC-12-fatiha-1 | La sourate que tu lis dans chaque prière… la comprends-tu ? \| Sourate Al-Fâtiha 1:1-7 | monté (25/12, Abou Bakr Ash-Shâtirî, 58.6 s) — validé par Mo le 25/12 |
| REC-13-duha-93-1-5 | Ton Seigneur ne t'a pas abandonné \| Sourate Ad-Duhâ 93:1-5 | monté (25/12, Wadee' Al-Yamani, 24.9 s) — validé par Mo le 25/12 |
| REC-14-kursi-2-255 | Âyat al-Kursî… le verset du Trône \| Sourate Al-Baqarah 2:255 | monté (25/12, Mishary Alafasy, 57.4 s) — validé par Mo le 25/12 |
| REC-15-falaq-113 | Cherche protection auprès du Seigneur de l'aube \| Sourate Al-Falaq 113 | monté (25/12, Abou Bakr Ash-Shâtirî, 25.4 s) — validé par Mo le 25/12 |
| REC-16-nas-114 | Contre les mauvaises pensées… récite ceci \| Sourate An-Nâs 114 | monté (25/12, Wadee' Al-Yamani, 40.0 s) — validé par Mo le 25/12 |
| REC-17-fajr-89-27-30 | « Ô toi, âme apaisée »… retourne vers ton Seigneur \| Sourate Al-Fajr 89:27-30 | monté (25/12, Mishary Alafasy, 28.8 s) — validé par Mo le 25/12 |
| REC-18-zalzala-99-6-8 | Le poids d'un atome… et tu le verras \| Sourate Az-Zalzala 99:6-8 | monté (25/12, Wadee' Al-Yamani, 30.6 s) — validé par Mo le 25/12 |
| REC-19-ibrahim-14-7 | « Si vous êtes reconnaissants »… la promesse d'Allah \| Sourate Ibrâhîm 14:7 | monté (25/12, Mishary Alafasy, 21.0 s) — validé par Mo le 25/12 |
| REC-20-qaf-50-16 | Plus près de toi que ta veine jugulaire \| Sourate Qâf 50:16 | monté (25/12, Abou Bakr Ash-Shâtirî, 18.4 s) — validé par Mo le 25/12 |
| REC-21-imran-3-185 | Toute âme goûtera la mort… qui aura vraiment réussi ? \| Sourate Âl 'Imrân 3:185 | monté (25/12, Mishary Alafasy, 41.9 s) — validé par Mo le 25/12 |
| REC-22-fussilat-41-30 | « N'ayez pas peur et ne soyez pas affligés » \| Sourate Fussilat 41:30 | monté (25/12, Abou Bakr Ash-Shâtirî, 34.5 s) — validé par Mo le 25/12 |
| REC-23-hujurat-49-13 | Qui est le plus noble d'entre vous ? \| Sourate Al-Hujurât 49:13 | monté (25/12, Mishary Alafasy, 41.2 s) — validé par Mo le 25/12 |
| REC-24-infitar-82-6-8 | Ô homme… qu'est-ce qui t'a trompé ? \| Sourate Al-Infitâr 82:6-8 | monté (25/12, Wadee' Al-Yamani, 29.7 s) — validé par Mo le 25/12 |
| REC-25-hachr-59-22 | C'est Lui Allah… nulle divinité autre que Lui \| Sourate Al-Hachr 59:22 | monté (25/12, Abou Bakr Ash-Shâtirî, 18.0 s) — validé par Mo le 25/12 |
| REC-26-tawba-9-51 | Rien ne nous atteindra… en dehors de ce qu'Allah a prescrit \| Sourate At-Tawba 9:51 | monté (25/12, Mishary Alafasy, 24.5 s) — validé par Mo le 25/12 |
| REC-27-baqarah-2-183 | Le jeûne vous a été prescrit… voici pourquoi \| Sourate Al-Baqarah 2:183 | monté (25/12, Mishary Alafasy, 20.0 s), prévu le 2027-01-18 — validé par Mo, relecture |
| REC-28-nisa-4-110 | Tu as fauté ? Regarde ce que tu trouveras \| Sourate An-Nisâ' 4:110 | monté (25/12, Abou Bakr Ash-Shâtirî, 20.4 s), prévu le 2027-01-24 — validé par Mo, relecture |
| REC-29-muminun-23-1-3 | Ils ont réussi… et voici ce qu'ils évitent \| Sourate Al-Mu'minûn 23:1-3 | monté (25/12, Wadee' Al-Yamani, 22.1 s), prévu le 2027-01-30 — validé par Mo, relecture |
| REC-30-sad-38-29 | Tu lis le Coran… mais le médites-tu ? \| Sourate Sâd 38:29 | monté (25/12, Mishary Alafasy, 21.9 s), prévu le 2027-02-04 — validé par Mo, relecture |
| REC-31-baqarah-2-185 | Le mois de Ramadan… le mois du Coran \| Sourate Al-Baqarah 2:185 | monté (25/12, Abou Bakr Ash-Shâtirî, 51.1 s), prévu le 2027-02-08 — validé par Mo, relecture |
| REC-32-ahzab-33-41-43 | Évoque Allah… matin et soir \| Sourate Al-Ahzâb 33:41-43 | monté (25/12, Mishary Alafasy, 35.3 s), prévu le 2027-02-14 — validé par Mo, relecture |
| REC-33-imran-3-133 | Un Paradis large comme les cieux et la terre \| Sourate Âl 'Imrân 3:133 | monté (25/12, Abou Bakr Ash-Shâtirî, 22.7 s), prévu le 2027-02-18 — validé par Mo, relecture |
| REC-34-isra-17-9 | Ce Coran te guide… le suis-tu ? \| Sourate Al-Isrâ' 17:9 | monté (25/12, Mishary Alafasy, 27.1 s), prévu le 2027-02-20 — validé par Mo, relecture |
| REC-35-insan-76-8-9 | Ils nourrissent les autres… sans rien attendre \| Sourate Al-Insân 76:8-9 | monté (25/12, Abou Bakr Ash-Shâtirî, 22.8 s), prévu le 2027-02-23 — validé par Mo, relecture |
| REC-36-qadr-97 | Une nuit meilleure que mille mois \| Sourate Al-Qadr 97 | monté (25/12, Wadee' Al-Yamani, 41.8 s), prévu le 2027-02-27 — validé par Mo, relecture |
| REC-37-baqarah-2-186 | « Je suis tout proche »… invoque-Le \| Sourate Al-Baqarah 2:186 | monté (25/12, Mishary Alafasy, 28.7 s), prévu le 2027-03-03 — validé par Mo, relecture |
| REC-38-sajda-32-16-17 | Ils quittent leur lit la nuit… pour Lui \| Sourate As-Sajda 32:16-17 | monté (25/12, Abou Bakr Ash-Shâtirî, 33.5 s), prévu le 2027-03-06 — validé par Mo, relecture |
| REC-39-zumar-39-10 | Une récompense… sans compter \| Sourate Az-Zumar 39:10 | monté (25/12, Mishary Alafasy, 29.8 s), prévu le 2027-03-09 — validé par Mo, relecture |
| REC-40-hijr-15-98-99 | Le Ramadan est fini… et maintenant ? \| Sourate Al-Hijr 15:98-99 | monté (25/12, Wadee' Al-Yamani, 21.5 s), prévu le 2027-03-14 — validé par Mo, relecture |
| PHO-lot-02-oct-dec (PHO-02 à PHO-19, ×18) | Lot de photos, 2/semaine du 13/10 au 10/12/2026 (hadiths + versets + 1 invocation) | livré (18 images rendues), relecture sources à faire |
| VID-04-jafar | Il a fait pleurer un roi… avec un seul discours \| Ja'far ibn Abi Talib | **monté (FR), 4 min 58, livré le 10/10** — relecture avant publication ; voix EN prête |
| VID-05-umar | Le Prophète a prié pour que cet homme devienne musulman… et Allah a répondu \| Umar ibn al-Khattab | **monté (FR), 2 min 40, livré le 10/10** — relecture avant publication ; voix EN prête |
| VID-06-salman | Il a cherché la vérité pendant 40 ans… à travers 4 pays \| Salman al-Farisi | **monté (FR), 3 min 30, livré le 10/10** — relecture avant publication ; voix EN prête |
| VID-07-khabbab | Il est venu se plaindre… le Prophète lui a répondu par une promesse \| Khabbab ibn al-Aratt | **monté (FR), 2 min 09, livré le 10/10** — relecture avant publication ; voix EN prête |
| VID-08-sad | Sa mère a refusé de manger pendant 3 jours… pour le faire revenir en arrière \| Sa'd ibn Abi Waqqas | **monté (FR), 2 min 25, livré le 10/10** — relecture avant publication ; voix EN prête |
| VID-09-abu-bakr | S'ils regardent sous leurs pieds, ils nous verront… \| Abû Bakr as-Siddîq | **monté (FR), 3 min 08, livré le 25/12** — relecture avant publication |
| VID-10-kab | Il aurait pu mentir comme les autres… il a dit la vérité \| Ka'b ibn Mâlik | **monté (FR), 5 min 59, livré le 25/12** — relecture avant publication |
| VID-11-abu-dharr | On lui a dit de garder le secret… il l'a crié devant Quraysh \| Abû Dharr | **monté (FR), 3 min 47, livré le 25/12** — relecture avant publication |
| VID-12-thumama | Trois jours attaché dans la mosquée… libre, il est revenu \| Thumâma ibn Uthâl | **monté (FR), 3 min 03, livré le 25/12** — relecture avant publication |
| VID-13-abu-hurayra | Il pleurait pour sa mère… quand il est rentré, la porte était fermée \| Abû Hurayra | **monté (FR), 2 min 51, livré le 25/12** — relecture avant publication |
| VID-14-umm-sulaym | Pour dot, elle n'a demandé qu'une chose… \| Umm Sulaym | **monté (FR), 2 min 47, livré le 25/12** — relecture avant publication |
| VID-15-ibn-masud | Le Prophète lui a dit « Récite-moi le Coran »… puis ses yeux ont débordé \| Ibn Mas'ûd | **monté (FR), 2 min 38, livré le 25/12** — relecture avant publication |
| VID-16-uthman | Une seule eau douce à Médine… il l'a achetée pour tout le monde \| 'Uthmân ibn 'Affân | **monté (FR), 2 min 43, livré le 25/12** — relecture avant publication |
| VID-17-ali | Toute la nuit, ils ont espéré l'étendard… il est allé à un homme malade \| 'Alî ibn Abî Tâlib | **monté (FR), 2 min 24, livré le 25/12** — relecture avant publication |
| VID-18-abdullah-amr | La nuit avant la bataille, il a confié deux choses à son fils… \| Le père de Jâbir | **monté (FR), 3 min 49, livré le 25/12** — relecture avant publication |
| VID-19-abu-sufyan | Il aurait voulu mentir sur le Prophète… devant l'empereur, il a dit la vérité \| Abû Sufyân | **monté (FR), 4 min 47, livré le 25/12** — relecture avant publication |
| VID-20-umm-salama | Personne ne bougeait… son conseil a tout changé \| Umm Salama | **monté (FR), 3 min 11, livré le 25/12** — relecture avant publication |
| VID-21-amr-ibn-al-as | Il voulait le tuer… puis il n'a plus osé le regarder \| 'Amr ibn al-'Âs | **monté (FR), 2 min 54, livré le 25/12** — relecture avant publication |
| VID-22-salama-akwa | Seul, à pied, il poursuit une troupe de cavaliers \| Salama ibn al-Akwa' | **monté (FR), 3 min 55, livré le 25/12** — relecture avant publication |
| VID-23-hatib | Une lettre secrète cachée dans une tresse… écrite par un compagnon \| Hâtib ibn Abî Balta'a | **monté (FR), 2 min 54, livré le 25/12** — relecture avant publication |
| VID-24-talha | Il est entré au Paradis avant le martyr… il avait vécu un Ramadan de plus \| Talha ibn 'Ubaydullah | **monté (FR), 3 min 36, livré le 25/12**, prévu le 2027-02-12 (Ramadan 2027) — relecture avant publication |
| VID-25-zayd-coran | On lui a confié une mission plus lourde qu'une montagne \| Zayd ibn Thâbit | **monté (FR), 3 min 46, livré le 25/12**, prévu le 2027-02-19 (Ramadan 2027) — relecture avant publication |
| VID-26-abu-said | Cette nuit-là, le toit de la mosquée a coulé… et le rêve s'est réalisé \| Abû Sa'îd al-Khudrî | **monté (FR), 3 min 05, livré le 25/12**, prévu le 2027-02-26 (Ramadan 2027) — relecture avant publication |
| VID-27-fatima | Il lui a murmuré un secret… elle a pleuré, puis elle a ri \| Fâtima | **monté (FR), 3 min 45, livré le 25/12**, prévu le 2027-03-05 (Ramadan 2027) — relecture avant publication |
| VID-29-umm-hani | Son frère voulait le tuer… elle l'a protégé \| Umm Hâni' | **monté (FR), 2 min 47, livré le 25/12**, prévu le à fixer (Ramadan 2027) — relecture avant publication |
| HAD-03-grotte | Trois hommes bloqués dans une grotte… un seul remède à leur situation | Sahîh Muslim 2743 | monté (FR), en attente de relecture |
| HAD-04-tueur-repenti | Il avait tué cent personnes… voici ce qu'Allah a fait de lui | Sahîh Muslim 2766 | monté (FR), en attente de relecture |
| HAD-05-trois-epreuves | Allah a testé ces trois hommes… un seul a réussi | Sahîh al-Bukhârî 3464 | monté (FR), en attente de relecture |
| HAD-06-voleur-dattes | Il attrapait un voleur chaque nuit… jusqu'à ce que le Prophète lui révèle qui c'était | Sahîh al-Bukhârî 2311 | monté (FR), en attente de relecture |
| HAD-07-homme-englouti | Il marchait fier de lui… la terre l'a englouti | Sahîh al-Bukhârî 5789-5790 | monté (FR), en attente de relecture |
| HAD-08-branche-epineuse | Il a juste retiré une branche épineuse du chemin… et il est entré au Paradis | Sahîh al-Bukhârî 652 | monté (FR), en attente de relecture |
| HAD-09-aumone-nuit | Il a donné l'aumône trois nuits de suite… sans jamais savoir à qui | Sahîh al-Bukhârî 1421 | monté (FR), en attente de relecture |
| HAD-10-jurayj | Accusé à tort… un bébé a parlé pour le disculper | Sahîh al-Bukhârî 2482 | monté (FR), en attente de relecture |
| HAD-11-mille-dinars | Il n'avait pas de bateau… alors il a confié sa dette à Allah | Sahîh al-Bukhârî 2291, Abû Hurayra | monté (25/12, 62.3 s), en attente de relecture |
| HAD-12-nuage-jardin | Une voix dans le nuage a dit : « Arrose le jardin d'un tel » | Sahîh Muslim 2984a, Abû Hurayra | monté (25/12, 57.6 s), en attente de relecture |
| HAD-13-dernier-paradis | Le dernier homme à entrer au Paradis… sa réaction a fait rire le Prophète ﷺ | Sahîh Muslim 186a, 'Abdullâh ibn Mas'ûd | monté (25/12, 59.2 s), en attente de relecture |
| HAD-14-cendres-vent | Il avait tellement peur d'Allah… qu'il a demandé qu'on disperse ses cendres | Sahîh al-Bukhârî 3481, Abû Hurayra | monté (25/12, 47.5 s), en attente de relecture |
| HAD-15-dettes-pardonnees | Il effaçait les dettes de ceux qui ne pouvaient pas payer… voici sa récompense | Sahîh al-Bukhârî 2078, Abû Hurayra | monté (25/12, 39.8 s), en attente de relecture |
| HAD-16-frere-visite | Il allait juste rendre visite à son frère… un ange l'attendait sur la route | Sahîh Muslim 2567a, Abû Hurayra | monté (25/12, 39.1 s), en attente de relecture |
| HAD-17-jarre-or | Ils ont trouvé une jarre d'or… et aucun des deux ne voulait la garder | Sahîh al-Bukhârî 3472, Abû Hurayra | monté (25/12, 50.2 s), en attente de relecture |
| HAD-18-femme-chat | Elle a enfermé un chat… et c'est ce qui l'a perdue | Sahîh al-Bukhârî 3482, 'Abdullâh ibn 'Umar | monté (25/12, 37.8 s), en attente de relecture |
| HAD-19-bedouin-mosquee | Un bédouin a uriné dans la mosquée… la réaction du Prophète ﷺ va te surprendre | Sahîh al-Bukhârî 220, Abû Hurayra | monté (25/12, 33.3 s), en attente de relecture |
| HAD-20-carte-bitaqa | 99 registres de péchés… et une petite carte a tout emporté | Jâmi' at-Tirmidhî 2639, 'Abdullâh ibn 'Amr ibn al-'Âs, jugé sahîh (Darussalam), hasan gharîb selon at-Tirmidhî | monté (25/12, 64.7 s), en attente de relecture |
| HAD-21-mosquee-tombe | Personne ne l'avait remarqué… sauf le Prophète ﷺ | Sahîh al-Bukhârî 458, Abû Hurayra | monté (25/12, 40.7 s), en attente de relecture |
| HAD-22-trois-premiers-juges | Les trois premiers jugés le Jour dernier… ce n'est pas ceux que tu crois | Sahîh Muslim 1905a, Abû Hurayra | monté (25/12, 51.6 s), en attente de relecture |
| HAD-23-jetais-malade | Allah dira : « J'étais malade et tu ne M'as pas rendu visite » | Sahîh Muslim 2569, Abû Hurayra (hadith qudsî) | monté (25/12, 48.2 s), en attente de relecture |
| HAD-24-mere-deux-filles | Elle n'avait qu'une datte… ce qu'elle en a fait lui a ouvert le Paradis | Sahîh Muslim 2630, 'Â'icha | monté (25/12, 39.9 s), en attente de relecture |
| HAD-25-deux-hommes | Il a dit à son frère : « Allah ne te pardonnera jamais »… voici ce qui lui est arrivé | Sunan Abî Dâwud 4901, Abû Hurayra, jugé sahîh par al-Albânî | monté (25/12, 60.6 s), en attente de relecture |
Deux extraits de Mus'ab en reel : faits puis mis de côté (décision du 30/09).

## 13. Questions ouvertes
- ~~Récupération de l'audio : à rechercher une autre route.~~ **Fermée le 10/10/2026** : blocage par politique réseau de l'organisation, définitif, aucune route possible — voir §3 pour les deux chemins de remplacement.
- Rappel RAP-01 : avec les seuls minimums du §3, la voix ne passe que de 24,7 s à 25,6 s (+0,94 s) ; si Mo la trouve encore rapide, proposer `atempo` −4/5 % ou des minimums plus longs.
- Format quiz YouTube : proposé (1 par cycle, à la place d'une photo, une seule bonne réponse, explication sourcée) — en attente du « go » de Mo.
- Horaires de publication : à tester 2 semaines.
- **Récits 3D** : identifiant du format à fixer (proposé : `R3D-01-nuage`).
- Le reel Anas fait 56 s pour un objectif de 45 s : à trancher.

## 14. Historique
- 27–28/09/2026 : pilote Khalid ; nom Sabil Nour ; kit YouTube.
- 29/09 : Bilal ; photos semaine 1 ; « Le chien et le puits » ; script Mus'ab.
- 30/09 : « La natte » ; charte à deux ambiances ; vidéo Mus'ab livrée ; règle « nom du fichier = titre » ; décision des reels compagnons indépendants.
- 02/10 : calendrier de 14 jours.
- 03/10 : reel de la lampe des Ansâr (rendu enrichi).
- 04/10 : règle des photos (titre = nom du fichier + légende).
- 09/10 : voix Sébastien – Narrator v3 inscrite (voice_id) ; Claude génère la voix off ; dépôt GitHub `islam-kit` créé et structuré ; format Rappel ajouté ; plan de la version anglaise.
- 09/10/2026 (suite) : méthode PDF validée (`docs/METHODE_PRODUCTION.pdf`) ; instructions collées dans le projet ; migration des anciens contenus dans le dépôt : scripts (`scripts/fr/`), voix (`voix/fr/`), images (`images/par_contenu/`), moteur de montage par format (`moteur/`), sons (`sons/`), polices et logos (`charte/`), catalogue (`catalogue/catalogue.json`).
- 09/10/2026 (soir) : montage RAP-01 livré (format Rappel typographique ; moteur `moteur/rappel-peches/` ; arabe de l'invocation vérifié sur sunnah.com ; Coran 2:34 copié de quran.com ; aucun son ni fond vocal pendant la citation coranique).
- 09/10/2026 (v2) : RAP-01 refait avec 4 objets détourés en mouvement sur fond crème (tapis, mains, silhouette de dos, lampe) — règle ajoutée au §2 point 5.
- 09/10/2026 (nuit) : 6 scripts de récitation écrits pour couvrir les 3 prochains samedis de récitation (cycles 2 et 3) : REC-03 (Ash-Sharh 94:5-8), REC-04 (Ar-Ra'd 13:28), REC-05 (Al-Baqarah 2:153), REC-06 (At-Talaq 65:2-3), REC-07 (Al-Mulk 67:1-2), REC-08 (Al-'Asr 103 entière). Traductions Hamidullah vérifiées par recherche web (quran.com/fr, quran-uni.com) ; texte arabe à revérifier au montage sur quran.com + alquran.cloud comme d'habitude. Récitateur proposé par défaut : Abou Bakr Ash-Shâtirî (comme REC-01/02), à confirmer par Mo.
- 09/10/2026 (soir, suite) : Mo a déposé dans le chat l'audio de 5 récitateurs réels (vidéos mp4, audio extrait en mp3) pour REC-03, REC-04, REC-05, REC-07, REC-08 — récitateurs : Mishary Alafasy (REC-03, REC-05, REC-07), Abou Bakr Ash-Shâtirî (REC-04), Wadee' Al-Yamani (REC-08). Nouveau dossier `audio/recitations/<ID>.mp3` créé pour cet usage (distinct de `voix/fr/`, réservé à la voix ElevenLabs du narrateur). At-Talaq (ancien REC-06) écarté par Mo (verset trop long) et remplacé par Az-Zumar 39:53 (nouveau REC-06). Mo a demandé 2 versets de plus pour arriver à 8 vidéos sur le mois : REC-09 (Al-Ikhlas 112, sourate entière) et REC-10 (Yunus 10:62).
- 09/10/2026 (soir, fin) : audio déposé pour les 3 derniers — Al-Ikhlas (REC-09, Alafasy) et Az-Zumar 39:53 (REC-06, Alafasy) nommés clairement ; le 3e fichier (vidéo WhatsApp sans nom) a été confirmé par Mo : Yunus 10:62, récitateur Wadee' Al-Yamani. Les 8 récitations du lot ont maintenant leur audio et sont prêtes pour relecture avant montage.
- 09/10/2026 (nuit, suite) : lot de 18 photos (#PHOTO) écrit pour couvrir les 2 prochains mois à raison de 2/semaine (mardi + jeudi, 13/10 au 10/12/2026), à la demande de Mo — exception assumée à la règle « 1-2 cycles par lot #SCRIPT » (signalée et validée par Mo avant d'écrire). 10 hadiths (Bukhârî, Muslim, Tirmidhî), 7 versets (trad. Hamidullah, vérifiés sur quran.com/fr), 1 invocation (Abû Dâwud 1522). Aucun doublon avec les sources déjà utilisées (PHO-S1, vidéos, récitations). Traductions des hadiths faites à partir du texte anglais de sunnah.com : arabe et traduction à reconfirmer au montage, comme pour les scripts de récitation. Fichier : `scripts/fr/PHO-lot-02-oct-dec.md`.
- 09/10/2026 (nuit, fin) : les 18 photos du lot ci-dessus ont été rendues (moteur `moteur/photo/`, gabarit `photo.html` réutilisé tel quel) et livrées à Mo en un ZIP. Arabe de chaque hadith reconfirmé sur sunnah.com (et des versets sur quran.com/api.alquran.cloud) avant le rendu, donc la note « à reconfirmer au montage » ci-dessus est levée pour ce lot — il reste seulement la relecture finale par une personne de confiance avant publication (règle §8.8). Images dans `images/par_contenu/PHO-lot-02-oct-dec/`.
- 09/10/2026 (nuit, suite 2) : **changement de plan** — Mo a demandé la version anglaise maintenant, au lieu d'attendre les 3-5 mois prévus au §11. Signalé à Mo avant d'exécuter ; confirmé. Les 18 photos du lot PHO-02/19 ont été refaites en anglais (mêmes sources, même arabe) : traductions **réelles**, pas retraduites du français — hadiths depuis la traduction anglaise officielle de sunnah.com (citée telle quelle), versets en **Saheeh International** (quran.com), chaque page revérifiée par fetch le 09/10/2026. Fichier : `scripts/en/PHO-lot-02-oct-dec.md` ; images : `images/par_contenu/PHO-lot-02-oct-dec-en/`. Le reste du plan anglais (voix ElevenLabs en anglais, vidéos) n'a pas changé : toujours en attente, à décider par Mo contenu par contenu.
- 09/10/2026 (nuit, suite 3) : 5 histoires de compagnons proposées à Mo pour les 4 prochaines vidéos du vendredi ; Mo a validé les 5 (« on fais les 5 je les aime toutes »). 5 scripts #VID écrits : VID-04-jafar (Ja'far ibn Abi Talib, Musnad Ahmad 1740 hasan), VID-05-umar (Umar ibn al-Khattab, Tirmidhî 3681 + Bukhârî 3684), VID-06-salman (Salman al-Farisi, Musnad Ahmad, type sîra), VID-07-khabbab (Khabbab ibn al-Aratt, Bukhârî 3852/6943), VID-08-sad (Sa'd ibn Abi Waqqâs, Muslim 1748c). Deux points signalés à Mo avant d'écrire (règle « pas de récits populaires sans source solide ») : pour Umar, le récit de la sœur Fatima est écarté (chaîne faible/munkar selon al-Dhahabî) et remplacé par l'invocation du Prophète ﷺ + le témoignage d'Ibn Mas'ûd ; pour Khabbab, le détail des braises sur le dos est écarté (Ibn Mâjah 153, da'if) et remplacé par la plainte à l'ombre de la Ka'ba. Les 5 scripts sont en attente de validation de Mo avant « ok voix ».
- 10/10/2026 : retours de Mo sur les 5 scripts, appliqués. Ja'far : noms réels des envoyés de Quraysh ajoutés (Amr ibn al-'Âs, Abdallah ibn Abi Rabî'a) ; Mo a demandé une vraie récitation audio (plutôt qu'une description) pour la scène Maryam — accepté, récitateur confirmé : **Mishary Alafasy**, audio à déposer dans `audio/recitations/VID-04-jafar.mp3`. Umar : Mo a demandé plus de détail sur « la façon dont il s'est converti » et « la peur des compagnons » — signalé que cette scène précise (Dar al-Arqam, épée, Hamza) appartient à la même chaîne faible/munkar que le récit de la sœur déjà écarté ; deux options proposées, **Mo a choisi l'option A** (rester 100% sourcé, texte étoffé avec le contexte authentique). Khabbab et Sa'd : enrichis avec des détails authentiques supplémentaires tirés des hadiths complets (Bukhârî 3612/3852 pour Khabbab ; Bukhârî 3728 pour Sa'd) suite au retour « trop générique ». Sa'd : correction du prénom « Hamna » (non sourcé, retiré). Salman : inchangé, validé tel quel.
- 10/10/2026 (suite) : étapes suivantes demandées par Mo et réalisées : (1) estimation du coût ElevenLabs (`estimate_only`, Eleven v3, 1 prise, voix Sébastien) pour les 5 scripts — total ~10 304 crédits (~1,87 $), détail par vidéo dans le chat ; (2) PDF unique des 5 scripts français livré à Mo (`Sabil-Nour-5-scripts-VID-fr.pdf`) ; (3) version anglaise des 5 scripts écrite (`scripts/en/VID-04-jafar.md` à `VID-08-sad.md`, traductions réelles depuis les sources anglaises déjà vérifiées, pas retraduites du français) — statut « script à valider », en attente que Mo valide d'abord les versions françaises avant de passer à l'anglais ; (4) document des prompts d'images (anglais, 5 histoires, 76 images au total) livré à Mo pour usage dans ChatGPT, avec consigne d'un ZIP par histoire en sortie.
- 10/10/2026 (nuit) : sur ordre de Mo (« fais moi les voix off en francais »), génération réelle (facturée, 1 prise, Eleven v3, voix Sébastien – Narrator) de la voix off française des 5 scripts #VID validés. Durées/coûts : VID-04-jafar 230 s / 2776,72 crédits ; VID-05-umar 138,4 s / 1880,81 crédits ; VID-06-salman 183,6 s / 2356,76 crédits ; VID-07-khabbab 101,36 s / 1728,83 crédits ; VID-08-sad 125,04 s / 1560,84 crédits — total ≈ 10 304 crédits, conforme aux estimations faites avant génération. Les 5 liens de flow ElevenLabs ont été donnés à Mo (téléchargement bloqué côté Claude, cf. §3) pour qu'il dépose chaque MP3 dans `voix/fr/<ID>.mp3`. Catalogue mis à jour en conséquence ; versions anglaises des voix et des vidéos toujours en attente, à ne commencer qu'après validation complète des 5 vidéos françaises (demande explicite de Mo).
- 10/10/2026 (nuit, suite) : voix anglaise choisie — Mo a demandé une voix calme, posée, profonde, adaptée au récit religieux ; 3 voix de la bibliothèque ElevenLabs proposées sans coût (recherche gratuite, aucune génération) : Keanu, Darren, Rafaga. **Mo a choisi Rafaga** (`voice_id` `68sMPAsdt7bCNPLgaEmA`). Inscrite au §3 pour servir à toutes les futures voix off anglaises du canal. Première voix off anglaise générée le même soir en test (VID-04-jafar, 163,68 s, 2 696,73 crédits). Mo a aussi comparé avec une autre voix de la bibliothèque (Nathan – Deep Podcast Narrator, écoutée gratuitement via l'aperçu, aucune génération) avant de confirmer définitivement **Rafaga**.
- 10/10/2026 (nuit, fin) : question de la récupération de l'audio **fermée définitivement** après vérification de l'état du proxy réseau : `storage.googleapis.com` est refusé par la politique d'organisation (403, policy denial), indépendamment du modèle utilisé. §3 et §13 mis à jour avec les deux seuls chemins possibles (Mo télécharge et dépose sur GitHub, ou Mo joint le fichier au chat et Claude le pousse). Pour contourner la lenteur de l'interface ElevenLabs Flows (Mo la trouve trop compliquée), Claude a pris l'habitude de donner directement les liens de téléchargement signés (`master_url`/`content_url`, valables ~2h) en plus du lien de flow.
- 10/10/2026 (nuit, suite) : Mo a confirmé **Rafaga** comme voix anglaise définitive après avoir comparé avec Nathan (Deep Podcast Narrator, écoutée gratuitement, non retenue). Les 4 histoires anglaises restantes ont été générées (1 prise, Eleven v3, Rafaga) : VID-05-umar 99,52 s / 1 760,82 crédits ; VID-06-salman 167,36 s / 2 293,77 crédits ; VID-07-khabbab 94,56 s / 1 653,83 crédits ; VID-08-sad 97,76 s / 1 481,85 crédits. Avec le test de Ja'far (163,68 s / 2 696,73 crédits), les 5 voix anglaises sont complètes — total ≈ 9 887 crédits. En attente que Mo télécharge les 5 MP3 et les dépose dans `voix/en/<ID>.mp3`. Catalogue mis à jour.
- 10/10/2026 (matin) : Mo a envoyé les 5 MP3 français (déposés dans `voix/fr/<ID>.mp3`) et un ZIP de 21 images pour VID-04-jafar (plus que les 18 prévues : quelques variantes supplémentaires sur la scène de la récitation/pleurs, utiles pour le montage). Images vérifiées une à une (aucun visage, respect du style demandé, arche finale conforme) puis renommées `VID-04-jafar_S_<n°scène>_<sujet>.png` et déposées dans `images/par_contenu/VID-04-jafar/`. Poussé sur GitHub ; catalogue mis à jour. VID-04-jafar est maintenant prêt pour le montage (voix + images complètes). Les 4 autres histoires ont leur voix FR mais attendent encore leurs images.
- 10/10/2026 (matin) : **montage de VID-04-jafar (FR)** fait dans la même discussion que les scripts, à la demande explicite de Mo (« fais la première vidéo maintenant »), exception à la règle « une discussion = une tâche ». Moteur : copie de `video-longue-musab` → `moteur/video-longue-jafar/` (nouvelle référence des vidéos du vendredi). Nouveautés validées par Mo : (1) **vraie récitation insérée** pour la scène Maryam — Mishary Alafasy, Maryam 19:1-4 (audio envoyé par Mo, vérifié par transcription de l'arabe, coupé juste après « رَبِّ شَقِيًّا » car le début du v. 5 suivait), écran émeraude + arche (image J18) avec arabe (quran.com, Uthmani) + traduction Hamidullah (quran.com) verset par verset ; **aucun son, aucun fond vocal, aucun effet sous le Coran** (vérifié : 0 dans les pistes effets et fond pendant la récitation) ; audio rangé dans `audio/recitations/VID-04-jafar.mp3`. (2) **Motion design avec objets détourés**, **à quelques endroits seulement** (précision de Mo : pas partout) : cadeaux de Quraysh qui tombent, cruche/pain puis mains en prière pendant les valeurs du discours, bâton du Négus posé à terre, cadeaux rendus qui sortent du cadre — fond crème #F4F1EA, sous-titres à l'encre (#141414, mot clé émeraude) sur ces plans ; détourés dans `images/par_contenu/VID-04-jafar/detoures/`. Pauses : minimums du §3 appliqués automatiquement (jamais de raccourcissement), cartes de chapitre sur 3,3 s de silence, 7 chapitres. Durée 298,5 s (≤ 5 min). Miniatures « UN ROI… / A PLEURÉ. » (trône vide) dans `images/par_contenu/VID-04-jafar/miniatures/`. Le MP4 pleine qualité (156 Mo) dépasse la limite d'envoi du chat (30 Mo) : aperçu 720p envoyé à Mo pour relecture ; la récupération du fichier final reste à régler (les « releases » GitHub sont refusées pour cette session).
- 10/10/2026 (après-midi) : à la demande de Mo (« on vas creer 8 video pour les 2 mois avenir ») — lot #HADITH de 8 reels hadith couvrant les 2 prochains mois (4 cycles de 14 jours × 2 reels hadith). 8 scripts écrits : HAD-03-grotte (Muslim 2743, les trois hommes dans la grotte), HAD-04-tueur-repenti (Muslim 2766, l'homme qui avait tué cent personnes), HAD-05-trois-epreuves (Bukhârî 3464, le lépreux/le chauve/l'aveugle), HAD-06-voleur-dattes (Bukhârî 2311, Abû Hurayra et le diable déguisé, Ayat al-Kursî), HAD-07-homme-englouti (Bukhârî 5789-5790, l'orgueil puni), HAD-08-branche-epineuse (Bukhârî 652, geste simple récompensé), HAD-09-aumone-nuit (Bukhârî 1421, l'aumône donnée sans savoir à qui), HAD-10-jurayj (Bukhârî 2482, accusé à tort, le bébé qui parle). Toutes les sources vérifiées sur sunnah.com le 10/10/2026 ; aucun doublon avec les hadiths déjà utilisés (HAD-01, HAD-02, COMP-01/02, PHO-S1, PHO-lot-02, RAP-01). Rendu cinéma (référence HAD-02-natte) pour les 8. Catalogue mis à jour (statut « script proposé »). En attente de la validation de Mo (corrections groupées en un seul message), puis « ok voix » pour les 8, puis Mo génère les images (banque encore vide à ce jour) ; une fois les 8 vidéos françaises livrées, Mo a demandé de refaire les 8 en anglais avec leur propre voix off, comme pour les 5 VID (voix Rafaga).
- 10/10/2026 (après-midi, suite) : Mo a validé les 8 scripts sans correction (« oui »). Voix off française générée pour les 8 (1 prise, Eleven v3, Sébastien – Narrator) : HAD-03-grotte 76,9 s / 970,90 crédits ; HAD-04-tueur-repenti 79,7 s / 1041,90 crédits ; HAD-05-trois-epreuves 102,2 s / 1341,87 crédits ; HAD-06-voleur-dattes 99,4 s / 1386,86 crédits ; HAD-07-homme-englouti 18,3 s / 262,97 crédits ; HAD-08-branche-epineuse 18,1 s / 245,98 crédits ; HAD-09-aumone-nuit 73,2 s / 991,90 crédits ; HAD-10-jurayj 84,3 s / 999,90 crédits — total ≈ 7 242 crédits (≈ 1,32 $), conforme à l'estimation. Les 8 liens de téléchargement (signés, valables ~2h) et le lien de flow ElevenLabs ont été donnés à Mo (téléchargement bloqué côté Claude, cf. §3) pour qu'il dépose chaque MP3 dans `voix/fr/<ID>.mp3`. Catalogue mis à jour (statut « voix générée, en attente du dépôt du MP3 »).
- 10/10/2026 (après-midi, fin) : Mo a joint les 8 MP3 au chat (contournement du blocage de téléchargement, cf. §3). Fichiers vérifiés (MP3 valides, non vides) et déposés dans `voix/fr/HAD-03-grotte.mp3` à `voix/fr/HAD-10-jurayj.mp3`, poussés sur GitHub. Catalogue mis à jour (statut « voix FR déposée ; images en attente », champ `voix` renseigné pour les 8). Prochaine étape : Mo génère/fournit les images (vérifier `images/banque/` d'abord, encore vide) pour chacun des 8 reels avant montage.
- 10/10/2026 (après-midi) : Mo a envoyé 7 ZIP d'images pour les reels hadith (H3_11, H4_08, H5_11, H6_06, H7_06, H8, H10 — soit HAD-03, 04, 05, 06, 07, 08 et 10 ; **HAD-09-aumone-nuit manquant**, aucun fichier reçu pour cet ID). Images vérifiées une à une par échantillonnage (format 940/941×1672, conforme au 9:16 de référence HAD-02-natte ; aucun visage visible, dos/capuches/ombre partout où des personnes apparaissent, conforme à la règle du §8) puis renommées `<ID>_<nom original>.png` et déposées dans `images/par_contenu/HAD-0{3,4,5,6,7,8}-*/` et `images/par_contenu/HAD-10-jurayj/` (57 images au total ; HAD-03 et HAD-05 ont une image bonus en plus des prompts prévus). Poussé sur GitHub. Catalogue et §12 mis à jour (statut « prêt pour montage ») pour les 7 complets ; HAD-09 reste au statut « voix FR déposée ; images en attente ». **Point de vigilance signalé à Mo** : l'image H10_06 (Jurayj traîné dehors) montre, à travers une porte ouverte à l'arrière-plan, une forme ressemblant à un crucifix avec bougies sur un mur intérieur — à vérifier/recadrer au montage si jugé gênant.
- 10/10/2026 (soir) : Mo a envoyé les 6 images de HAD-09 (renommées H9_01 à H9_06 selon les prompts) et demandé de flouter le crucifix d'arrière-plan de H10_06 (fait). Même traitement appliqué, par cohérence, à deux autres croix repérées au contrôle : gravée au-dessus de la porte de l'ermitage du moine (H4_02) et sur le pignon de l'ermitage (H10_01). **Les 8 reels hadith HAD-03 à HAD-10 (FR) montés** avec un **nouveau moteur commun** `moteur/hadith-cinema-commun/` (un `cfg.py` + `script.txt` par reel, voir son README) qui reprend le rendu cinéma validé de HAD-02 (photo plein cadre + mouvement de caméra, poussière dans la lumière, sous-titres mot à mot, mots clés dorés, citations en italique, mot fort « frappé » avec riser + impact, fond vocal sans instrument, −14 LUFS). Pauses minimales du §3 ajoutées automatiquement (jamais de raccourcissement). Fin : silence 1,2 s → carte arabe + traduction + source → Abonne-toi. Textes arabes des cartes finales copiés de sunnah.com (Muslim 2743 et 2766, Bukhârî 3464, 2311, 5789, 652, 1421, 2482). Sur les phrases où parle le Prophète ﷺ (HAD-06), uniquement des plans sans personnage (pièce vide, lumière). Sur demande de Mo, images partagées entre histoires quand le décor correspond (H9_01 dans HAD-06, H8_05 dans HAD-09, H3_07 dans HAD-10). Images non utilisées : H5_04 (femme aux cheveux longs, hors sujet : l'histoire ne parle que de trois hommes). Durées : HAD-03 87,0 s ; HAD-04 90,5 s ; HAD-05 114,1 s ; HAD-06 112,3 s ; HAD-07 27,7 s ; HAD-08 27,6 s ; HAD-09 84,9 s ; HAD-10 95,3 s (au-delà des 30–45 s visés au §4 pour 6 d'entre eux, la longueur étant fixée par les voix validées). Miniatures 1080×1920 seulement (reels) dans `images/par_contenu/<ID>/miniatures/`. MP4 pleine qualité trop lourds pour le chat (> 30 Mo) : copies de livraison compressées envoyées à Mo ; MP4 finaux à ranger dans Google Drive (`Sabil Nour/Rendus/`). Prochaine étape : relecture de Mo + personne de confiance, puis versions anglaises (voix Rafaga).
- 10/10/2026 (après-midi) : **VID-05 à VID-08 montés (FR)** à la suite, sur demande de Mo (« fais-les toutes une à une »), avec un **moteur commun** : `moteur/video-longue-commun/` (un `cfg.py` + `script.txt` par vidéo ; `setup.sh` → `align.py` → `core_timeline.py` → `build_html.py` → `render_full.sh` → `prep_delivery.py`). Durées : Umar 160 s, Salman 210 s, Khabbab 129 s, Sa'd 145 s (sous les 4–5 min, longueur fixée par les voix validées). Motion design objet détouré **à quelques endroits seulement** (Umar : sabre ; Salman : chaînes, dattes, cadeau ; Khabbab : marteau, mouton ; Sa'd : arc, bol et cruche). Sur demande de Mo, **images partagées entre histoires** quand le lieu correspond (La Mecque/Ka'ba d'Umar dans Khabbab et Sa'd, caravane de Salman dans Khabbab, désert/Ka'ba de Khabbab dans Umar). **Images écartées pour le respect des règles** : `SA15` (dos nu « sceau de la prophétie » = représentation du Prophète ﷺ, jamais utilisée, fichier renommé `_NE-PAS-UTILISER`) ; `K8` (marcheur avec sac à dos moderne, anachronique, renommé `_NE-PAS-UTILISER`) ; `K4` uniquement recadrée pour cacher le dôme vert (anachronique) ; `SA16` (mains plantant) utilisée seulement sur la phrase où c'est Salman qui doit payer les palmiers, jamais sur la phrase où le Prophète ﷺ les plante ; aucune image de mains sur les invocations du Prophète ﷺ. Corrections moteur : attente du chargement de toutes les images avant rendu (écran noir évité), calage des mots sur les vrais silences élargi, carte titre et carte de chapitre jamais superposées, miniatures à taille de texte automatique. Livraison : le transfert vers l'ordinateur de Mo est limité (30 Mo par fichier, connexion lente) → chaque vidéo est déposée dans `Téléchargements\<Nom>_video` en morceaux de 6 Mo + un `.bat` qui les recolle au bon titre (contrôle d'intégrité fait avant envoi).
- 11/10/2026 : REC-11 At-Takâthur 102:6-8 monté et livré dans la discussion des scripts, à la demande explicite de Mo (exception à « une discussion = une tâche », dernière fois selon Mo). Audio envoyé par Mo comme « la sourate » : la transcription montre seulement les versets 6-8 complets (fin du v. 5 coupée au début, fragment du mot suivant à la fin) → vidéo limitée aux versets 6-8. Moteur `moteur/recitation-takathur/` (copie de `recitation-kahf`). Aucun son ajouté sous le Coran ; écrans de fin silencieux.
- 11/10/2026 (suite) : Mo a renvoyé l'enregistrement complet d'At-Takâthur → REC-11 refait sur la sourate entière (8 versets, v. 1-2 affichés ensemble car récités d'un souffle) ; ID renommé `REC-11-takathur-102` (remplace `REC-11-takathur-102-6-8`).
- 11/10/2026 (suite 2) : 4 nouveaux Rappels proposés et validés par Mo (« oui ça me va ») : RAP-02-patience (Sahîh Muslim 2999, « étonnante est l'affaire du croyant »), RAP-03-pardon (Coran 3:134, dominer sa colère/pardonner), RAP-04-bonne-parole (Bukhârî 6018, dire du bien ou se taire), RAP-05-repentir (Muslim 2747, la monture perdue — numéro à reconfirmer sur sunnah.com). Voix off FR générée (1 prise, Eleven v3, Sébastien – Narrator) : 23,07 s / 334,97 cr. · 19,33 s / 267,97 cr. · 15,80 s / 241,98 cr. · 14,84 s / 252,97 cr. (total ≈ 1098 crédits, conforme à l'estimation). Mo a joint les 4 MP3 au chat ; déposés dans `voix/fr/RAP-0{2,3,4,5}-*.mp3`. 4 scripts écrits avec découpage en scènes (`scripts/fr/RAP-02-patience.md` à `RAP-05-repentir.md`), reprenant le style validé de RAP-01 (typographique crème + objets détourés pour l'accroche/la morale, émeraude + arche pour les citations). **Mo a demandé le montage immédiat des 4** ; mais aucune image n'existe encore pour ces 4 contenus (le style Rappel exige 1 objet détouré par scène crème, comme RAP-01 §2.5) — montage bloqué en attendant que Mo génère et dépose les 7 images (prompts anglais donnés dans le script de chaque ID, à déposer dans `images/par_contenu/RAP-0{2,3,4,5}-*/`). Catalogue mis à jour (statut « voix FR déposée ; images en attente »).
- 11/10/2026 (suite 3) : Mo a envoyé les 7 images (ZIP, objets sur fond uni, aucun visage — vérifiées) → détourées (rembg isnet) et rangées dans `images/par_contenu/RAP-0{2,3,4,5}-*/`. **Les 4 Rappels montés en même temps** avec un **nouveau moteur commun** `moteur/rappel-commun/` (un `cfg.py` par Rappel, voir son README) qui reprend le rendu de RAP-01 : crème + objet en mouvement pour l'accroche/la morale, émeraude + arche pour les citations (arabe révélé de droite à gauche, source dorée), carton source + « Une histoire chaque vendredi sur @sabilnour » + Abonne-toi. Pauses minimales du §3 ajoutées automatiquement (jamais de raccourcissement). RAP-03 : **aucun son ni fond vocal sous le verset 3:134** (vérifié : silence total des pistes effets/fond pendant la citation). À l'écran, la traduction affichée de 3:134 est celle de Hamidullah (« qui dominent leur rage et pardonnent à autrui ») ; la voix, validée avant, dit « colère » / « aux gens » (légère différence signalée à Mo). Arabe : Bukhârî 6018 repris de PHO-08 (vérifié le 09/10) ; Muslim 2999, Muslim 2747 et Coran 3:134 écrits sans pouvoir rouvrir sunnah.com/quran.com dans cette session (accès refusé) → **à reconfirmer avant publication**. Durées : 31,5 s · 28,0 s · 24,7 s · 22,6 s. Miniatures 9:16 seulement (demande de Mo) dans `miniatures/<ID>/`. MP4 envoyés à Mo dans le chat (4–6 Mo chacun) ; à ranger dans Google Drive (`Sabil Nour/Rendus/`).
- 11/10/2026 (soir) : 4 reels compagnons COMP-03 à COMP-06 écrits, voix générées (1 prise chacune, ~3 530 crédits), images fournies par Mo (ZIP, photos plein cadre, aucun visage), puis **montés en style apparition** avec un nouveau moteur commun `moteur/apparition-commun/` (un `cfg.py` de scènes par reel ; même rendu que la lampe des Ansâr : objets détourés rembg sur crème, photos fondues dans le crème, scènes de nuit, carte de citation, « Ce qu'on retient », Abonne-toi). **Erreur corrigée en cours de route** : un premier montage avait été lancé avec le rendu cinéma (moteur hadith) parce que les images étaient des photos plein cadre ; Mo l'a arrêté — rappel : **COMPAGNON = apparition (objets détourés), HADITH/VID = cinéma**, quelle que soit la forme des images fournies (on détoure). Minaret anachronique effacé sur l'image de Médine (AY2). Durées 59,5 à 84,8 s, au-delà des 30–45 s visés (longueur fixée par les voix validées : à l'avenir, viser ~550 caractères de voix off pour 40 s). Sources Sîra/Musnad (COMP-03, 05, 06) à faire relire avec une attention particulière. Miniatures dans `miniatures/<ID>/`.
- 24–25/12/2026 : **lot de 15 reels hadith HAD-11 à HAD-25** (production en masse, programmée par Mo). Sujets validés par Mo ; chaque récit relu sur sunnah.com (HAD-20 : Tirmidhî le dit *hasan gharîb*, Darussalam *sahîh* ; HAD-21 : « un homme ou une femme » → « une personne »). Voix : 15 prises uniques (Eleven v3, Sébastien – Narrator), 3 989 crédits ; « ﷺ » est prononcé « que la paix et le salut d'Allah soient sur lui ». Images : 111 fournies par Mo (ChatGPT, 1080×1920, document Word de prompts). Montage dans la même discussion à la demande de Mo, avec `hadith-cinema-commun` ; arabe des cartes finales copié de sunnah.com. **Moteur modifié** : `timeline.py` ajoute un fondu de 12 ms de part et d'autre de chaque silence inséré (plus aucun clic aux raccords, suite aux craquements constatés sur d'anciens lots) ; nouveau `thumb169.py` (miniature 1280×720). Règle appliquée : sur les lignes où parle le Prophète ﷺ, plan sans personnage (4 plans corrigés : HAD-18, 19, 22, 24). Tous les rendus à −14 LUFS, crête ≤ −0,8 dBFS. Durées 33 à 64 s (HAD-11, 12, 13, 20, 25 dépassent 45 s : longueur fixée par les voix validées). Miniatures 9:16 et 16:9 dans `miniatures/<ID>/` ; MP4 à ranger dans Drive (`Sabil Nour/Rendus/`).
- 25/12/2026 : **15 Rappels RAP-06 à RAP-20** montés avec `moteur/rappel-commun/` (scripts et voix validés par Mo, 2 286 crédits, 22 images ChatGPT + objets de la banque réutilisés). Arabe copié de sunnah.com et quran.com (texte uthmani). RAP-19 cite Bukhârî **7563** et non 6406 : c'est la version où les deux paroles sont dans l'ordre dit par la voix. Moteur modifié : fondus de 12 ms aux raccords ; jamais de pause insérée hors d'un vrai silence ; marges de l'arche élargies ; `final.sh` (tout en une commande) ; Whisper **sans** `chunk_length_s` pour les voix de moins de 30 s (sinon les temps de fin sont faux). Durées 26 à 35 s.
- 25/12/2026 : **décision de Mo — nouvelle stratégie jusqu'à 1 000 abonnés** (381 ce jour) : plus de photos, uniquement des vidéos ; tout ce qui était sur l'ordinateur avant ce lot est déjà publié ; nouveau départ avec 15 reels hadith (HAD-11 à 25), 15 rappels (RAP-06 à 20), puis 15 reels compagnons et 15 récitations, vidéos du vendredi en plus. Hadith un jour sur deux, les autres formats dans les intervalles. Dossier de Mo : `01 SABIL NOUR\3 mois a venir\FR\<format>\<ID>\` (MP4 + miniature 9:16 + `Titre et description.txt`).
- 25/12/2026 : lot de **15 reels compagnons COMP-07 à COMP-21** : scripts écrits (sources Bukhârî/Muslim vérifiées sur sunnah.com, Coran 3:92 sur quran.com), voix lancées sur ordre direct de Mo (1 prise chacune, 3 107 crédits, flow ElevenLabs « Reels compagnons COMP-07 a COMP-21 »), 43 images à fournir par Mo. Durée maximale demandée par Mo : 40–45 s. Les vidéos du vendredi VID-09 et suivantes sont produites dans une autre discussion. Ensuite : récitations du Coran.
- 25/12/2026 : **COMP-07 à COMP-21 montés** en apparition (35 à 45 s, 43 images ChatGPT détourées + objets de la banque). Moteur `apparition-commun` amélioré : `align.py` cale chaque phrase sur les vrais silences de la voix (comparé aux temps ElevenLabs : écart < 0,1 s) ; fondus de 12 ms aux raccords, jamais de pause insérée dans la parole ; option `coran=True` sur une scène = aucun son sous le verset ; `LEAD`, `RETAIN_HOLD`, `SUB_CARD` réglables dans `cfg.py` ; miniatures ajustées à la largeur ; interlignes élargis pour les accents. Whisper en deux morceaux < 30 s (`asr3.mjs`).
- 25/12/2026 : **10 vidéos du vendredi VID-09 à VID-18 montées (FR)** avec `moteur/video-longue-commun/` : scripts relus sur sunnah.com, voix Sébastien (1 prise chacune), 151 images ChatGPT fournies par Mo (15 scènes environ + 1 objet détouré par vidéo). Titre, sources, miniatures et moteur : voir `catalogue/catalogue.json` et `scripts/fr/<ID>.md`. Dossier de Mo : `01 SABIL NOUR\3 mois a venir\FR\Histoire_long_video_vendredi\<ID>\` (MP4 + miniature 1280×720 + `Titre et description.txt`). Relecture par une personne de confiance avant publication ; rien n'est publié.
- 25/12/2026 : moteur vidéo longue amélioré : reconnaissance des mots segment par segment (`asr_seg.mjs`) puis calage de chaque ponctuation sur un vrai silence ; plans écrits en une ligne (`PLAN` + `FOC` dans `cfg.py`) ; carte Coran arabe + Hamidullah sans aucun son (`QURAN`) ; source du hadith affichée pendant le récit (`SRC`) ; jamais deux sous-titres à la fois ; coupe franche entre deux plans de la même image ; rendu par tronçons de 15 s avec reprise (`rend.py`). Aucun personnage à l'écran quand le Prophète ﷺ parle ou agit.
- 25/12/2026 : à savoir : VID-10 dure 5 min 54 (gardée entière, au-delà des 4–5 min habituelles) ; VID-15 affiche le verset 4:41 en silence, faute de MP3 de la récitation (corrigé le même jour, voir plus bas).
- 25/12/2026 : **15 récitations REC-12 à REC-26 validées par Mo**, avec alternance des récitateurs (jamais deux fois le même de suite, Alafasy le plus présent) : 12 Al-Fâtiha 1:1-7 (Ash-Shâtirî) · 13 Ad-Duhâ 93:1-5 (Al-Yamani) · 14 Al-Baqarah 2:255 (Alafasy) · 15 Al-Falaq 113 (Ash-Shâtirî) · 16 An-Nâs 114 (Al-Yamani) · 17 Al-Fajr 89:27-30 (Alafasy) · 18 Az-Zalzala 99:6-8 (Al-Yamani) · 19 Ibrâhîm 14:7 (Alafasy) · 20 Qâf 50:16 (Ash-Shâtirî) · 21 Âl 'Imrân 3:185 (Alafasy) · 22 Fussilat 41:30 (Ash-Shâtirî) · 23 Al-Hujurât 49:13 (Alafasy) · 24 Al-Infitâr 82:6-8 (Al-Yamani) · 25 Al-Hachr 59:22 (Ash-Shâtirî) · 26 At-Tawba 9:51 (Alafasy). Sources audio : everyayah.com (dossiers `Alafasy_128kbps`, `Abu_Bakr_Ash-Shaatree_128kbps`, fichiers SSSVVV.mp3) et `https://cdn.mp3quran.net/audio/wadee-yamani/r1/` (sourates entières). Domaines à autoriser par Mo dans Réglages > Capacités. À récupérer aussi : 4:41 pour VID-15.
- 25/12/2026 : **REC-12 à REC-26 montés** avec le moteur unique `moteur/recitation-commun/` (remplace les copies par sourate). Audios : everyayah.com (Alafasy, Ash-Shâtirî) et cdn.mp3quran.net (Al-Yamani), domaines autorisés par Mo.
- 25/12/2026 : **VID-15 corrigée** : le verset 4:41, muet dans la 1re version, est récité par Mishary Alafasy (`audio/recitations/VID-15-ibn-masud.mp3`) ; carte allongée de 7 s, crédit du récitateur sous l'arche, chapitre « Ce qui reste » à 02:19. Durée 165,3 s.
- 25/12/2026 : **5 vidéos du vendredi VID-19 à VID-23 montées (FR)** avec `moteur/video-longue-commun/` : scripts validés par Mo, voix Sébastien (1 prise chacune, flow ElevenLabs « Videos du vendredi VID-19 a VID-23 »), 71 images ChatGPT fournies par Mo. Même rangement que VID-09 à VID-18. VID-23 (Hâtib) est le sujet le plus délicat : à faire relire en premier. Relecture par une personne de confiance avant publication ; rien n'est publié.
- 25/12/2026 : moteur vidéo longue : carte Coran avec texte réduit pour les longs versets, durée d'attente réglable (`gap` dans `QURAN`), et `decoupe_objet.py` pour détourer l'image objet (fond crème, trous intérieurs). Ne pas mettre un chapitre sur la ligne du titre (les deux cartes se superposent).
- 25/12/2026 : **décision de Mo — une publication par jour, tous les jours**, avec les 75 vidéos (60 reels + 15 vidéos du vendredi). Remplace le cycle de 14 jours pour ce lot. Le vendredi reste réservé à la vidéo longue (9h) ; reels 18h30, récitations 20h (Dakar) ; jamais deux fois le même format de suite. Calendrier : `docs/PLANNING_YOUTUBE.csv` (d'abord `catalogue/calendrier_2026-12-25.csv`, remplacé) (**départ vendredi 25/12/2026, décision de Mo**, dates modifiées le même jour pour le Ramadan, voir §5).
- 25/12/2026 : **méthode des récitations mise à jour à la demande de Mo** (§8) : Claude récupère l'audio, découpe, monte et range tout seul ; Mo n'envoie plus d'audio.
- 25/12/2026 : **heure de publication unique : 18h (Dakar) tous les jours, tous formats**, vendredi compris (choix confié à Claude par Mo ; YouTube n'a pas encore assez de données d'audience). Remplace les heures de §5 pour ce lot. À revoir quand « Quand vos spectateurs sont-ils sur YouTube ? » affichera des données. France : +1 h en hiver, +2 h en été.
- 25/12/2026 : **mise en ligne YouTube** : Claude peut piloter YouTube Studio dans le Chrome de Mo (titres, descriptions, dates), mais ne peut pas envoyer les MP4 (limite d'envoi 3,8 Mo) : Mo les sélectionne lui-même. Toujours vérifier que la chaîne active est **Sabil Nour** : le même Chrome contient aussi PMI Sénégal et Ohlefoot ENG.
- 25/12/2026 : **récitations ajoutées aux 5 vidéos du vendredi dont le verset était muet** (demande de Mo) : VID-09 (9:40), VID-10 (9:118), VID-18 (3:169), VID-19 (3:64), VID-20 (2:156), récitateur Mishary Alafasy, audios everyayah.com rangés dans `audio/recitations/<ID>.mp3`. Avec VID-15, toutes les cartes Coran de VID-09 à VID-23 sont récitées. Coupe seulement au début d'un mot ; le texte affiché correspond exactement à ce qui est récité.
- 25/12/2026 : moteur vidéo longue : dans `QURAN`, `audio` (récitation, posée seule 0,9 s après la carte par `mix.sh`), `rec` (nom du récitateur sous l'arche) et `parts` (verset long affiché en plusieurs parties calées sur la récitation). Durée de carte = récitation + 1,9 s.
- 25/12/2026 : Mo prévoit un nouveau lot chaque vendredi, pour programmer au moins 6 mois. Mélange conseillé par Claude : 60 reels + 10 vidéos longues par lot (70 jours) ; le lot 2 n'a besoin que de 5 vidéos longues, 5 restent en réserve. Plan Ramadan et sixième format « Récits 3D » ajoutés au §5.
- 25/12/2026 : **lot Ramadan, 14 récitations REC-27 à REC-40** : passages validés par Mo, montés avec `moteur/recitation-commun/cfg_ramadan_27_40.py`. Idée de Mo : partir des thèmes de ces versets pour écrire aussi des rappels (exemple : « Tu lis le Coran… mais le médites-tu ? »).
- 25/12/2026 : **lot Ramadan HAD-26 à HAD-39** : 14 sujets validés par Mo (voir `docs/RAMADAN_2027.md`), hadiths vérifiés sur sunnah.com, scripts dans `scripts/fr/`, prompts d'images dans `scripts/fr/Prompts images HAD-26 a HAD-39.docx` (73 images). Voix générées sur ordre de Mo (Sébastien, Eleven v3, 1 prise chacune, 2 417 crédits avec la remise MCP, flow ElevenLabs « Reels hadith Ramadan HAD-26 a HAD-39 »). En attente : MP3 joints par Mo, puis images, puis montage comme HAD-11 à HAD-25.
- 25/12/2026 : **lot Ramadan, 14 Rappels RAP-21 à RAP-34** montés avec `moteur/rappel-commun/` (scripts et voix validés par Mo, 2 257 crédits, 10 images nouvelles de Mo + objets de la banque, ajoutées pour varier : ne pas répéter le même objet d'un rappel à l'autre). Arabe copié de sunnah.com. Une citation longue se coupe en **deux cartes** (jamais 4 lignes d'arabe + 6 lignes de français : le français devient trop petit). **Défaut de voix à vérifier à chaque lot** : ElevenLabs dit parfois la formule deux fois (« alayhi salam » puis « que la paix et le salut… ») ; retirée au montage sur RAP-26 et RAP-30, sans nouvelle génération (le MP3 d'origine reste dans `voix/fr/`).
- 25/12/2026 : **lot Ramadan 2027, reels compagnons COMP-22 à COMP-30** : sujets vérifiés contre le catalogue et les « Sujets retenus » (`docs/RAMADAN_2027.md`) ; COMP-23 et COMP-28 remplacés (doublons avec HAD-29 et HAD-36) par 'Abdullâh ibn 'Amr (Bukhârî 5052) et Juwayriya (Muslim 2726a) ; COMP-24/25 gardés malgré VID-28 (décision de Mo). Voix Sébastien, 1 prise chacune (11 générations au total, dont les 2 anciennes voix non utilisées : 2 771 crédits). 27 images ChatGPT détourées. Montage `apparition-commun`, 34 à 50 s (fond vocal et Abonne-toi compris), −14 LUFS. Pas de texte coranique affiché pour 2:187 (seulement la référence). Rangement chez Mo : `Ramadan 2027\1 Preparation Ramadan` (COMP-22, 23), `2 Pendant le Ramadan` (24 à 28), `3 Apres le Ramadan` (29, 30).
- 25/12/2026 : **HAD-26 à HAD-39 montés** (Ramadan 2027) avec `hadith-cinema-commun`, 71 images ChatGPT. Dômes verts anachroniques retirés par recadrage (`*_crop.png`, 11 images). Plan sans personnage sur les paroles du Prophète ﷺ. Arabe des cartes finales copié de sunnah.com (HAD-36 : la carte garde « كَرِيمٌ » comme sunnah.com, la voix ne le dit pas). Durées 29 à 43 s (voix 19 à 33 s), −14 LUFS. Livrés (copies ≤ 23 Mo) dans `Ramadan 2027\1/2/3`, un sous-dossier par ID. Whisper : modèle du paquet npm `sts-whisper-small`.
- 25/12/2026 : **lot Ramadan 2027, vidéos du vendredi VID-24 à VID-27 + VID-29 montées (FR)** avec `moteur/video-longue-commun/` : scripts et voix demandés par Mo (Sébastien, 1 prise chacune, 5 344 crédits), 62 images ChatGPT, versets récités par Mishary Alafasy (deux récitations dans VID-25). VID-28 abandonné. VID-25 (compilation du Coran) à faire relire en premier. Images recadrées avant montage (`*_crop.png`) : homme debout face à une assemblée, foule proche, mihrab et lampe en verre anachroniques. Date de VID-29 à fixer par Mo. Rien n'est publié.
