ID = 'VID-13-abu-hurayra'
TITLE_TXT = 'Il pleurait pour sa mère… quand il est rentré, la porte était fermée – Abû Hurayra'
H = {'TAG': '13', 'NAME': 'ABÛ HURAYRA', 'NSIZE': 215, 'AR': 'أَبُو هُرَيْرَةَ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V14', 'SOURCES': 'Sahîh Muslim · 2491'}
TH = {'IMG': 'V11', 'PH': '62% 50%', 'PV': '66% 50%', 'L1': 'POUR SA MÈRE…', 'L2': "LA PORTE S'EST OUVERTE"}
# ---- plans ----
CHAP_AFTER = {6: 'I', 12: 'II', 19: 'III', 26: 'IV'}
NAMES = {'I': "L'INVOCATION", 'II': 'DERRIÈRE LA PORTE', 'III': 'LA JOIE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Abû', 'end': 'Hurayra'}
EXTRA = [(3, None, 2.2), (16, 'entend…', 1.3), (16, None, 1.8)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 26, 'SAHÎH MUSLIM · 2491')]
KEY = set("pleurant mère fermée changé musulman l'islam blessent larmes refusait déteste guide heureux pas reste l'eau porte qu'allah messager joie exaucé aiment d'allah m'aimer tristesse invocation ouverte".split())
BAND = {1: 'la', 4: 'Sa', 10: "qu'Il", 13: 'La', 15: 'reste', 18: 'elle', 20: "c'est", 21: 'réjouis-toi', 29: 'ouverte'}
OBJ_W = 470
FOC = {'V01': {'f': (0.75, 0.5), 'l': (0.15, 0.28)}, 'V02': {'f': (0.4, 0.5), 'l': (0.7, 0.1)}, 'V03': {'f': (0.3, 0.6), 'l': (0.45, 0.3), 'fl': (0.49, 0.63)}, 'V04': {'f': (0.7, 0.45), 'l': (0.85, 0.2)}, 'V05': {'f': (0.75, 0.4), 'l': (0.78, 0.35)}, 'V06': {'f': (0.5, 0.6), 'l': (0.7, 0.2)}, 'V07': {'f': (0.45, 0.5), 'l': (0.5, 0.3)}, 'V08': {'f': (0.47, 0.5), 'l': (0.7, 0.15)}, 'V09': {'f': (0.55, 0.6), 'l': (0.45, 0.4)}, 'V10': {'f': (0.65, 0.55), 'l': (0.6, 0.2)}, 'V11': {'f': (0.6, 0.5), 'l': (0.8, 0.4)}, 'V12': {'f': (0.4, 0.5), 'l': (0.75, 0.45)}, 'V13': {'f': (0.5, 0.55), 'l': (0.6, 0.2)}, 'V14': {'f': (0.7, 0.4), 'l': (0.68, 0.3)}}
PLAN = '''
0 V02
0 Il V06 v=0
0 demande V03 v=0
1 V08 v=0
1 la V01 v=1
2 V01 v=0 bloom=changé
2+ V14 dark=.5
3+ V03 v=5
4 Sa V03 v=1
5 V04 v=0
5 Encore V04 v=1
5 encore*2 V04 v=2
6 V03 v=2
6 Et V03 v=3 dark=.25
6 qui V06 v=1 dark=.15
6+ V02 v=1
7 Prophète V07 v=5
7 larmes V06 v=2
8 V05 v=1
8 Aujourd'hui V03 v=4 dark=.3
9 V07 v=0
9 demande V06 v=5
10 V05 v=0
10 qu'Il V07 v=1 bloom=guide
11 V07 v=2
11 Ô V14 v=0 bloom=guide
12 V02 v=2
12+ V08 v=1
13 V09 v=0
13 La V01 v=2
14 V01 at=.75,.75
14 bruit V09 at=.65,.8
15 V01 v=3 shake=reste
16 V09 v=5
16 l'eau V10 v=0
17 V10 v=1
17 Elle*3 OBJ anim=slide
18 V11 v=0 bloom=porte
19 V11 v=1
19 j'atteste V11 v=5 bloom=qu'allah
19 j'atteste*2 V14 v=2
19+ V12 v=0
20 Prophète V07 v=0
20 Il V06 v=0
20 Mais V05 at=.78,.4 bloom=joie
21 V12 v=1
21 Il*2 V14 v=1 bloom=guidé
22 V07 v=5 bloom=allah
23 V05 v=2
24 V13 v=0
24 nous V13 v=1
25 V07 v=3 bloom=deux
26 V14 v=3
26 aucun V13 v=2
26 ou V13 v=5
27 V02 v=0 desat=.4
28 V06 v=3
29 V11 v=2 bloom=ouverte
'''
