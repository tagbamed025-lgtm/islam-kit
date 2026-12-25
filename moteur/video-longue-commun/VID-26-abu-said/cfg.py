ID = 'VID-26-abu-said'
TITLE_TXT = "Cette nuit-là, le toit de la mosquée a coulé… et le rêve s'est réalisé – Abû Sa'îd al-Khudrî"
H = {'TAG': '26', 'NAME': "ABÛ SA'ÎD AL-KHUDRÎ", 'NSIZE': 183, 'AR': 'أَبُو سَعِيدٍ الْخُدْرِيُّ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V01', 'SOURCES': 'Sahîh al-Bukhârî · 813, 2018 et 2024<br>Coran · 97:3 <span style="color:var(--gold)">(trad. Hamidullah)</span>', 'SURTITRE': "L'HISTOIRE D'"}
TH = {'IMG': 'V06', 'PH': '50% 50%', 'PV': '60% 50%', 'L1': 'LE RÊVE…', 'L2': "S'EST RÉALISÉ"}
# ---- plans ----
CHAP_AFTER = {6: 'I', 15: 'II', 24: 'III'}
NAMES = {'I': 'LA RETRAITE', 'II': 'LA NUIT DE PLUIE', 'III': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Abû', 'end': 'al-Khudrî'}
EXTRA = [(2, None, 2.2)]
QURAN = [{'line': 25, 'dur': 7.38, 'gap': 2.6, 'ref': 'CORAN · AL-QADR · 97:3', 'ar': 'لَيۡلَةُ ٱلۡقَدۡرِ خَيۡرٞ مِّنۡ أَلۡفِ شَهۡرٖ', 'fr': "« La nuit d'Al-Qadr est meilleure que mille mois. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V05', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(3, 23, 'SAHÎH AL-BUKHÂRÎ · 813 ET 2018'), (29, 30, 'SAHÎH AL-BUKHÂRÎ · 2024')]
KEY = set("clair nuage rêve l'eau boue palmiers nuit d'al-qadr retraite ramadan compagnons devant jibrîl milieu vingtième oublier dernières impaires prosterner toit palmier pluie sol matin trace réalisé signe seule cherchez-la d'efforts veillait réveillait approchent chercher".split())
BAND = {1: 'de', 8: 'ce', 14: 'parmi', 15: 'je', 19: 'La', 24: 'le', 28: 'cherchez-la', 33: 'où'}
OBJ_W = 780
FOC = {'V01': {'f': (0.5, 0.5), 'l': (0.75, 0.55)}, 'V02': {'f': (0.5, 0.5), 'l': (0.5, 0.15)}, 'V03': {'f': (0.4, 0.5), 'l': (0.77, 0.08), 'fl': (0.13, 0.7)}, 'V04': {'f': (0.5, 0.4), 'l': (0.65, 0.3)}, 'V05': {'f': (0.5, 0.4), 'l': (0.78, 0.18)}, 'V06': {'f': (0.6, 0.55), 'l': (0.63, 0.2), 'fl': (0.15, 0.4)}, 'V07': {'f': (0.55, 0.7), 'l': (0.55, 0.3)}, 'V08': {'f': (0.55, 0.6), 'l': (0.19, 0.27)}, 'V09': {'f': (0.53, 0.5), 'l': (0.4, 0.2)}, 'V10': {'f': (0.58, 0.5), 'l': (0.86, 0.12), 'fl': (0.23, 0.2)}, 'V11': {'f': (0.45, 0.5), 'l': (0.9, 0.1)}, 'V12': {'f': (0.5, 0.5), 'l': (0.75, 0.2)}, 'V13': {'f': (0.6, 0.6), 'l': (0.7, 0.15)}, 'V14': {'f': (0.65, 0.65), 'l': (0.15, 0.15), 'fl': (0.58, 0.58)}}
PLAN = '''
0 V01 v=0
0 Il V01 v=3
1 V06 v=0
1 l'eau V07 v=0
1+ V12 dark=.5
2+ V02 v=0
3 V14 v=0
3 Il V02 v=3
4 V02 v=1
4 vers V02 v=5
5 V02 at=.4,.3
5 Prophète V12 v=0
5 nuit V01 v=5 bloom=d'al-qadr
6 V02 v=2
7 V03 v=0
7 fait V12 v=1
7 pendant V03 v=1
7 compagnons V13 v=0
8 V01 v=1
8 ce V01 v=2
9 V03 v=3
9 Et V13 v=1
10 V01 v=3
10 ce V12 v=2
11 V12 v=3
11 Prophète V12 v=5
12 V03 v=5
13 V01 v=0 bloom=nuit
13 Puis V01 v=4 dark=.25
14 V11 v=0
14 parmi V05 v=3
15 V14 v=1
15 suis V06 v=3
15 dans V07 v=1
16 V14 v=3
16 Le V04 v=0
17 V01 v=1
18 V05 v=0
19 V05 v=1
19 La V06 v=1
20 V04 v=1
20 Elle*2 V06 v=2
20 Prophète V06 v=5
21 V07 v=2
22 V08 v=0
22 Abû V09 v=0
23 V08 v=1
23 Prophète V08 v=3
23 trace V07 v=3
24 V08 v=2 bloom=réalisé
25 V01 v=5
26 V05 v=5
26 signe V06 v=4
27 V12 v=0
27 attendez V03 v=1
28 V01 v=0 bloom=cherchez-la
29 V11 v=1
29 dix V11 v=2
30 V14 v=2
30 Il*2 V14 v=1
30 Et V11 v=3
31 V11 v=5
32 OBJ anim=rise
33 V10 v=0
33 où V10 v=3
'''
