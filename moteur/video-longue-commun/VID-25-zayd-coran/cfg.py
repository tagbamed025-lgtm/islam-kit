ID = 'VID-25-zayd-coran'
TITLE_TXT = "On lui a confié une mission plus lourde qu'une montagne – Zayd ibn Thâbit"
H = {'TAG': '25', 'NAME': 'ZAYD IBN THÂBIT', 'NSIZE': 215, 'AR': 'زَيْدُ بْنُ ثَابِتٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V11', 'SOURCES': 'Sahîh al-Bukhârî · 4986 et 4987<br>Jâmi\' at-Tirmidhî · 2715<br>Coran · 9:128 et 15:9 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V05', 'PH': '50% 50%', 'PV': '60% 50%', 'L1': 'PLUS LOURD…', 'L2': "QU'UNE MONTAGNE"}
# ---- plans ----
CHAP_AFTER = {6: 'I', 15: 'II', 22: 'III', 29: 'IV'}
NAMES = {'I': 'YAMÂMA', 'II': 'LA MISSION', 'III': 'LA RECHERCHE', 'IV': 'LES COPIES'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Zayd', 'end': 'Thâbit'}
EXTRA = [(2, None, 2.2)]
QURAN = [{'line': 27, 'dur': 25.06, 'gap': 2.6, 'ref': 'CORAN · AT-TAWBA · 9:128', 'ar': 'لَقَدۡ جَآءَكُمۡ رَسُولٞ مِّنۡ أَنفُسِكُمۡ عَزِيزٌ عَلَيۡهِ مَا عَنِتُّمۡ حَرِيصٌ عَلَيۡكُم بِٱلۡمُؤۡمِنِينَ رَءُوفٞ رَّحِيمٞ', 'fr': '« Certes, un Messager pris parmi vous, est venu à vous, auquel pèsent lourd les difficultés que vous subissez, qui est plein de sollicitude pour vous, qui est compatissant et miséricordieux envers les croyants. »', 'rec': 'Mishary Alafasy', 'audio': 'audio/recit1.wav'}, {'line': 33, 'dur': 10.89, 'gap': 2.6, 'ref': 'CORAN · AL-HIJR · 15:9', 'ar': 'إِنَّا نَحۡنُ نَزَّلۡنَا ٱلذِّكۡرَ وَإِنَّا لَهُۥ لَحَٰفِظُونَ', 'fr': "« En vérité c'est Nous qui avons fait descendre le Coran, et c'est Nous qui en sommes gardien. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit2.wav'}]
AFTER_QURAN = [('V10', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5}), ('V05', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(4, 5, "JÂMI' AT-TIRMIDHÎ · 2715"), (6, 29, 'SAHÎH AL-BUKHÂRÎ · 4986'), (30, 32, 'SAHÎH AL-BUKHÂRÎ · 4987')]
KEY = set('livre seul montagne lourd jeune écriture demi-mois révélation yamâma récitateurs tués perde rassembler bien cœur zayd intelligent confiance rassemble-le question réponse chercher palmier pierres mémoire at-tawba homme mots terminé feuilles hafsa copies région coran ramadan peur'.split())
BAND = {0: 'Un', 1: 'cela', 11: "qu'une", 14: "c'est", 18: 'cherche', 21: "c'est", 25: 'de', 31: 'il*2', 36: 'ceux'}
OBJ_W = 480
FOC = {'V01': {'f': (0.42, 0.5), 'l': (0.6, 0.2)}, 'V02': {'f': (0.45, 0.6), 'l': (0.55, 0.2)}, 'V03': {'f': (0.55, 0.55), 'l': (0.3, 0.15)}, 'V04': {'f': (0.5, 0.5), 'l': (0.85, 0.15)}, 'V05': {'f': (0.5, 0.6), 'l': (0.85, 0.2)}, 'V06': {'f': (0.5, 0.45), 'l': (0.2, 0.15)}, 'V07': {'f': (0.52, 0.45), 'l': (0.95, 0.4)}, 'V08': {'f': (0.5, 0.6), 'l': (0.75, 0.15)}, 'V09': {'f': (0.4, 0.5), 'l': (0.2, 0.15)}, 'V10': {'f': (0.5, 0.6), 'l': (0.8, 0.15)}, 'V11': {'f': (0.4, 0.55), 'l': (0.75, 0.12)}, 'V12': {'f': (0.6, 0.5), 'l': (0.23, 0.28)}, 'V13': {'f': (0.6, 0.7), 'l': (0.6, 0.2)}, 'V14': {'f': (0.6, 0.4), 'l': (0.6, 0.15)}, 'V15': {'f': (0.74, 0.5), 'l': (0.15, 0.27)}}
PLAN = '''
0 V11 v=0
0 Un V10 v=0
1 V06 v=0
1 cela V06 v=1
1+ V02 dark=.5
2+ V01 v=0
3 V01 v=1
4 V02 v=0
4 d'apprendre V02 v=1
4 pour V12 v=0
5 V03 v=0
6 V02 v=3
6 écrivent V03 v=1
6 Prophète V02 v=4
7 V15 v=0 dark=.2
7 Abû V15 v=1
8 V13 v=0
8 beaucoup V13 v=1 desat=.3
9 V14 v=0
9 Quand V04 v=0
10 V04 v=1
10 'Umar V04 v=2
11 V08 v=0
11 meurent V13 v=2
11 et V05 v=0
12 V10 v=1
13 V04 v=3
13 comment V04 v=4
13 Messager V02 v=5
14 V04 v=5
14 c'est V15 v=2
15 V04 v=0
15 ouvre V04 at=.85,.3 bloom=cœur
16 V04 v=1
17 V01 v=3
17 Nous V01 v=4
17 Et*2 V03 v=3
17 messager V02 v=0
18 V05 v=1
18 et V10 v=2
19 V06 v=2
19 déplacer V06 v=1 bloom=montagne
19 cela V06 v=5
20 V01 v=5
20 comment V04 v=2
20 messager V02 v=1
21 V04 v=3
22 V04 at=.85,.3 bloom=cœur
23 V01 v=2
24 V05 v=0
24 pierres V09 v=0
25 V08 v=1
26 V07 v=0
26 Ces V07 v=5
26 auprès V08 v=2
26 Abû V08 v=3
27 V07 v=0
28 V10 v=0
28 Les V10 v=3
29 V11 v=0
29 Puis V11 v=1
29 Puis*2 V11 v=2
30 V15 v=3
30 pour V07 v=0
31 V03 v=2
31 y V01 v=1
32 V12 v=1
32 copies V12 v=2
33 V11 v=3
34 OBJ anim=slide
34 pierres V09 v=2
34 feuilles V10 v=1
34 Et V08 v=0
35 V11 v=5
35 quand V11 v=1 bloom=coran
36 V07 v=5
36 eu V05 v=5
'''
