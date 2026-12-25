ID = 'COMP-11-hudhayfa'; TAG = 'HUDHAYFA · <b>BATAILLE DU FOSSÉ</b>'
TITLE = 'Seul vers le camp ennemi, une nuit glaciale – Hudhayfa'
LEAD = 0.2; RETAIN_HOLD = 1.4; SUB_CARD = 2.4   # lot du 25/12/2026 : 45 s maximum
THUMB = {'img': 'tente-vent', 'cut': True, 'tag': 'HUDHAYFA', 'L1': 'PERSONNE NE', 'L1b': 'SE LÈVE…', 'L2': 'SAUF LUI.', 's1': 170, 's2': 190}
SCENES = [{'at': 0, 'kind': 'night', 'blocks': [('a', 'UNE NUIT', 150), ('G', 'GLACIALE.', 220), ('c', 'Un vent violent.', 84)]},
 {'at': 2, 'kind': 'text', 'blocks': [('a', 'ET PERSONNE', 150), ('A', 'NE SE LÈVE.', 190)]},
 {'at': 3, 'img': 'tente-vent', 'cut': True, 'blocks': [('c', "C'est la bataille"), ('A', 'DU FOSSÉ.', 190)]},
 {'at': 4, 'kind': 'text', 'blocks': [('A', 'TROIS FOIS,', 190), ('c', 'le Prophète ﷺ demande qui ira'), ('a', "OBSERVER L'ENNEMI.", 120)]},
 {'at': 5, 'kind': 'night', 'blocks': [('G', 'SILENCE.', 220)]},
 {'at': 6, 'kind': 'card', 'src': 'SAHÎH MUSLIM 1788', 'blocks': [('i', 'ALORS IL DIT :'), ('c', '« Lève-toi,'), ('A', 'HUDHAYFA. »', 180)]},
 {'at': 7, 'img': 'manteau', 'cut': True, 'blocks': [('c', 'Il part… et ne sent plus'), ('A', 'LE FROID.', 190)]},
 {'at': 8, 'img': 'feu-camp', 'cut': True, 'blocks': [('c', 'Il aperçoit'), ('a', 'LE CHEF ENNEMI,', 140)]},
 {'at': (8, 'place'), 'img': 'arc', 'cut': True, 'blocks': [('c', 'place une flèche sur son arc…')]},
 {'at': (8, 'puis'), 'kind': 'text', 'blocks': [('c', "puis se rappelle l'ordre :"), ('a', 'NE PAS LES', 140), ('A', 'PROVOQUER.', 190), ('c', 'Il ne tire pas.', 84)]},
 {'at': 10,
  'kind': 'retient',
  'img': 'arc',
  'cut': True,
  'src': 'SAHÎH MUSLIM 1788',
  'blocks': [('c', "Le courage, c'est d'y aller…"), ('a', 'LA FOI,', 150), ('A', "C'EST D'OBÉIR.", 170)]}]
