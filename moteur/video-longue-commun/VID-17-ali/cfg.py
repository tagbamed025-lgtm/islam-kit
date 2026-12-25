ID = 'VID-17-ali'
TITLE_TXT = "Toute la nuit, ils ont espéré l'étendard… il est allé à un homme malade – 'Alî ibn Abî Tâlib"
H = {'TAG': '17', 'NAME': "'ALÎ IBN ABÎ TÂLIB", 'NSIZE': 193, 'AR': 'عَلِيُّ بْنُ أَبِي طَالِبٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V11', 'SOURCES': 'Sahîh al-Bukhârî · 3701'}
TH = {'IMG': 'V10', 'PH': '30% 50%', 'PV': '36% 50%', 'L1': "TOUS L'ESPÉRAIENT…", 'L2': "OÙ EST 'ALÎ ?"}
# ---- plans ----
CHAP_AFTER = {9: 'I', 18: 'II', 24: 'III'}
NAMES = {'I': 'LE MATIN', 'II': 'LA LEÇON', 'III': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Alî', 'end': 'Tâlib'}
EXTRA = [(3, None, 2.2), (6, None, 1.0), (17, None, 1.0)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 24, 'SAHÎH AL-BUKHÂRÎ · 3701')]
KEY = set("l'étendard nuit malade demain victoire nom donné espère yeux chercher arrive guérit mal combattre calme presser l'islam allah homme roux précieux leçon guidé… guidé richesses".split())
BAND = {0: 'recevra', 2: 'est', 7: 'à', 11: 'chacun', 12: 'où', 17: 'Comme', 21: 'Avance', 23: 'un', 27: 'vaut'}
OBJ_W = 54
FOC = {'V01': {'f': (0.27, 0.5), 'l': (0.77, 0.1), 'fl': (0.53, 0.68)}, 'V02': {'f': (0.6, 0.6), 'l': (0.85, 0.1)}, 'V03': {'f': (0.5, 0.5), 'l': (0.6, 0.55), 'fl': (0.62, 0.57)}, 'V04': {'f': (0.7, 0.5), 'l': (0.65, 0.2), 'fl': (0.67, 0.58)}, 'V05': {'f': (0.4, 0.4), 'l': (0.31, 0.25)}, 'V06': {'f': (0.5, 0.5), 'l': (0.66, 0.17)}, 'V07': {'f': (0.7, 0.65), 'l': (0.75, 0.3)}, 'V08': {'f': (0.55, 0.5), 'l': (0.6, 0.2)}, 'V09': {'f': (0.4, 0.45), 'l': (0.52, 0.2)}, 'V10': {'f': (0.33, 0.4), 'l': (0.62, 0.45)}, 'V11': {'f': (0.4, 0.4), 'l': (0.86, 0.18)}, 'V12': {'f': (0.75, 0.4), 'l': (0.4, 0.4)}, 'V13': {'f': (0.33, 0.55), 'l': (0.75, 0.2)}, 'V14': {'f': (0.4, 0.55), 'l': (0.81, 0.42)}}
PLAN = '''
0 V01
1 V02 v=0
1 se V03 v=0
2 V07 v=0 dark=.1
2+ V01 dark=.5
3+ V02 v=1
4 V02 v=5
5 demain V01 v=1
5 par V11 v=0 bloom=victoire
6 V01 v=2
7 V04 v=0
7 à V03 v=1
8 V03 v=2
9 V04 v=1
9+ V05 v=0
10 tous V06 v=0
11 V06 v=1
12 V05 v=1
12 où V09 v=0
13 V07 v=1
14 V07 v=2
15 V08 v=0
16 V09 v=1
16 et*2 V09 v=5 bloom=allah
17 V09 v=2 bloom=guérit
17 Comme V11 at=.86,.25 bloom=mal
18 V11 v=2
18 l'étendard OBJ anim=drop y=400 w=58
18+ V13 v=0
19 dois-je V12 v=1
20 V05 v=2
21 V12 v=0
21 jusqu'à V05 v=3
22 V12 at=.3,.4
22 Et V05 at=.31,.3 bloom=allah
23 V11 v=1
23 qu'Allah V11 v=5 bloom=homme
23 c'est V14 v=0
24 V14 v=1
24 À V14 v=2
24+ V04 v=5
25 tous V01 v=5
26 V10 v=1
27 V13 v=1
27 vaut V14 v=5 bloom=richesses
'''
