ID = 'VID-10-kab'
TITLE_TXT = "Il aurait pu mentir comme les autres… il a dit la vérité – Ka'b ibn Mâlik"
H = {'TAG': '10', 'NAME': "KA'B IBN MÂLIK", 'NSIZE': 215, 'AR': 'كَعْبُ بْنُ مَالِكٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V15', 'SOURCES': 'Sahîh al-Bukhârî · 4418 <span style="color:var(--gold)">(récit de Ka\'b lui-même)</span><br>Coran · 9:118 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V11', 'PH': '70% 50%', 'PV': '74% 50%', 'L1': '50 NUITS…', 'L2': 'IL A DIT LA VÉRITÉ'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 12: 'II', 22: 'III', 34: 'IV', 42: 'V'}
NAMES = {'I': 'LE DÉPART', 'II': 'LE RETOUR', 'III': 'CINQUANTE NUITS', 'IV': 'LE CINQUANTIÈME MATIN', 'V': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': "Ka'b", 'end': 'Mâlik'}
EXTRA = [(27, 'Silence.', 1.0), (28, None, 1.4), (35, None, 1.6), (41, None, 1.4), (2, None, 2.2)]
QURAN = [{'line': 42, 'dur': 13.95, 'ref': 'CORAN · AT-TAWBA · 9:118', 'ar': 'ثُمَّ تَابَ عَلَيۡهِمۡ لِيَتُوبُوٓاْۚ إِنَّ ٱللَّهَ هُوَ ٱلتَّوَّابُ ٱلرَّحِيمُ', 'fr': "« … Puis, Il agréa leur repentir pour qu'ils reviennent [à Lui], car Allah est L'Accueillant au repentir, le Miséricordieux. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V15', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(3, 42, 'SAHÎH AL-BUKHÂRÎ · 4418'), (43, 45, 'SAHÎH AL-BUKHÂRÎ · 4418')]
KEY = set("excuses vérité nuits parlera montures destination demain veux rien prêt allah excuse décide épreuve parole étrangère silence réponse larmes lettre ghassân four séparé réjouis-toi délivrance vêtements oubliera d'allah coran jour-là mensonge pleurent bienfait… bien".split())
BAND = {1: 'plus', 8: 'je', 10: 'Il*2', 20: 'je', 21: 'celui-ci', 25: 'étrangère', 28: 'Allah', 35: 'réjouis-toi', 41: 'cela', 45: 'que'}
OBJ_W = 1100
FOC = {'V01': {'f': (0.25, 0.45), 'l': (0.8, 0.1)}, 'V02': {'f': (0.4, 0.45), 'l': (0.6, 0.15)}, 'V03': {'f': (0.7, 0.3), 'l': (0.5, 0.2)}, 'V04': {'f': (0.7, 0.55), 'l': (0.69, 0.25)}, 'V05': {'f': (0.6, 0.5), 'l': (0.8, 0.12)}, 'V06': {'f': (0.3, 0.5), 'l': (0.75, 0.2)}, 'V07': {'f': (0.6, 0.5), 'l': (0.73, 0.2)}, 'V08': {'f': (0.45, 0.5), 'l': (0.6, 0.2)}, 'V09': {'f': (0.4, 0.5), 'l': (0.45, 0.2)}, 'V10': {'f': (0.5, 0.62), 'l': (0.6, 0.2), 'fl': (0.2, 0.5)}, 'V11': {'f': (0.75, 0.55), 'l': (0.75, 0.6), 'fl': (0.75, 0.65)}, 'V12': {'f': (0.4, 0.5), 'l': (0.63, 0.22)}, 'V13': {'f': (0.25, 0.25), 'l': (0.72, 0.23)}, 'V14': {'f': (0.55, 0.65), 'l': (0.6, 0.1)}, 'V15': {'f': (0.55, 0.4), 'l': (0.74, 0.25)}}
PLAN = '''
0 V06
0 Elles V01 bloom=acceptées
1 V01 v=1
1 Pendant V08 shake=parlera
1+ V07 dark=.5
2+ V12 v=0
3 V12 v=2
4 V04
4 La V04 at=.69,.25
4 L'ennemi V04 at=.3,.55
4 Alors V07
4 annonce V04 v=3
5 V02
5 Pour V02 at=.4,.45
6 V03
7 V05
7 soir V05 v=1 dark=.25
8 V03 v=1
9 V04 v=2
9 lui V05 v=2 desat=.3
10 V12 dark=.2
10 Il*2 V04 v=4 desat=.4
11 V15
12 V08
12 Mais V15 v=1 bloom=bien
12+ V13 at=.7,.4
14 V12
14 cherche V10
14 demande V08 v=2
15 V07 v=1
15 Il V15 v=3 bloom=vérité
16 V07 v=0
16 puis V07 at=.73,.35 bloom=s'assoit
17 V06
17 accepte V07 v=3
18 V01 v=0
19 V07 v=4
19 N'avais-tu V02 v=3
20 V01 v=1
20 Mais V07 at=.35,.45
20 par$ V15 v=2 bloom=allah
20 n'ai V02 v=2
21 V07 v=2 bloom=vérité
21 Lève-toi V15 v=0
22 V12 v=0
22 Hilâl V07 v=5
22+ V08 v=5
24 V10 at=.2,.5
24 Ka'b V08 v=1
24 prie V06 v=3
24 Il*2 V08 v=0
25 V08 v=4 desat=.6 dark=.15
26 V09
26 Aucune V09 v=1 dark=.2
27 V09 v=2
27 Silence. V03 v=2 dark=.25
27 répète V09 v=4 dark=.35
28 V09 v=3
28 Allah V15 v=4 dark=.2
29 V12 v=1 dark=.2
30 V08 v=2
30 Elle OBJ anim=drop
30 lui*2 V10 v=0
31 V10 v=1
31 Il V11 v=0
31 four V11 v=1
32 V12 v=3
32 Elle V15 v=5 desat=.3
33 V12 v=0 dark=.3
33+ V12 v=2
34 Son V15 v=3 desat=.3
35 V13 v=0 bloom=mont
35 une V13 v=1
35 réjouis-toi V13 v=5 bloom=réjouis-toi
36 V12 v=5 bloom=délivrance
37 V14 v=0
37 n'en V14 v=1
38 V06 v=4
38 Dans V07 v=0 bloom=main
39 V07 v=5
39 lui$*2 V15 v=0 bloom=jour
40 V07 v=1
41 V15 v=2 bloom=vient
42 V07 v=3 bloom=Coran
43 V12 v=5
43 ne V15 v=1 bloom=vérité
44 V13 at=.72,.35
45 V15 v=0 bloom=vérité
'''
