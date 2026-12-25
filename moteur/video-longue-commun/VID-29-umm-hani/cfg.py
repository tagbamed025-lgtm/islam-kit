ID = 'VID-29-umm-hani'
TITLE_TXT = "Son frère voulait le tuer… elle l'a protégé – Umm Hâni'"
H = {'TAG': '29', 'NAME': "UMM HÂNI'", 'NSIZE': 215, 'AR': 'أُمُّ هَانِئٍ', 'RA': 'رَضِيَ اللهُ عَنْهَا', 'END_BG': 'V03', 'SOURCES': 'Sahîh al-Bukhârî · 357, 3171, 1103, 4276, 4287<br>Coran · 17:81 <span style="color:var(--gold)">(trad. Hamidullah)</span>', 'SURTITRE': "L'HISTOIRE D'"}
TH = {'IMG': 'V07', 'PH': '65% 50%', 'PV': '72% 50%', 'L1': 'SON FRÈRE…', 'L2': 'VOULAIT LE TUER'}
# ---- plans ----
CHAP_AFTER = {5: 'I', 12: 'II', 19: 'III', 26: 'IV'}
NAMES = {'I': 'LA CONQUÊTE', 'II': 'LA DEMANDE', 'III': 'LA RÉPONSE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Umm', 'end': 'Hâni'}
EXTRA = [(2, None, 2.2)]
QURAN = [{'line': 9, 'dur': 12.62, 'gap': 2.6, 'ref': "CORAN · AL-ISRÂ' · 17:81", 'ar': 'وَقُلۡ جَآءَ ٱلۡحَقُّ وَزَهَقَ ٱلۡبَٰطِلُۚ إِنَّ ٱلۡبَٰطِلَ كَانَ زَهُوقٗا', 'fr': "« Et dis : “La Vérité (l'Islam) est venue et l'Erreur a disparu. Car l'Erreur est destinée à disparaître.” »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V05', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(3, 5, 'SAHÎH AL-BUKHÂRÎ · 4276'), (7, 8, 'SAHÎH AL-BUKHÂRÎ · 4287'), (10, 16, 'SAHÎH AL-BUKHÂRÎ · 357 ET 3171'), (17, 19, 'SAHÎH AL-BUKHÂRÎ · 1103'), (20, 24, 'SAHÎH AL-BUKHÂRÎ · 357 ET 3171')]
KEY = set("mort parole frère ramadan dix mille mecque quitter conquise idoles vérité coran protection tuer bienvenue prier attend légère parfaitement parle seul protégeons protégé d'armée respectée épargné".split())
BAND = {1: "c'est", 6: 'la', 8: 'la*2', 12: 'va', 16: 'bienvenue', 22: "d'un", 24: 'nous', 26: 'sa', 29: "d'un"}
OBJ_W = 620
FOC = {'V01': {'f': (0.45, 0.7), 'l': (0.5, 0.28)}, 'V02': {'f': (0.5, 0.55), 'l': (0.83, 0.07)}, 'V03': {'f': (0.65, 0.5), 'l': (0.67, 0.12)}, 'V04': {'f': (0.35, 0.7), 'l': (0.4, 0.15)}, 'V05': {'f': (0.5, 0.5), 'l': (0.6, 0.3)}, 'V06': {'f': (0.6, 0.45), 'l': (0.35, 0.2)}, 'V07': {'f': (0.7, 0.5), 'l': (0.25, 0.25)}, 'V08': {'f': (0.65, 0.4), 'l': (0.85, 0.15)}, 'V09': {'f': (0.5, 0.65), 'l': (0.15, 0.25)}, 'V10': {'f': (0.6, 0.45), 'l': (0.8, 0.3)}, 'V11': {'f': (0.55, 0.6), 'l': (0.2, 0.2)}, 'V12': {'f': (0.35, 0.4), 'l': (0.7, 0.24)}, 'V13': {'f': (0.52, 0.45), 'l': (0.83, 0.1), 'fl': (0.13, 0.65)}, 'V14': {'f': (0.6, 0.55), 'l': (0.85, 0.08)}, 'V15': {'f': (0.55, 0.55), 'l': (0.88, 0.07)}}
PLAN = '''
0 V06 v=0
0 Une V07 v=0
1 V08 v=0
1 c'est V08 v=1
1+ V15 dark=.5
2+ V05 v=0
3 V02 v=0
3 l'arrivée V14 v=0
4 V14 v=1
4 avec V01 v=0
5 V01 v=1
5 ville V15 v=0
6 V03 v=0
7 V13 v=0
7 trois V13 v=1
8 V13 v=2
8 frappe V04 v=0 shake=frappe
8 Et*2 V04 v=3
8 vérité V13 v=3 bloom=vérité
9 V03 v=1
10 V05 v=1
10 un V06 v=1
10 a V07 v=1
11 V07 v=3
11 Elle*2 V10 v=0
11 l'oncle V10 v=3
12 V08 v=3
12 tuer V08 v=2
13 V05 v=3
13 Prophète V10 v=1
14 V10 v=2
14 Il V09 v=1
15 V10 v=3
16 V09 v=3 bloom=bienvenue
17 V09 v=0
17 Huit V09 v=1
18 V10 v=4
19 V10 v=0
19 prière V09 v=2
19 Et V09 v=4
20 V10 v=1
21 V07 v=0
21 mon V08 v=0
21 un V06 v=3
21 ma V07 v=1
22 V15 v=1
22 une*2 V05 v=2
22 d'un V06 v=2
23 V13 v=5
24 V07 v=3 bloom=protégeons
24 ô V07 v=5
25 V14 v=3
25 Elle*2 V07 v=1
26 V11 v=0
27 V02 v=3
28 V03 v=5
29 OBJ anim=rise
29 d'un V12 v=0
'''
