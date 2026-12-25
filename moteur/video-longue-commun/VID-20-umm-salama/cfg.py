ID = 'VID-20-umm-salama'
TITLE_TXT = 'Personne ne bougeait… son conseil a tout changé – Umm Salama'
H = {'TAG': '20', 'NAME': 'UMM SALAMA', 'NSIZE': 215, 'AR': 'أُمُّ سَلَمَةَ', 'RA': 'رَضِيَ اللهُ عَنْهَا', 'END_BG': 'V01', 'SOURCES': 'Sahîh Muslim · 918<br>Sahîh al-Bukhârî · 2731 et 2732<br>Coran · 2:156 <span style="color:var(--gold)">(trad. Hamidullah)</span>', 'SURTITRE': "L'HISTOIRE D'"}
TH = {'IMG': 'V07', 'PH': '55% 50%', 'PV': '55% 50%', 'L1': 'PERSONNE NE BOUGEAIT…', 'L2': 'SON CONSEIL'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 11: 'II', 19: 'III', 26: 'IV'}
NAMES = {'I': "L'ÉPREUVE", 'II': 'HUDAYBIYA', 'III': 'LE CONSEIL', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 2
TITLE_CFG = {'mode': 'words', 'line': 3, 'h': 'Voici', 'n': 'Umm', 'end': 'Salama'}
EXTRA = [(17, None, 1.0), (3, None, 2.2)]
QURAN = [{'line': 6, 'dur': 10.77, 'gap': 2.6, 'ref': 'CORAN · AL-BAQARA · 2:156', 'ar': 'إِنَّا لِلَّهِ وَإِنَّآ إِلَيۡهِ رَٰجِعُونَ', 'fr': "« … Certes nous sommes à Allah, et c'est à Lui que nous retournerons. »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V01', [0.45, 0.5, 1.0, 0.55, 0.48, 1.2], {'dust': 0.5})]
QUIET = []
SRC = [(4, 11, 'SAHÎH MUSLIM · 918'), (12, 26, 'SAHÎH AL-BUKHÂRÎ · 2731-2732')]
KEY = set("ordre personne femme changer épreuve parole malheur coran récompense meilleur meurt émigrer mariage mecque combattre 'umra hudaybiya traité dur sacrée levez-vous sacrifiez rasez-vous trois solution sors mot sacrifie rasera conseil sort lèvent pressent justes".split())
BAND = {1: 'personne', 2: 'tout', 10: 'elle', 17: 'Personne', 21: 'Elle*2', 22: 'sors', 25: 'ils', 28: 'elle'}
OBJ_W = 340
FOC = {'V01': {'f': (0.7, 0.55), 'l': (0.31, 0.17), 'fl': (0.65, 0.5)}, 'V02': {'f': (0.6, 0.65), 'l': (0.8, 0.3), 'fl': (0.19, 0.47)}, 'V03': {'f': (0.6, 0.55), 'l': (0.2, 0.25)}, 'V04': {'f': (0.65, 0.55), 'l': (0.23, 0.27)}, 'V05': {'f': (0.35, 0.5), 'l': (0.85, 0.1)}, 'V06': {'f': (0.35, 0.4), 'l': (0.8, 0.2)}, 'V07': {'f': (0.55, 0.55), 'l': (0.5, 0.15)}, 'V08': {'f': (0.5, 0.5), 'l': (0.35, 0.2)}, 'V09': {'f': (0.6, 0.55), 'l': (0.62, 0.55), 'fl': (0.62, 0.55)}, 'V10': {'f': (0.65, 0.45), 'l': (0.9, 0.3)}, 'V11': {'f': (0.6, 0.5), 'l': (0.8, 0.2)}, 'V12': {'f': (0.55, 0.6), 'l': (0.5, 0.1)}, 'V13': {'f': (0.65, 0.55), 'l': (0.27, 0.25)}}
PLAN = '''
0 V13 v=0
0 Une V09 v=0
0 Trois V07 v=0
1 V07 v=1 dark=.15
2 V10 v=0 bloom=changer
2+ V01 dark=.5
3+ V01 v=1
4 V02 v=0
5 V01 v=2
5 enseigner V02 v=1
5 pour V03 v=0 dark=.15
6 V02 v=2 bloom=coran
7 V02 v=3
7 et V04 v=0 bloom=meilleur
8 V03 v=1
8 meurt V03 v=2 dark=.25
9 V02 v=5
9 Sa V04 v=1
10 V01 v=3 bloom=parole
11 V04 v=3 bloom=allah
11 le V01 v=0
11 Il V02 v=4
12 V05 v=0
13 V05 v=1
13 Ils*2 V06 v=0
14 V04 v=2
14 on V05 v=2 desat=.3
14 Un V08 v=0
14 cette V08 v=1
14 Ils V05 v=5
15 V07 v=2
15 Ils V07 v=3
16 V08 v=2
16 leur V09 v=0
16 levez-vous V13 v=1
16 sacrifiez V06 v=1
16 rasez-vous V12 v=0
17 V07 v=0 dark=.1
18 V09 v=2
18 Trois V13 v=2
19 V07 v=4 dark=.25
20 V09 v=1
20 lui V10 v=1
21 V10 v=2
21 Elle*2 V09 v=3 bloom=solution
22 V10 v=0 bloom=sors
22 Ne V13 v=0
22 Sacrifie V06 v=2
22 appelle V12 v=1
23 V09 v=4
24 V10 v=5 bloom=sort
24 Il*2 V13 v=1
24 Il*3 V06 v=0
24 Il*4 V12 v=2
25 V07 v=1
25 ils V11 v=0 bloom=lèvent
26 V06 v=3
26 Ils*2 OBJ anim=slide
26 Ils*3 V11 v=1 shake=pressent
26 qu'ils V11 v=2
27 V02 v=0
27 sans V04 v=0
28 V07 v=2
28 elle V10 v=0 bloom=mots
'''
