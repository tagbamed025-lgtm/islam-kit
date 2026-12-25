ID = 'VID-23-hatib'
TITLE_TXT = "Une lettre secrète cachée dans une tresse… écrite par un compagnon – Hâtib ibn Abî Balta'a"
H = {'TAG': '23', 'NAME': "HÂTIB IBN ABÎ BALTA'A", 'NSIZE': 166, 'AR': 'حَاطِبُ بْنُ أَبِي بَلْتَعَةَ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V12', 'SOURCES': 'Sahîh al-Bukhârî · 4274 <span style="color:var(--gold)">(récit de \'Alî)</span>'}
TH = {'IMG': 'V04', 'PH': '55% 50%', 'PV': '55% 50%', 'L1': 'UNE LETTRE SECRÈTE…', 'L2': 'ÉCRITE PAR UN COMPAGNON'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 11: 'II', 20: 'III', 26: 'IV'}
NAMES = {'I': 'LA MISSION', 'II': 'LA LETTRE', 'III': 'BADR', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Hâtib', 'end': "Balta'a"}
EXTRA = [(15, None, 1.2), (3, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 25, 'SAHÎH AL-BUKHÂRÎ · 4274')]
KEY = set("lettre poursuite compagnon 'alî galop femme sors insistent tresse ennemis prophète question juger personne service religion vérité l'hypocrisie mort badr pardonné révélé faute nommée écouté effacer oublié… oublié bien".split())
BAND = {2: 'est', 8: 'sors', 15: "qu'est-ce", 17: 'je', 20: 'il', 22: 'il', 26: 'a', 29: 'ce'}
OBJ_W = 820
FOC = {'V01': {'f': (0.65, 0.6), 'l': (0.79, 0.32)}, 'V02': {'f': (0.35, 0.45), 'l': (0.88, 0.25)}, 'V03': {'f': (0.5, 0.5), 'l': (0.2, 0.1)}, 'V04': {'f': (0.5, 0.6), 'l': (0.6, 0.1)}, 'V05': {'f': (0.4, 0.5), 'l': (0.85, 0.1)}, 'V06': {'f': (0.55, 0.5), 'l': (0.7, 0.15)}, 'V07': {'f': (0.45, 0.5), 'l': (0.83, 0.47), 'fl': (0.83, 0.47)}, 'V08': {'f': (0.3, 0.45), 'l': (0.89, 0.08), 'fl': (0.25, 0.45)}, 'V09': {'f': (0.7, 0.6), 'l': (0.55, 0.2)}, 'V10': {'f': (0.5, 0.55), 'l': (0.7, 0.15)}, 'V11': {'f': (0.55, 0.4), 'l': (0.7, 0.2)}, 'V12': {'f': (0.35, 0.6), 'l': (0.78, 0.28)}, 'V13': {'f': (0.62, 0.72), 'l': (0.75, 0.2)}}
PLAN = '''
0 V01 v=0
0 Dans V04 v=0
1 V02 v=0
2 V07 v=0
2 est V07 v=1
2+ V04 dark=.5
3+ V03 v=5
4 V10 v=0
5 V13 v=1
5 avec V05 v=0
6 V03 v=0
6 Vous V01 v=1
6 Elle V04 v=1
6 Prenez V05 v=1
7 V02 v=1
7 Et V03 v=1
7 ils*2 V01 v=2
8 V05 v=2
8 sors V04 v=2
9 V01 v=3
10 V05 v=4
10 Alors OBJ anim=rise
11 V06 v=0
11 Prophète V13 v=0
12 V07 v=2
12 Elle V08 v=0
12 encore V08 v=1
13 V04 v=3
14 V13 v=2
14 ne V10 v=1
14 Il V13 v=3 bloom=question
15 V04 v=4
16 V09 v=0
16 ne V09 v=1
17 V09 v=2
17 Les V10 v=2
17 pour V08 v=2
17 Moi V09 v=3 dark=.15
18 V07 v=3
18 pour V08 v=3
19 V09 v=4
20 V13 v=0
20 dit V13 v=5 bloom=vérité
21 V11 v=0
21 Il V11 v=1 dark=.15
22 V13 v=3
22 il V12 v=0 bloom=badr
23 V12 v=1
23 Peut-être V12 v=2
23 faites V03 v=2 bloom=pardonné
24 V10 v=3 bloom=révélé
25 V04 v=5
25 Elle V07 v=4 dark=.15
26 V09 v=5 bloom=écouté
27 OBJ anim=slide
27 toute V07 v=5
28 V13 v=1
28 a V10 v=4
29 V12 v=3
29 ce V12 v=5 bloom=bien
'''
