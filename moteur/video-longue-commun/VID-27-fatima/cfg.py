ID = 'VID-27-fatima'
TITLE_TXT = 'Il lui a murmuré un secret… elle a pleuré, puis elle a ri – Fâtima'
H = {'TAG': '27', 'NAME': 'FÂTIMA', 'NSIZE': 215, 'AR': 'فَاطِمَةُ', 'RA': 'رَضِيَ اللهُ عَنْهَا', 'END_BG': 'V01', 'SOURCES': 'Sahîh al-Bukhârî · 6285-6286, 4998, 6, 4462, 3093<br>Sunan Abî Dâwud · 5217<br>Coran · 39:30 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V01', 'PH': '55% 50%', 'PV': '60% 50%', 'L1': 'ELLE A PLEURÉ…', 'L2': 'PUIS ELLE A RI'}
# ---- plans ----
CHAP_AFTER = {6: 'I', 16: 'II', 25: 'III', 32: 'IV'}
NAMES = {'I': 'LE SECRET', 'II': 'LA RÉPONSE', 'III': 'LES DEUX RÉVISIONS', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Fâtima', 'end': 'Fâtima'}
EXTRA = [(3, None, 1.0)]
QURAN = [{'line': 28, 'dur': 12.52, 'gap': 2.6, 'ref': 'CORAN · AZ-ZUMAR · 39:30', 'ar': 'إِنَّكَ مَيِّتٞ وَإِنَّهُم مَّيِّتُونَ', 'fr': '« En vérité tu mourras et ils mourront eux aussi. »', 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V07', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(4, 6, 'SUNAN ABÎ DÂWUD · 5217'), (7, 25, 'SAHÎH AL-BUKHÂRÎ · 6285-6286'), (26, 26, 'SAHÎH AL-BUKHÂRÎ · 6'), (29, 30, 'SAHÎH AL-BUKHÂRÎ · 4462'), (31, 31, 'SAHÎH AL-BUKHÂRÎ · 3093')]
KEY = set("l'oreille pleure rit rien ressembler calme place chose démarche père bienvenue fille bas tristesse étonnée confié secret accepte oui coran deux terme patiente prédécesseur pleuré dame croyantes ri ramadan nuit compris peine six gardé fois révisait ramadans".split())
BAND = {2: 'elle', 13: 'et', 15: 'je', 19: 'maintenant', 22: 'je*2', 24: "n'es-tu", 27: 'Il', 30: 'ton', 32: "jusqu'à", 35: 'combien'}
OBJ_W = 820
FOC = {'V01': {'f': (0.6, 0.6), 'l': (0.2, 0.15), 'fl': (0.2, 0.62)}, 'V02': {'f': (0.7, 0.5), 'l': (0.8, 0.3)}, 'V03': {'f': (0.65, 0.5), 'l': (0.68, 0.3)}, 'V04': {'f': (0.58, 0.7), 'l': (0.35, 0.2)}, 'V05': {'f': (0.5, 0.4), 'l': (0.12, 0.25)}, 'V06': {'f': (0.4, 0.55), 'l': (0.4, 0.15)}, 'V07': {'f': (0.6, 0.5), 'l': (0.82, 0.45), 'fl': (0.82, 0.47)}, 'V08': {'f': (0.4, 0.5), 'l': (0.6, 0.15), 'fl': (0.77, 0.45)}, 'V09': {'f': (0.35, 0.6), 'l': (0.85, 0.4)}, 'V10': {'f': (0.5, 0.6), 'l': (0.1, 0.25)}, 'V11': {'f': (0.5, 0.6), 'l': (0.65, 0.2)}, 'V12': {'f': (0.6, 0.65), 'l': (0.8, 0.3), 'fl': (0.19, 0.47)}, 'V13': {'f': (0.7, 0.55), 'l': (0.31, 0.17)}, 'V14': {'f': (0.5, 0.5), 'l': (0.6, 0.2)}}
PLAN = '''
0 V01 v=0
0 Elle V04 v=0
1 V01 v=3
1 Elle V05 v=0 bloom=rit
2 V06 v=0
2 elle V06 v=1
2+ V01 dark=.5
3+ V03 v=0
4 V02 v=0
4 ressembler V03 v=1
4 autant V03 v=2
4 dans V01 v=1
5 V02 v=1
5 il V01 v=2
5 Il*2 V03 v=3
5 et V01 v=4
6 V02 v=2
6 elle*2 V03 v=4
7 V03 v=5
7 Prophète V13 v=0
8 V11 v=0
8 Sa V11 v=1
9 V02 v=3
9 bienvenue V02 v=1
9 Et V01 v=0
10 V01 v=1
10 tout V12 v=0
11 V04 v=1
11 Elle V04 v=2
12 V04 v=3
12 Il*2 V01 v=3
13 V05 v=1 bloom=rit
14 V03 v=1
14 Quand V02 v=5
14 ce V06 v=0
15 V06 v=3
15 dévoiler V06 v=4
16 V13 v=1
17 V09 v=0 dark=.2
18 V13 v=0
18 Cette V12 v=1
19 V06 v=2
20 V01 v=5
21 V08 v=0
21 Et V08 v=1
22 V09 v=1
22 Crains V07 v=0
22 Je*2 V11 v=3
23 V04 v=0 bloom=pleuré
24 V01 v=0
24 n'es-tu V03 v=0
24 dame V03 v=3 bloom=dame
25 V05 v=2 bloom=ri
26 V07 v=1
26 Jibrîl V07 v=2
26 pour V08 v=3
27 V08 v=5
27 Il V13 v=2
28 V08 v=1
29 V09 v=2
29 quelle V10 v=0 dark=.15
30 V10 v=1
30 ton V10 v=2 bloom=peine
31 V13 v=3
32 OBJ anim=slide
32 jusqu'à V06 v=5
33 V08 v=0
33 Une V08 v=2
34 V07 v=3
35 V11 v=2
35 combien V11 v=5
'''
