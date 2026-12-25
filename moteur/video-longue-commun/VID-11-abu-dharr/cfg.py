ID = 'VID-11-abu-dharr'
TITLE_TXT = "On lui a dit de garder le secret… il l'a crié devant Quraysh – Abû Dharr"
H = {'TAG': '11', 'NAME': 'ABÛ DHARR', 'NSIZE': 215, 'AR': 'أَبُو ذَرٍّ الْغِفَارِيُّ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V04', 'SOURCES': 'Sahîh al-Bukhârî · 3522'}
TH = {'IMG': 'V01', 'PH': '20% 50%', 'PV': '28% 50%', 'L1': 'GARDE LE SECRET…', 'L2': "IL L'A CRIÉ"}
# ---- plans ----
CHAP_AFTER = {7: 'I', 14: 'II', 25: 'III', 32: 'IV'}
NAMES = {'I': 'LE VOYAGE', 'II': 'LE SECRET', 'III': 'IL ÉLÈVE LA VOIX', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Abû', 'end': 'Dharr'}
EXTRA = [(28, None, 1.0), (11, None, 1.0), (2, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(3, 32, 'SAHÎH AL-BUKHÂRÎ · 3522')]
KEY = set("secret crier ennemis nouvelle prophète bien mal lui-même outre bâton zamzam étranger rien cherche promet tout suis-moi mur sandale cherchait l'islam sur-le-champ reviens proclamer quraysh qu'allah messager mort protéger s'écartent retourne question réponse".split())
BAND = {1: 'au', 6: 'Il', 12: 'Et', 18: 'suis-moi', 22: 'présente-moi', 24: 'garde', 28: 'presque', 31: 'Abû', 34: 'il'}
OBJ_W = 430
FOC = {'V01': {'f': (0.33, 0.45), 'l': (0.8, 0.2)}, 'V02': {'f': (0.7, 0.5), 'l': (0.48, 0.2), 'fl': (0.68, 0.55)}, 'V03': {'f': (0.62, 0.6), 'l': (0.79, 0.24)}, 'V04': {'f': (0.32, 0.55), 'l': (0.4, 0.1)}, 'V05': {'f': (0.55, 0.4), 'l': (0.84, 0.1), 'fl': (0.09, 0.72)}, 'V06': {'f': (0.5, 0.5), 'l': (0.6, 0.1)}, 'V07': {'f': (0.55, 0.55), 'l': (0.2, 0.35), 'fl': (0.22, 0.37)}, 'V08': {'f': (0.75, 0.5), 'l': (0.7, 0.45), 'fl': (0.78, 0.5)}, 'V09': {'f': (0.65, 0.65), 'l': (0.75, 0.1)}, 'V10': {'f': (0.75, 0.5), 'l': (0.73, 0.5)}, 'V11': {'f': (0.2, 0.55), 'l': (0.65, 0.15)}, 'V12': {'f': (0.65, 0.7), 'l': (0.5, 0.2)}, 'V13': {'f': (0.45, 0.5), 'l': (0.3, 0.1)}, 'V14': {'f': (0.3, 0.5), 'l': (0.25, 0.2)}}
PLAN = '''
0 V10
0 rentre V13
1 V01 shake=ennemis
1+ V04 dark=.5
2+ V02 v=0
3 Un V02 at=.48,.25
3 À V05 v=5 bloom=prophète
4 V02 v=1
4 parle-lui V03 at=.79,.3
5 V13 v=0
5 Il V05 at=.84,.2 bloom=bien
6 V02 v=3
6 Il V03 v=0
7 OBJ anim=drop
7 bâton V03 v=1
7+ V04 v=0
8 connaît V11 v=2
9 V05 v=0
9 boit V06 v=0
10 V07 v=0
11 V07 v=1
12 V07 v=5
12 Ils V07 at=.22,.4
12 'Alî*2 V08 v=0
13 V11 v=0
13 cherche V11 v=5 desat=.2
14 V07 v=2
14+ V08 v=1
16 V08 v=2 dark=.15
17 V08 at=.78,.5
17 lui V08 v=5 dark=.1
18 V10 v=0
19 V09 v=0
19 Et V07 v=3
20 V07 v=4
20 'Alî V10 v=1
20 Abû V10 v=4
21 V10 v=5 bloom=cherchait
22 V08 at=.5,.4 bloom=l'islam
23 V10 at=.73,.5 bloom=sur-le-champ
23 Et V06 v=1
24 V05 at=.84,.25
24 Retourne V13 v=2
24 victoire V13 at=.3,.2 bloom=victoire
25 V14 v=0
25+ V14 v=1
26 Quraysh V11 v=1
27 V01 v=0
27 j'atteste V01 v=1
27 j'atteste*2 V11 at=.65,.25 bloom=messager
28 V12 v=0 shake=frappent
28 presque V12 v=1 dark=.25
29 V14 v=2
29 protéger V01 v=2
29 malheur V11 v=3 shake=malheur
29 route V13 v=3
30 V12 at=.5,.3
31 V14 v=5
31 Abû V01 v=3
32 V11 v=4
32 frappe V12 v=2 shake=frappe
32 comme*2 V14 v=3
33 V03 v=2
33 question V04 v=3
34 V01 v=5
34 il*2 V14 at=.25,.2 bloom=lui
'''
