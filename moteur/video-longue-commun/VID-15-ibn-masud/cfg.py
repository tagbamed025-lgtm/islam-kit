ID = 'VID-15-ibn-masud'
TITLE_TXT = "Le Prophète lui a dit « Récite-moi le Coran »… puis ses yeux ont débordé – Ibn Mas'ûd"
H = {'TAG': '15', 'NAME': "'ABDULLÂH IBN MAS'ÛD", 'NSIZE': 174, 'AR': 'عَبْدُ اللهِ بْنُ مَسْعُودٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V11', 'SOURCES': 'Sahîh al-Bukhârî · 5049 et 5050<br>Sahîh al-Bukhârî · 4999 et 5000<br>Coran · 4:41 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V02', 'PH': '60% 50%', 'PV': '62% 50%', 'L1': 'RÉCITE-MOI…', 'L2': 'ET IL A PLEURÉ'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 10: 'II', 22: 'III'}
NAMES = {'I': 'LE COMPAGNON', 'II': 'RÉCITE-MOI', 'III': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Abdullâh', 'end': "Mas'ûd"}
EXTRA = [(3, None, 2.2), (18, None, 1.4), (20, 'yeux…', 1.0), (20, None, 1.8)]
QURAN = [{'line': 17, 'dur': 9, 'ref': "CORAN · AN-NISÂ' · 4:41", 'ar': 'فَكَيۡفَ إِذَا جِئۡنَا مِن كُلِّ أُمَّةِۭ بِشَهِيدٖ وَجِئۡنَا بِكَ عَلَىٰ هَـٰٓؤُلَآءِ شَهِيدٗا', 'fr': '« Comment seront-ils quand Nous ferons venir de chaque communauté un témoin, et que Nous te (Muhammad) ferons venir comme témoin contre ces gens-ci ? »'}]
AFTER_QURAN = [('V11', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(5, 6, 'SAHÎH AL-BUKHÂRÎ · 4999'), (7, 10, 'SAHÎH AL-BUKHÂRÎ · 5000'), (11, 17, 'SAHÎH AL-BUKHÂRÎ · 5049'), (18, 20, 'SAHÎH AL-BUKHÂRÎ · 5050'), (21, 22, 'CORAN · 4:41')]
KEY = set("coran révélé larmes quatre sien soixante-dix meilleur contredire étonné autre récite an-nisâ' celui-ci suffit témoin pleuré nous écouté".split())
BAND = {0: 'le', 5: 'quatre', 7: 'plus', 11: 'récite-moi', 13: "j'aime", 18: 'cela', 24: 'il', 25: 'Et'}
OBJ_W = 820
FOC = {'V01': {'f': (0.5, 0.5), 'l': (0.87, 0.4)}, 'V02': {'f': (0.65, 0.5), 'l': (0.85, 0.5), 'fl': (0.84, 0.7)}, 'V03': {'f': (0.5, 0.6), 'l': (0.4, 0.2)}, 'V04': {'f': (0.4, 0.5), 'l': (0.7, 0.2)}, 'V05': {'f': (0.5, 0.55), 'l': (0.6, 0.1)}, 'V06': {'f': (0.5, 0.7), 'l': (0.75, 0.3)}, 'V07': {'f': (0.3, 0.5), 'l': (0.5, 0.2)}, 'V08': {'f': (0.55, 0.5), 'l': (0.2, 0.3)}, 'V09': {'f': (0.7, 0.6), 'l': (0.75, 0.6)}, 'V11': {'f': (0.4, 0.4), 'l': (0.23, 0.37)}, 'V12': {'f': (0.4, 0.5), 'l': (0.38, 0.42)}}
PLAN = '''
0 V02
1 V01 v=0
1 demande V08 v=0
2 V02 v=1
2 ses V09 v=0 bloom=larmes
2+ V12 dark=.5
3+ V04 v=0
4+ V08 v=2
5 Prophète V01 v=5
5 conseille V02 v=2
5 'Abdullâh V03 v=0
5 Sâlim V03 v=1
6 V04 v=1
7 V04 v=5
7 plus V02 v=5
8 V05 v=1
8 connaissent V02 v=3 bloom=livre
9 V04 v=2
10 V05 v=2
10 n'avoir V05 v=5
10+ V08 v=5
11 lui*2 V01 v=1 bloom=récite-moi
12 V06 v=0
12 Te V02 v=4
13 V08 v=1
13 j'aime V01 v=5 bloom=l'entendre
14 V04 v=3
15 V02 v=0
15 Les V08 v=2
16 OBJ anim=rise y=420
17 V11 v=2
18 cela V08 v=3
19 V04 v=5
20 V01 v=2 dark=.15
20 qui V09 v=1 bloom=larmes
21 V11 v=0
22 V11 v=1 bloom=témoin
22+ V08 v=5
23 C'est V02 v=2
24 V01 v=3
24 il V12 v=0
25 V12 v=1
25 quand V02 v=5
25 pour V04 at=.7,.25 bloom=fois
'''
