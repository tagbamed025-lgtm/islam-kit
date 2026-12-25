ID = 'VID-22-salama-akwa'
TITLE_TXT = "Seul, à pied, il poursuit une troupe de cavaliers – Salama ibn al-Akwa'"
H = {'TAG': '22', 'NAME': "SALAMA IBN AL-AKWA'", 'NSIZE': 183, 'AR': 'سَلَمَةُ بْنُ الْأَكْوَعِ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V13', 'SOURCES': 'Sahîh Muslim · 1807 <span style="color:var(--gold)">(récit de Salama lui-même)</span>'}
TH = {'IMG': 'V04', 'PH': '40% 50%', 'PV': '32% 50%', 'L1': 'SEUL, À PIED…', 'L2': 'CONTRE DES CAVALIERS'}
# ---- plans ----
CHAP_AFTER = {6: 'I', 17: 'II', 21: 'III', 28: 'IV'}
NAMES = {'I': 'LA POURSUITE', 'II': 'LE RENFORT', 'III': 'LA SOURCE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Salama', 'end': 'al-Akwa'}
EXTRA = [(2, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(3, 28, 'SAHÎH MUSLIM · 1807')]
KEY = set("cheval armés troupeau seul court serment arbre premiers encore trois pillards berger chameaux l'alerte colline secours pied flèches étroit pierres libres manteaux lances cavaliers bride allah paradis feu martyre martyr source soif goutte cent rit honoré cavalier salama parole".split())
BAND = {1: 'Et', 6: 'trois', 10: 'Seul', 14: 'Libres', 15: 'il', 20: 'ne', 23: 'sans', 27: 'oui', 28: 'notre*2', 30: 'trois'}
OBJ_W = 1250
FOC = {'V01': {'f': (0.4, 0.5), 'l': (0.79, 0.12)}, 'V02': {'f': (0.65, 0.4), 'l': (0.2, 0.3)}, 'V03': {'f': (0.3, 0.5), 'l': (0.65, 0.13)}, 'V04': {'f': (0.3, 0.45), 'l': (0.75, 0.1)}, 'V05': {'f': (0.5, 0.4), 'l': (0.85, 0.15)}, 'V06': {'f': (0.6, 0.5), 'l': (0.45, 0.15)}, 'V07': {'f': (0.7, 0.5), 'l': (0.2, 0.25)}, 'V08': {'f': (0.35, 0.6), 'l': (0.5, 0.2)}, 'V09': {'f': (0.4, 0.55), 'l': (0.8, 0.2)}, 'V10': {'f': (0.68, 0.4), 'l': (0.5, 0.2)}, 'V11': {'f': (0.6, 0.5), 'l': (0.6, 0.15)}, 'V12': {'f': (0.45, 0.6), 'l': (0.79, 0.26)}, 'V13': {'f': (0.35, 0.55), 'l': (0.73, 0.05), 'fl': (0.33, 0.5)}, 'V14': {'f': (0.5, 0.5), 'l': (0.3, 0.2)}}
PLAN = '''
0 V01 v=0
0 Ils*2 V01 v=1
0 Et V07 v=0
1 V04 v=0
1 Et V14 v=0
1+ V04 dark=.5
2+ V12 v=0
3 V03 v=3
3 les V02 v=0
3 sous V02 v=1 bloom=arbre
4 V02 v=4
5 V02 v=5
5 prête V02 v=2
5 Il V03 v=1
5 Le*2 V02 v=3
6 V02 v=0
6 Ce V03 v=2
7 V07 v=1
7 des V01 v=2 shake=attaquent
7 Ils V08 v=0 dark=.2
7 et V01 v=3
7 les V07 v=4
8 V03 v=3
8 Il V10 v=0
9 V03 v=0
9 Il*2 V03 at=.7,.5
9 et V03 v=4 shake=crie
10 V04 v=1
10 Seul V14 v=1
11 V04 v=3
11 Il*2 V05 v=0
12 V01 at=.78,.5
12 il V02 at=.7,.55
12 et V05 v=1
13 V06 v=0
13 et V06 v=1 shake=rouler
14 V04 v=2
14 jusqu'à V07 v=2
14 Libres V07 v=3 bloom=libres
15 V14 v=2
16 V01 v=4
16 les V08 v=1
16 Plus*2 V08 at=.35,.55
16 trente*2 V08 at=.6,.7
17 V09 v=0
17 pour V09 v=1
18 V10 v=1
18 Le V10 v=2
19 V11 v=0
19 attends V11 v=1
20 V10 v=3
20 si V11 v=2
20 et*2 V02 v=3 bloom=paradis
20 et*3 V06 v=2 dark=.2
20 ne V11 v=3
21 V11 v=5
21 Et V10 v=4 desat=.3
22 V14 v=3
22 Avant V12 v=0
22 Ils V12 v=1
23 V04 v=0
23 Et V01 v=5
23 sans V12 v=2
24 V12 v=3
24 Le*2 V13 v=0
24 avec V13 v=1
25 V13 v=2
25 pour V01 v=0
26 V13 v=3
27 V03 v=1
28 V07 v=0
28 notre V10 v=0
28 Et*2 V04 v=1
28 c'est*2 V14 v=1
29 V14 v=2
29 Il*2 OBJ anim=slide
30 V02 v=0
30 trois V02 v=1 bloom=trois
'''
