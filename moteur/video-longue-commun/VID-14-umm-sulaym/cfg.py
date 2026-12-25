ID = 'VID-14-umm-sulaym'
TITLE_TXT = "Pour dot, elle n'a demandé qu'une chose… – Umm Sulaym"
H = {'TAG': '14', 'NAME': 'UMM SULAYM', 'NSIZE': 215, 'AR': 'أُمُّ سُلَيْمٍ', 'RA': 'رَضِيَ اللهُ عَنْهَا', 'END_BG': 'V14', 'SOURCES': 'Sunan an-Nasâ\'î · 3341 <span style="color:var(--gold)">(hasan)</span><br>Sahîh al-Bukhârî · 5470'}
TH = {'IMG': 'V01', 'PH': '35% 50%', 'PV': '42% 50%', 'L1': 'SA DOT ?', 'L2': "L'ISLAM"}
# ---- plans ----
CHAP_AFTER = {9: 'I', 18: 'II', 25: 'III'}
NAMES = {'I': "L'ÉPREUVE", 'II': "L'ENFANT", 'III': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Umm', 'end': 'Sulaym'}
EXTRA = [(3, None, 2.2), (12, 'absent…', 1.4), (12, None, 2.0), (14, None, 1.4)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 8, "SUNAN AN-NASÂ'Î · 3341"), (9, 9, "SUNAN AN-NASÂ'Î · 3341"), (10, 25, 'SAHÎH AL-BUKHÂRÎ · 5470')]
KEY = set("mariage or argent chose patience refuse musulman musulmane l'islam dot noble fils calme nouvelle bénis-les garçon dattes 'abdullâh foi".split())
BAND = {0: 'ni', 1: "qu'une", 7: 'ce', 8: 'Et', 14: 'plus', 25: "'Abdullâh", 27: 'la'}
OBJ_W = 600
FOC = {'V01': {'f': (0.55, 0.7), 'l': (0.77, 0.45), 'fl': (0.76, 0.46)}, 'V02': {'f': (0.45, 0.45), 'l': (0.1, 0.3)}, 'V03': {'f': (0.75, 0.4), 'l': (0.5, 0.3)}, 'V04': {'f': (0.65, 0.6), 'l': (0.8, 0.15)}, 'V05': {'f': (0.45, 0.6), 'l': (0.85, 0.2)}, 'V06': {'f': (0.5, 0.55), 'l': (0.65, 0.2)}, 'V07': {'f': (0.65, 0.65), 'l': (0.15, 0.2), 'fl': (0.57, 0.6)}, 'V08': {'f': (0.55, 0.5), 'l': (0.33, 0.2)}, 'V09': {'f': (0.65, 0.55), 'l': (0.6, 0.2), 'fl': (0.38, 0.5)}, 'V10': {'f': (0.5, 0.6), 'l': (0.6, 0.2), 'fl': (0.17, 0.78)}, 'V11': {'f': (0.55, 0.5), 'l': (0.82, 0.33)}, 'V12': {'f': (0.5, 0.65), 'l': (0.5, 0.2)}, 'V13': {'f': (0.45, 0.55), 'l': (0.6, 0.2)}, 'V14': {'f': (0.6, 0.4), 'l': (0.68, 0.27)}}
PLAN = '''
0 V02
0 Elle V01 v=1
1 V01 v=0
2 V10 v=0
2 elle V07 v=0 bloom=patience
2+ V03 dark=.5
4 V02 v=1
5 V04 v=0
6 V04 v=1
6 Il V01 v=2 dark=.15
7 V04 v=5 bloom=l'islam
7 Et V01 v=5
8 V02 v=2
8 Et V14 v=0 bloom=dot
9 V03 v=1
9 dont V14 v=1
9+ V03 v=2
10 Ils V05 v=0
11 V05 v=1 dark=.1
12 V06 v=0
12 Et V05 v=2 dark=.3
12 l'enfant V10 v=1 dark=.35 dust=.2
13 V08 v=0
13 Il V08 v=1
14 V07 v=1
14 plus V07 v=2
15 V09 v=0
15 La V10 v=2
16 V07 v=5
16 et*2 V10 v=5 dark=.15
17 V08 v=2
17 Prophète V11 v=0
17 Il V11 v=5
18 V11 v=1
18 Ô V14 v=2 bloom=bénis-les
18+ V03 v=5
19 V12 v=0
20 V06 v=1
20 jusqu'à V11 v=3
21 OBJ anim=rise
22 V11 v=2
22 Il V12 v=1
23 V13 v=0
24 V13 v=1
24 puis V12 v=2
25 V14 v=3 bloom='abdullâh
25+ V01 v=3
26 elle V04 v=2
27 V07 v=3
27 elle V14 v=5 bloom=patience
'''
