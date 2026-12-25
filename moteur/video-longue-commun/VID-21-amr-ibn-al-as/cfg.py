ID = 'VID-21-amr-ibn-al-as'
TITLE_TXT = "Il voulait le tuer… puis il n'a plus osé le regarder – 'Amr ibn al-'Âs"
H = {'TAG': '21', 'NAME': "'AMR IBN AL-'ÂS", 'NSIZE': 215, 'AR': 'عَمْرُو بْنُ الْعَاصِ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V13', 'SOURCES': 'Sahîh Muslim · 121'}
TH = {'IMG': 'V05', 'PH': '40% 50%', 'PV': '38% 50%', 'L1': 'IL VOULAIT LE TUER…', 'L2': "PUIS IL L'A AIMÉ"}
# ---- plans ----
CHAP_AFTER = {8: 'I', 12: 'II', 27: 'III', 30: 'IV'}
NAMES = {'I': 'LE PREMIER ÉTAT', 'II': 'LE DEUXIÈME ÉTAT', 'III': 'LE TROISIÈME ÉTAT', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': "'Amr", 'end': "al-'Âs"}
EXTRA = [(17, None, 1.2), (23, None, 1.0), (3, None, 2.2)]
QURAN = []
AFTER_QURAN = []
QUIET = []
SRC = [(4, 30, 'SAHÎH MUSLIM · 121')]
KEY = set("mourir pleure consoler vie nouvelle d'attester qu'allah messager trois premier détestait tuer feu deuxième l'islam cœur serment main retire condition pardonné efface l'émigration pèlerinage change aimé grand respect regarder décrire paradis troisième responsabilités témoignage foi aimait".split())
BAND = {2: 'pense', 11: 'et*2', 17: 'retire', 21: 'Que', 22: "l'islam", 23: 'tout', 26: 'je', 32: 'celui'}
OBJ_W = 1350
FOC = {'V01': {'f': (0.5, 0.6), 'l': (0.13, 0.2), 'fl': (0.16, 0.48)}, 'V02': {'f': (0.6, 0.5), 'l': (0.2, 0.1)}, 'V03': {'f': (0.6, 0.5), 'l': (0.74, 0.1)}, 'V04': {'f': (0.3, 0.4), 'l': (0.78, 0.25)}, 'V05': {'f': (0.55, 0.5), 'l': (0.5, 0.1)}, 'V06': {'f': (0.45, 0.6), 'l': (0.4, 0.2)}, 'V07': {'f': (0.3, 0.4), 'l': (0.75, 0.15)}, 'V08': {'f': (0.4, 0.5), 'l': (0.28, 0.1)}, 'V09': {'f': (0.5, 0.7), 'l': (0.8, 0.1)}, 'V10': {'f': (0.4, 0.6), 'l': (0.69, 0.2)}, 'V11': {'f': (0.4, 0.55), 'l': (0.7, 0.2)}, 'V12': {'f': (0.4, 0.55), 'l': (0.5, 0.2)}, 'V13': {'f': (0.8, 0.5), 'l': (0.86, 0.35)}}
PLAN = '''
0 V01 v=0
0 Il V02 v=0
0 pleure V02 v=1
1 V03 v=0
2 V13 v=0
2 à V02 v=2
2+ V01 dark=.5
3+ V03 v=1
4 V03 v=2
5 V03 v=3
5 le V13 v=1
5 Et V13 v=3 bloom=autre
6 V02 v=3
7 V01 v=1
7 c'est V13 v=5 bloom=qu'allah
7 et V10 v=0 bloom=muhammad
8 V02 v=4
8 Dans V08 v=0
9 V04 v=0
10 V04 v=1 desat=.2
11 V06 v=0 dark=.1
11 d'avoir V04 v=3
11 et*2 V06 v=2 dark=.2
12 V02 v=5
12 j'aurais V04 v=4 dark=.35
13 V13 v=0
14 V08 v=1 bloom=l'islam
14 'Amr V07 v=0
14 Prophète V13 v=2
15 V07 v=1
15 pour V05 v=0
16 V10 v=1 bloom=main
17 V05 v=1
17 retire V05 v=4
18 V10 v=2
19 V11 v=0
20 V10 v=3
21 V05 v=2 bloom=pardonné
22 V13 v=1
22 l'islam V09 v=0 bloom=efface
22 l'émigration V08 v=2
22 pèlerinage V10 v=5
23 V09 v=1 bloom=change
24 V11 v=1
24 que V13 v=3 bloom=grand
25 V11 v=0
25 je V11 v=2
26 V08 v=3
26 je V11 v=4
27 V13 v=1
27 j'aurais V10 v=0 bloom=paradis
28 V12 v=0
29 V12 v=1
29 Et V02 v=0
29 qu'il V01 v=2
30 V01 v=3
30 ni V12 v=2
30 ni*2 V06 v=3
30 C'est V13 v=5 bloom=foi
31 V04 v=2
31 voulu OBJ anim=slide
32 V10 v=1
32 celui V13 v=0 bloom=aimait
'''
