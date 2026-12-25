ID = 'VID-16-uthman'
TITLE_TXT = "Une seule eau douce à Médine… il l'a achetée pour tout le monde – 'Uthmân ibn 'Affân"
H = {'TAG': '16', 'NAME': "'UTHMÂN IBN 'AFFÂN", 'NSIZE': 193, 'AR': 'عُثْمَانُ بْنُ عَفَّانَ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V14', 'SOURCES': 'Jâmi\' at-Tirmidhî · 3703 <span style="color:var(--gold)">(hasan)</span><br>Sahîh al-Bukhârî · 2778'}
TH = {'IMG': 'V03', 'PH': '55% 50%', 'PV': '56% 50%', 'L1': 'UN SEUL PUITS…', 'L2': 'POUR TOUT LE MONDE'}
# ---- plans ----
CHAP_AFTER = {7: 'I', 12: 'II', 17: 'III', 20: 'IV'}
NAMES = {'I': 'LA MOSQUÉE', 'II': "L'ARMÉE", 'III': 'LE MONT THABÎR', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Uthmân', 'end': 'Affân'}
EXTRA = [(6, None, 1.0), (2, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(3, 12, "JÂMI' AT-TIRMIDHÎ · 3703"), (13, 17, 'SAHÎH AL-BUKHÂRÎ · 2778'), (18, 20, "JÂMI' AT-TIRMIDHÎ · 3703")]
KEY = set("puits question monde rûma paradis seau garder argent puiser étroite terrain mosquée s'agrandit tabûk difficulté troisième biens trembler tombent calme-toi prophète véridique martyrs armée besoin donné".split())
BAND = {1: 'pour', 5: 'ne', 7: 'chacun', 11: "c'est", 14: "l'armée", 17: 'de', 20: 'calme-toi', 23: "'Uthmân", 24: 'mieux'}
OBJ_W = 480
FOC = {'V01': {'f': (0.72, 0.5), 'l': (0.75, 0.15)}, 'V02': {'f': (0.3, 0.65), 'l': (0.6, 0.25)}, 'V03': {'f': (0.62, 0.5), 'l': (0.75, 0.15)}, 'V04': {'f': (0.55, 0.5), 'l': (0.6, 0.1)}, 'V05': {'f': (0.4, 0.5), 'l': (0.6, 0.2)}, 'V06': {'f': (0.4, 0.45), 'l': (0.6, 0.3)}, 'V07': {'f': (0.4, 0.6), 'l': (0.15, 0.15)}, 'V08': {'f': (0.7, 0.5), 'l': (0.2, 0.1)}, 'V09': {'f': (0.55, 0.5), 'l': (0.3, 0.1)}, 'V10': {'f': (0.3, 0.5), 'l': (0.83, 0.23)}, 'V11': {'f': (0.4, 0.55), 'l': (0.83, 0.16)}, 'V12': {'f': (0.6, 0.5), 'l': (0.2, 0.1)}, 'V13': {'f': (0.7, 0.5), 'l': (0.5, 0.2)}, 'V14': {'f': (0.72, 0.5), 'l': (0.48, 0.32)}}
PLAN = '''
0 V02
0 Un*2 V01 v=0
0 Et V02 v=1
1 V03 v=0
1 pour V05 v=0
1+ V14 dark=.5
2+ V02 v=5
3 il V02 at=.3,.65
3 puits V01 v=1 bloom=rûma
4 V01 v=2
4 mettra V06 v=0
4 mieux V14 v=0 bloom=paradis
5 V06 v=1
5 Cela V03 v=1
5 ne V05 v=1
6 V04 v=0
7 V05 v=2
7 puiser V13 v=0
7+ V07 v=0
8 La V07 v=1
9 V08 v=0
10 V08 v=1
10 l'ajoutera V08 v=2
10 mieux V14 v=1 bloom=paradis
11 V04 v=1
12 V09 v=0
12+ V10 v=0
14 V10 v=1 desat=.2
15 V11 at=.83,.2
15 aura V14 v=2 bloom=paradis
16 V04 v=2
17 V11 v=0
17 de V11 v=1
17+ V12 at=.25,.4
18 Avec V12 at=.3,.3
19 V12 v=0 shake=trembler
19 Des V12 v=1 shake=tombent
20 V12 v=2
20 calme-toi V12 at=.25,.3
20 un*1 V12 at=.2,.15 bloom=martyrs
21 OBJ anim=drop y=420
21 Une V09 v=1
21 armée V10 v=5
22 V02 v=2
23 V13 v=1
24 V13 v=5
24 mieux V14 v=5 bloom=paradis
'''
