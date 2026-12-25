ID = 'VID-24-talha'
TITLE_TXT = "Il est entré au Paradis avant le martyr… il avait vécu un Ramadan de plus – Talha ibn 'Ubaydullah"
H = {'TAG': '24', 'NAME': "TALHA IBN 'UBAYDULLAH", 'NSIZE': 166, 'AR': 'طَلْحَةُ بْنُ عُبَيْدِ اللهِ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V11', 'SOURCES': 'Sunan Ibn Mâjah · 3925<br>Sahîh Muslim · 2417<br>Coran · 25:62 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V07', 'PH': '60% 50%', 'PV': '62% 50%', 'L1': 'LE MARTYR…', 'L2': 'EST ENTRÉ EN SECOND'}
# ---- plans ----
CHAP_AFTER = {6: 'I', 11: 'II', 16: 'III', 24: 'IV'}
NAMES = {'I': 'DEUX HOMMES', 'II': 'LE RÊVE', 'III': 'LA RÉPONSE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Talha', 'end': "'Ubaydullah"}
EXTRA = [(2, None, 1.0)]
QURAN = [{'line': 26, 'dur': 14.38, 'gap': 2.6, 'ref': 'CORAN · AL-FURQÂN · 25:62', 'ar': 'وَهُوَ ٱلَّذِي جَعَلَ ٱلَّيۡلَ وَٱلنَّهَارَ خِلۡفَةٗ لِّمَنۡ أَرَادَ أَن يَذَّكَّرَ أَوۡ أَرَادَ شُكُورٗا', 'fr': "« Et c'est Lui qui a assigné une alternance à la nuit et au jour pour quiconque veut y réfléchir ou montrer sa reconnaissance. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V14', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(3, 5, 'SAHÎH MUSLIM · 2417'), (7, 24, 'SUNAN IBN MÂJAH · 3925')]
KEY = set("martyr paradis premier rêve hirâ bouger prophète véridique deux ensemble d'efforts combat an porte dernier retourne heure étonnés étonnez-vous ramadan jeûné prières ciel terre jours nuits coran jeûne récompense entré année réveillé tienne".split())
BAND = {1: "c'est", 6: 'martyr', 14: 'celui', 16: 'Ton', 22: 'Il', 24: 'il*2', 29: 'ce', 31: "c'est"}
OBJ_W = 1000
FOC = {'V01': {'f': (0.5, 0.5), 'l': (0.31, 0.25)}, 'V02': {'f': (0.55, 0.5), 'l': (0.35, 0.2)}, 'V03': {'f': (0.4, 0.5), 'l': (0.81, 0.08)}, 'V04': {'f': (0.45, 0.7), 'l': (0.3, 0.3)}, 'V05': {'f': (0.3, 0.4), 'l': (0.15, 0.1)}, 'V06': {'f': (0.45, 0.45), 'l': (0.8, 0.1), 'fl': (0.18, 0.38)}, 'V07': {'f': (0.58, 0.5), 'l': (0.57, 0.45)}, 'V08': {'f': (0.6, 0.65), 'l': (0.87, 0.1)}, 'V09': {'f': (0.5, 0.5), 'l': (0.3, 0.1)}, 'V10': {'f': (0.42, 0.6), 'l': (0.8, 0.3)}, 'V11': {'f': (0.5, 0.5), 'l': (0.74, 0.13)}, 'V12': {'f': (0.6, 0.4), 'l': (0.5, 0.2)}, 'V13': {'f': (0.65, 0.55), 'l': (0.27, 0.25)}, 'V14': {'f': (0.5, 0.5), 'l': (0.65, 0.27)}}
PLAN = '''
0 V03 v=0
0 L'un V05 v=0
0 L'autre V06 v=0
1 V07 v=0
1 c'est V07 v=1 bloom=premier
1+ V01 dark=.5
2+ V08 v=0
3 V01 v=0
3 avec V02 v=5
4 V02 v=1 shake=bouger
5 V02 v=2
5 calme-toi V01 v=1
5 Il V01 v=4
5 ou V05 v=1
6 V05 v=0
7 V14 v=0
7 deux V03 v=1
7 viennent V03 v=4
7 Prophète V14 v=3
8 V03 v=2
9 V04 v=0
9 Il V04 v=1
9 l'un V04 v=2
10 V12 v=0
10 et V05 v=3 dark=.15
11 V04 v=3
11 Il V06 v=1
11 Puis V08 v=2 dark=.2
12 V08 v=1 bloom=rêve
13 V07 v=3
13 Et V04 v=5
14 V07 v=1
14 Il V07 v=5 bloom=d'abord
14 celui V04 v=1
15 V07 v=4
15 Et V05 v=2
16 V08 v=3
16 retourne V07 v=2
16 Ton V08 v=5
17 V14 v=1
17 Les V09 v=0
18 V13 v=0
18 Il V13 v=1
18 quoi V04 v=1
19 V04 v=0
19 Et V05 v=1
19 Pourtant V07 v=0
20 V13 v=2
20 n'est-il V11 v=0
21 V11 v=1
22 V11 v=3 bloom=ramadan
22 jeûné V10 v=0
22 Et V14 v=2
22 prières V13 v=4
23 V10 v=1
24 V01 v=0
24 deux V14 v=0
24 plus V01 v=5 bloom=ciel
25 V14 v=3
25 et V11 v=2
26 V11 v=0
27 V10 v=3
27 Il V10 v=0
27 prières V06 v=3
28 V05 v=5
28 Lui V07 v=3 bloom=entré
29 OBJ anim=slide
30 V08 v=1
30 Son V14 v=1
31 V11 v=1
31 c'est V14 v=0 bloom=plus
'''
