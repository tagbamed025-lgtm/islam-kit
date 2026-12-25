ID = 'VID-12-thumama'
TITLE_TXT = 'Trois jours attaché dans la mosquée… libre, il est revenu – Thumâma ibn Uthâl'
H = {'TAG': '12', 'NAME': 'THUMÂMA IBN UTHÂL', 'NSIZE': 205, 'AR': 'ثُمَامَةُ بْنُ أُثَالٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V11', 'SOURCES': 'Sahîh al-Bukhârî · 4372'}
TH = {'IMG': 'V07', 'PH': '50% 50%', 'PV': '52% 50%', 'L1': 'LIBRE…', 'L2': 'IL EST REVENU'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 14: 'II', 23: 'III', 28: 'IV'}
NAMES = {'I': 'LE PRISONNIER', 'II': 'LIBRE', 'III': 'LA MECQUE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Thumâma', 'end': 'Uthâl'}
EXTRA = [(15, None, 1.4), (3, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 28, 'SAHÎH AL-BUKHÂRÎ · 4372')]
KEY = set("attaché pilier jours libère partir revient prisonnier grâce reconnaissant l'argent question laisse réponse libérez libre palmeraie lave demi-tour qu'allah d'allah détestais plus aimé détestable 'umra nouvelle religion non blé permission promis revenu".split())
BAND = {2: 'pourquoi', 7: "qu'as-tu", 15: 'libérez', 18: 'demi-tour', 21: 'celui', 22: 'celle', 23: 'celle', 27: 'non', 28: 'pas', 30: "qu'il"}
OBJ_W = 640
FOC = {'V01': {'f': (0.72, 0.4), 'l': (0.25, 0.45)}, 'V02': {'f': (0.3, 0.4), 'l': (0.6, 0.15)}, 'V03': {'f': (0.55, 0.5), 'l': (0.35, 0.2)}, 'V04': {'f': (0.75, 0.5), 'l': (0.45, 0.2)}, 'V05': {'f': (0.75, 0.55), 'l': (0.25, 0.3)}, 'V06': {'f': (0.55, 0.5), 'l': (0.6, 0.22)}, 'V07': {'f': (0.55, 0.75), 'l': (0.3, 0.3)}, 'V08': {'f': (0.7, 0.6), 'l': (0.4, 0.25)}, 'V09': {'f': (0.55, 0.5), 'l': (0.6, 0.2)}, 'V10': {'f': (0.7, 0.5), 'l': (0.8, 0.35)}, 'V11': {'f': (0.6, 0.4), 'l': (0.38, 0.2)}, 'V12': {'f': (0.67, 0.55), 'l': (0.7, 0.15)}, 'V13': {'f': (0.6, 0.5), 'l': (0.6, 0.2)}, 'V14': {'f': (0.6, 0.6), 'l': (0.75, 0.2)}}
PLAN = '''
0 V01
1 V07 v=0
1 Il V12 v=0
2 V10 v=1
2+ V05 dark=.5
3+ V02 v=0
4 reviennent V02 v=1
4+ V02 v=5
5 Il V04 v=0
6 V01 v=1
7 V03 v=0
7 qu'as-tu V05 v=1
8 V04 v=1
8 fais V03 at=.35,.3 bloom=reconnaissant
8 veux V01 v=5
9 V05 v=0
10 V03 v=2
11 V04 v=5
11 Si V01 v=2
12 V03 v=3 dark=.15
13 V06 v=0
14 V04 v=2
14 déjà V01 v=4
14+ V05 v=2
15 libérez V07 v=1 bloom=libérez
16 V07 v=2
17 V06 v=1
17 Il*2 V09 v=0
18 V08 v=0
18 entre V10 v=0 bloom=mosquée
19 V10 v=2
19 j'atteste*2 V05 at=.25,.35 bloom=d'allah
20 V05 v=3
21 V03 v=4 dark=.2
21 Aujourd'hui V11 v=0 bloom=plus
22 V03 v=5 dark=.2
22 Aujourd'hui V05 at=.25,.35 bloom=plus
23 V06 v=3 dark=.2
23 Aujourd'hui V11 v=1 bloom=plus
23+ V12 v=1
24 'umra V12 v=2
25 V11 v=2
25 ordonne V12 v=3 bloom='umra
26 V13 v=0
27 V13 v=1
27 embrassé V13 v=5 bloom=l'islam
28 V14 v=0
28 sans V14 v=1
29 V01 v=3
29 Et OBJ anim=slide y=430
30 V07 v=3
30 qu'il V10 v=5 bloom=revenu
'''
