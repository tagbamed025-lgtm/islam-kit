ID = 'VID-18-abdullah-amr'
TITLE_TXT = 'La nuit avant la bataille, il a confié deux choses à son fils… – Le père de Jâbir'
H = {'SURTITRE': "L'HISTOIRE DU", 'NOM_TITRE': 'PÈRE DE JÂBIR', 'TAG': '18', 'NAME': 'LE PÈRE DE JÂBIR', 'NSIZE': 215, 'AR': 'عَبْدُ اللهِ بْنُ عَمْرِو بْنِ حَرَامٍ', 'RA': 'رَضِيَ اللهُ عَنْهُ', 'END_BG': 'V09', 'SOURCES': 'Sahîh al-Bukhârî · 1351, 1244 et 2781<br>Jâmi\' at-Tirmidhî · 3010 <span style="color:var(--gold)">(hasan)</span><br>Coran · 3:169 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V01', 'PH': '45% 50%', 'PV': '50% 50%', 'L1': 'SA DERNIÈRE NUIT…', 'L2': 'DEUX DEMANDES'}
# ---- plans ----
CHAP_AFTER = {8: 'I', 13: 'II', 22: 'III', 33: 'IV'}
NAMES = {'I': 'UHUD', 'II': 'LA NOUVELLE', 'III': 'LA PROMESSE', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'père', 'end': 'Jâbir'}
EXTRA = [(3, None, 2.2), (20, None, 1.0)]
QURAN = [{'line': 22, 'dur': 19.64, 'ref': "CORAN · ÂL 'IMRÂN · 3:169", 'ar': 'وَلَا تَحۡسَبَنَّ ٱلَّذِينَ قُتِلُواْ فِي سَبِيلِ ٱللَّهِ أَمۡوَٰتَۢاۚ بَلۡ أَحۡيَآءٌ عِندَ رَبِّهِمۡ يُرۡزَقُونَ', 'fr': "« Ne pense pas que ceux qui ont été tués dans le sentier d'Allah, soient morts. Au contraire, ils sont vivants, auprès de leur Seigneur, bien pourvus. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V11', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(4, 9, 'SAHÎH AL-BUKHÂRÎ · 1351'), (10, 13, 'SAHÎH AL-BUKHÂRÎ · 1244'), (14, 22, "JÂMI' AT-TIRMIDHÎ · 3010"), (23, 33, 'SAHÎH AL-BUKHÂRÎ · 2781')]
KEY = set('fils mourir choses uhud cher dette rembourse-la sœurs tomber pleure ailes abattu dettes nouvelle voile directement voulait fois vie révélé promesse dattes tas insistance trois encore datte jâbir payée'.split())
BAND = {2: 'deux', 7: 'rembourse-la', 8: 'sois', 13: "l'ombre", 18: 'directement', 20: 'une', 24: 'six', 28: 'trois', 33: 'comme', 34: 'deux'}
OBJ_W = 760
FOC = {'V01': {'f': (0.5, 0.5), 'l': (0.52, 0.48), 'fl': (0.52, 0.5)}, 'V02': {'f': (0.6, 0.4), 'l': (0.3, 0.15)}, 'V03': {'f': (0.65, 0.35), 'l': (0.08, 0.42)}, 'V04': {'f': (0.65, 0.65), 'l': (0.83, 0.23)}, 'V05': {'f': (0.65, 0.6), 'l': (0.5, 0.2)}, 'V06': {'f': (0.32, 0.5), 'l': (0.5, 0.2)}, 'V07': {'f': (0.6, 0.4), 'l': (0.75, 0.1)}, 'V08': {'f': (0.45, 0.55), 'l': (0.6, 0.2)}, 'V09': {'f': (0.6, 0.4), 'l': (0.73, 0.12)}, 'V10': {'f': (0.6, 0.55), 'l': (0.5, 0.25)}, 'V11': {'f': (0.45, 0.65), 'l': (0.6, 0.25)}, 'V12': {'f': (0.5, 0.5), 'l': (0.6, 0.1)}, 'V13': {'f': (0.5, 0.55), 'l': (0.6, 0.1)}, 'V14': {'f': (0.55, 0.6), 'l': (0.45, 0.2)}, 'V15': {'f': (0.65, 0.5), 'l': (0.19, 0.37)}}
PLAN = '''
0 V02
0 un V01 v=0
1 V01 v=1
2 V01 at=.52,.5
2+ V02 dark=.5
3+ V02 v=1
4 Jâbir V01 v=2
5 V01 v=5
5 premiers V03 v=0
6 V02 v=5
6 je V01 v=3
7 OBJ anim=slide y=420
8 V15 v=0
8+ V03 v=1
9 Et V04 v=0
10 V05 v=0
10 Il V06 v=0
11 V06 v=1
11 Le V03 v=2
12 V05 v=1
13 V07 v=0
13 les V07 at=.75,.15 bloom=ailes
13+ V08 v=0
14 V09 v=2
15 V10 v=0
15 pourquoi V09 v=2
16 V08 v=1
16 Il V15 v=1
17 V10 v=1
18 V09 v=0
18 Mais V09 v=1 bloom=directement
19 V07 v=1
20 V09 v=5
20 pour V04 v=1
21 V04 v=2
22 V09 at=.73,.2 bloom=révélé
23 la V11 v=1
24 V08 v=2
24 six V15 v=2
25 V11 v=2
26 V11 v=5
27 V12 v=0
27 Ils V12 v=1 shake=insistance
28 V14 v=0
28 Puis V11 v=3
29 OBJ anim=drop y=420
29 Encore V14 v=1
29 encore*2 V11 v=5
30 V11 v=4 bloom=dette
31 V15 v=5
31 pourvu V08 v=5
32 V11 v=0
33 V14 v=2
33 c'est V14 v=5 bloom=datte
34 V01 v=0
35 V13 v=2
35 Et V15 v=0 bloom=sœurs
'''
