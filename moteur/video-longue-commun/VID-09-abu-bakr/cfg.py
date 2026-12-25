ID = 'VID-09-abu-bakr'
TITLE_TXT = "S'ils regardent sous leurs pieds, ils nous verront… – Abû Bakr as-Siddîq"
H = {'TAG': '09', 'NAME': "ABÛ BAKR AS-SIDDÎQ", 'NSIZE': 185, 'AR': 'أَبُو بَكْرٍ الصِّدِّيقُ', 'END_BG': 'V03',
     'SOURCES': 'Sahîh al-Bukhârî · 3653<br>Sahîh al-Bukhârî · 3615<br>Coran · 9:40 <span style="color:var(--gold)">(trad. Hamidullah)</span>'}
TH = {'IMG': 'V01', 'PH': '40% 50%', 'PV': '44% 50%', 'L1': 'SOUS LEURS PIEDS…', 'L2': 'ILS SONT CACHÉS'}
# ---- plans ----
CHAP_AFTER = {4: 'I', 8: 'II', 17: 'III', 24: 'IV'}
NAMES = {'I': 'LA GROTTE', 'II': 'LA ROUTE', 'III': 'LE CAVALIER', 'IV': 'CE QUI RESTE'}
HOOK_LINE = 1
TITLE_CFG = {'mode': 'words', 'line': 2, 'h': 'Voici', 'n': 'Abû', 'end': 'as-Siddîq'}
EXTRA = [(2, None, 2.2), (7, None, 1.4), (20, None, 1.2)]
QURAN = [{'line': 8, 'dur': 14.29, 'ref': 'CORAN · AT-TAWBA · 9:40', 'ar': 'ثَانِيَ ٱثۡنَيۡنِ إِذۡ هُمَا فِي ٱلۡغَارِ إِذۡ يَقُولُ لِصَٰحِبِهِۦ لَا تَحۡزَنۡ إِنَّ ٱللَّهَ مَعَنَا', 'fr': "« … deuxième de deux. Quand ils étaient dans la grotte et qu'il disait à son compagnon : “Ne t'afflige pas, car Allah est avec nous.” … »", 'rec': 'Mishary Alafasy', 'audio': 'audio/recit.wav'}]
AFTER_QURAN = [('V06', [.45, .50, 1.0, .45, .48, 1.2], {'dust': .5})]
QUIET = [(26, 'Ne')]
SRC = [(5, 7, 'SAHÎH AL-BUKHÂRÎ · 3653'), (9, 22, 'SAHÎH AL-BUKHÂRÎ · 3615'), (23, 24, 'SAHÎH AL-BUKHÂRÎ · 3615'), (26, 26, 'CORAN · 9:40')]
KEY = {'grotte', 'pas', 'yeux…', 'yeux', 'verront', 'verrait', "l'hégire", 'pieds', 'allah', 'troisième', 'garde', 'rocher', 'dormir', 'lait', 'éveillé',
       'satisfait', 'cavalier', 'rattrapés', 'ventre', 'sauvé', 'parole', 'demi-tour', 'veille', 'coran', 'boire', 'midi'}
