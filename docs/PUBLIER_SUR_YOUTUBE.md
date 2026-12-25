# Programmer les 75 vidéos Sabil Nour sur YouTube

Consignes de Mo pour Claude Code (session locale sur l'ordinateur de Mo). Réponds en français, avec des mots simples.

## But
Importer sur YouTube les 75 vidéos de ce dossier, remplir tous les champs et programmer chaque vidéo à sa date. Le planning complet est dans `PLANNING_YOUTUBE.csv` (séparateur `;`), une ligne par vidéo, dans l'ordre de publication.

## Chaîne : à vérifier à CHAQUE session
- La seule chaîne autorisée est **Sabil Nour** (@SabilNour0u), identifiant `UCC-oaBCVoMaxOHJn1VxowmQ`.
- Adresse directe : https://studio.youtube.com/channel/UCC-oaBCVoMaxOHJn1VxowmQ
- Le même Chrome contient aussi **PMI Sénégal** et **Ohlefoot ENG**. Ne rien importer ni modifier sur ces chaînes. Avant chaque import, vérifier que le nom affiché à gauche est « Sabil Nour ». Sinon : photo de profil > Changer de compte > Sabil Nour.
- Si une connexion est demandée, c'est Mo qui tape son mot de passe.

## Fichiers
Chaque vidéo a son sous-dossier (colonne `Dossier`, à partir du dossier où se trouve ce fichier). Il contient 3 fichiers :
- un seul `.mp4` : la vidéo ;
- `Miniature_<ID>.png` ;
- `Titre et description.txt` : le titre sous TITRE, la description sous DESCRIPTION.
Ne pas modifier, renommer, déplacer ni supprimer ces fichiers.

## Réglages pour chaque vidéo
1. **Titre** : colonne `Titre YouTube` (le même que dans le fichier texte). Ne pas laisser le nom du fichier.
2. **Description** : tout le texte sous DESCRIPTION, sans rien changer (sources et chapitres compris).
3. **Miniature** : `Miniature_<ID>.png` pour les vidéos longues. Pour les Shorts, seulement si YouTube le propose ; sinon passer et le noter. Si le fichier est refusé parce qu'il est trop lourd, faire une copie JPG plus légère dans un dossier temporaire.
4. **Audience** : « Non, ce contenu n'est pas conçu pour les enfants ».
5. **Plus d'options** : tags = colonne `Tags` ; langue de la vidéo = français ; catégorie = Éducation.
6. **Contenu modifié ou généré par IA** : demander à Mo sa réponse à la première vidéo qui pose la question, puis garder la même pour les vidéos du même format.
7. **Monétisation, promotions, commentaires, autres réglages** : ne rien changer.
8. **Visibilité** : **Programmer** à la date et à l'heure du planning (heure de Dakar = GMT). Jamais « Publique » tout de suite.

## Ordre de travail
1. Ouvrir la chaîne et regarder ce qui existe déjà (Vidéos et Shorts, programmées et brouillons comprises) pour ne jamais importer deux fois la même vidéo.
2. **Faire d'abord la vidéo n° 1 seule**, la montrer à Mo et attendre son accord.
3. Continuer ensuite dans l'ordre du planning, par petits lots.
4. Après chaque vidéo : vérifier dans YouTube Studio le titre, la date et l'heure, puis écrire dans le CSV `PROGRAMMÉE` et le lien. Ainsi, une session coupée reprend au bon endroit.
5. Si YouTube affiche une limite d'envoi quotidienne, s'arrêter, dire où on en est et reprendre le lendemain.
6. **Les dates ont changé le 25/12/2026** : à partir du 15 janvier, 50 vidéos ont été déplacées pour laisser la place au Ramadan. `PLANNING_YOUTUBE.csv` fait foi. Si une vidéo est déjà programmée sur YouTube, comparer sa date avec le CSV et la corriger si elle est différente. Ne rien mettre sur les dates absentes du CSV : elles sont gardées pour les vidéos du Ramadan.
7. Si une date est déjà passée, demander à Mo au lieu de choisir.

## À signaler à Mo, sans décider à sa place
- Réclamation de droits d'auteur (possible sur les récitations du Coran, à cause des récitateurs) : noter la vidéo et le message exact. Ne pas contester.
- Avertissement, restriction, vérification de compte ou captcha.
- Fichier, miniature ou texte manquant : ne rien inventer.

## À la fin de chaque session
Donner à Mo : le nombre de vidéos programmées, la prochaine à faire et les problèmes rencontrés.