BAND = {1: 'ils', 6: 'il', 12: 'il', 19: 'on', 21: "jusqu'au", 24: 'leur'}
def shots():
    sh(0,                       'V05', [.60, .50, 1.0, .62, .48, 1.2], {'dust': .8, 'bloom': [.75, .12, 1.2]})
    sh(wt(0, 'Dehors') - .2,    'V01', [.50, .50, 1.0, .50, .60, 1.2], {'dust': .4})
    sh(wt(0, 'Ceux') - .2,      'V04', [.60, .40, 1.05, .68, .30, 1.35], {'flicker': [.55, .43]})
    sh(ls(1) - .2,              'V01', [.45, .65, 1.35, .45, .72, 1.75], {'shake': wt(1, 'verront')})
    sh(pz(1) + .2,              'V03', [.60, .40, 1.25, .62, .32, 1.08], {'dark': .5, 'dust': .4})
    sh(pz(2) + 1.6,             'V02', [.45, .55, 1.0, .55, .50, 1.22], {'dust': .3})
    sh(wt(3, "C'est") - .2,     'V06', [.45, .55, 1.05, .50, .50, 1.25], {'dust': .5})
    sh(ls(4) - .2,              'V06', [.62, .55, 1.4, .55, .50, 1.6], {'dust': .5})
    sh(pz(4) + .1,              'V03', [.55, .50, 1.0, .70, .28, 1.45], {'dust': .4})
    sh(wt(5, 'Leurs') - .2,     'V04', [.50, .50, 1.05, .62, .35, 1.4], {'flicker': [.55, .43]})
    sh(ls(6) - .2,              'V05', [.35, .50, 1.15, .45, .50, 1.35], {'dark': .2, 'dust': .7})
    sh(wt(6, 'regardait') - .2, 'V01', [.50, .60, 1.2, .50, .70, 1.65], {'shake': wt(6, 'verrait')})
    sh(ls(7) - .2,              'V05', [.55, .55, 1.0, .65, .45, 1.2], {'dust': .8})
    sh(wt(7, 'que') - .25,      'V05', [.72, .45, 1.35, .74, .38, 1.6], {'dust': .9, 'bloom': [.76, .10, wt(7, 'Allah')]})
    sh(ls(8) - .2,              'V03', [.40, .40, 1.1, .35, .32, 1.3], {'dust': .5, 'bloom': [.24, .13, wt(8, 'Coran')]})
    sh(wt(9, 'Puis') - .2,      'V15', [.62, .45, 1.25, .68, .40, 1.4], {'bloom': [.72, .18, wt(9, 'Puis') + .4]})
    sh(wt(9, "jusqu'à") - .2,   'V07', [.82, .42, 1.6, .80, .30, 1.45], {'bloom': [.73, .05, wt(9, 'midi')], 'dust': .4})
    sh(ls(10) - .2,             'V08', [.50, .50, 1.0, .58, .48, 1.2], {'dust': .5})
    sh(ls(11) - .2,             'V08', [.72, .65, 1.35, .74, .72, 1.6], {'dust': .4})
    sh(wt(11, 'pour') - .2,     'V08', [.64, .78, 1.7, .70, .80, 1.5], {'dust': .4, 'dark': .1})
    sh(ls(12) - .2,             'V09', [.50, .50, 1.0, .36, .45, 1.4], {'dust': .6})
    sh(ls(13) - .2,             'V10', [.50, .50, 1.05, .45, .50, 1.25], {'dust': .6})
    sh(ls(14) - .2,             'V10', [.62, .62, 1.35, .66, .62, 1.6], {'dust': .5})
    sh(ls(15) - .2,             'CUT', None, {'obj': 'OBJ', 'anim': 'rise', 'w': 760, 'y': 430})
    sh(wt(15, 'Abû') - .2,      'V11', [.50, .55, 1.05, .48, .50, 1.35], {'dust': .3})
    sh(ls(16) - .2,             'V08', [.40, .55, 1.15, .55, .60, 1.35], {'dust': .5})
    sh(wt(16, 'Mais') - .2,     'V08', [.42, .30, 1.6, .45, .25, 1.4], {'bloom': [.42, .20, wt(16, 'éveillé')], 'dust': .5})
    sh(ls(17) - .2,             'CUT', None, {'obj': 'OBJ', 'anim': 'slide', 'w': 900, 'y': 430})
    sh(wt(17, "jusqu'à") - .2,  'V09', [.62, .40, 1.25, .75, .30, 1.45], {'bloom': [.76, .34, wt(17, 'satisfait')], 'dust': .5})
    sh(pz(17) + .1,             'V06', [.60, .55, 1.0, .55, .50, 1.2], {'dust': .5})
    sh(wt(18, 'Mais') - .2,     'V12', [.55, .50, 1.0, .65, .45, 1.25], {'dust': .7})
    sh(wt(18, 'Surâqa') - .25,  'V12', [.66, .40, 1.5, .68, .38, 1.75], {'dust': .7})
    sh(ls(19) - .2,             'V12', [.62, .62, 1.6, .66, .55, 1.3], {'dust': .7, 'shake': wt(19, 'rattrapés')})
    sh(ls(20) - .2,             'V06', [.40, .35, 1.3, .35, .28, 1.5], {'dust': .5})
    sh(wt(20, 'Ne') - .3,       'V15', [.60, .50, 1.05, .68, .38, 1.35], {'bloom': [.72, .18, wt(20, 'Allah')], 'dust': .6})
    sh(ls(21) - .2,             'V09', [.70, .28, 1.5, .74, .25, 1.7], {'bloom': [.76, .34, ls(21) + .4]})
    sh(wt(21, 'Et') - .2,       'V13', [.50, .50, 1.0, .48, .52, 1.25], {'dust': .8})
    sh(wt(21, "jusqu'au") - .3, 'V13', [.45, .70, 1.4, .47, .74, 1.75], {'dust': .8, 'shake': wt(21, 'ventre')})
    sh(ls(22) - .2,             'V13', [.35, .45, 1.45, .35, .42, 1.65], {'dust': .7})
    sh(wt(22, 'En') - .2,       'V14', [.35, .50, 1.25, .25, .52, 1.55], {'dust': .7})
    sh(ls(23) - .2,             'V15', [.70, .30, 1.4, .72, .25, 1.6], {'bloom': [.72, .18, ls(23) + 1], 'dust': .5})
    sh(wt(23, 'Surâqa') - .2,   'V13', [.50, .55, 1.3, .50, .48, 1.05], {'bloom': [.60, .10, wt(23, 'sauvé')], 'dust': .7})
    sh(ls(24) - .2,             'V14', [.55, .50, 1.0, .58, .45, 1.2], {'dust': .7})
    sh(wt(24, 'Et', 2) - .2,    'V14', [.25, .55, 1.6, .22, .55, 1.35], {'dust': .8})
    sh(pz(24) + .1,             'V05', [.60, .50, 1.1, .65, .45, 1.3], {'dust': .8})
    sh(wt(25, 'Une', 2) - .2,   'V06', [.50, .55, 1.1, .50, .50, 1.3], {'dust': .5})
    sh([x[1] for x in W[25] if x[0]=='Un'][0] - .2, 'V09', [.45, .48, 1.1, .33, .42, 1.5], {'dust': .6})
    sh(ls(26) - .2,             'V15', [.55, .50, 1.0, .60, .46, 1.12], {'dust': .5})
    sh(wt(26, 'Ne') - .4,       'V15', [.62, .45, 1.15, .70, .34, 1.45], {'bloom': [.72, .18, wt(26, 'Allah')], 'dust': .7})
