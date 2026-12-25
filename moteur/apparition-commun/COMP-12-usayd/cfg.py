ID = 'COMP-12-usayd'; TAG = 'USAYD IBN HUDAYR · <b>MÉDINE</b>'
TITLE = "Il récite le Coran la nuit… et son cheval s'affole – Usayd ibn Hudayr"
LEAD = 0.2; RETAIN_HOLD = 1.4; SUB_CARD = 2.4   # lot du 25/12/2026 : 45 s maximum
THUMB = {'img': 'cheval', 'cut': True, 'tag': 'USAYD IBN HUDAYR', 'L1': 'IL RÉCITE,', 'L1b': 'SON CHEVAL', 'L2': "S'AFFOLE.", 's1': 170, 's2': 190}
SCENES = [{'at': 0, 'kind': 'night', 'blocks': [('c', 'En pleine nuit, il récite'), ('a', 'LE CORAN…', 180)]},
 {'at': (0, 'et'), 'img': 'cheval', 'cut': True, 'blocks': [('c', 'et son cheval'), ('A', "S'AFFOLE.", 210)]},
 {'at': 1, 'img': 'livre-lumiere', 'cut': True, 'blocks': [('A', 'USAYD IBN HUDAYR', 130), ('c', 'récite la sourate Al-Baqara.')]},
 {'at': 2, 'img': 'cheval', 'cut': True, 'blocks': [('a', 'LE CHEVAL', 130), ('A', "S'AGITE.", 200)]},
 {'at': 3, 'kind': 'text', 'blocks': [('c', 'Il se tait :'), ('A', 'LE CHEVAL SE CALME.', 130)]},
 {'at': 4, 'kind': 'text', 'blocks': [('c', 'Il reprend :'), ('a', 'LE CHEVAL', 150), ('A', "S'AGITE ENCORE.", 150)]},
 {'at': 5,
  'kind': 'night',
  'img': 'nuage-lampes',
  'br': 1.15,
  'blocks': [('c', 'Il lève la tête… et voit comme'), ('a', 'UN NUAGE,', 150), ('G', 'REMPLI DE LAMPES.', 130)],
  'big': 2},
 {'at': 6, 'kind': 'text', 'blocks': [('c', 'Au matin, il raconte tout'), ('a', 'AU PROPHÈTE ﷺ,', 130)]},
 {'at': (6, 'qui'),
  'kind': 'card',
  'src': 'SAHÎH AL-BUKHÂRÎ 5018',
  'blocks': [('i', 'QUI LUI DIT :'), ('c', '« Ce sont'), ('A', 'LES ANGES.', 190), ('c', 'Ils se sont approchés pour ta voix. »')]},
 {'at': 7,
  'kind': 'retient',
  'img': 'livre-lumiere',
  'cut': True,
  'src': 'SAHÎH AL-BUKHÂRÎ 5018',
  'blocks': [('c', 'La prochaine fois que tu ouvres le Coran…'), ('a', 'PENSE À', 150), ('A', 'CETTE NUIT.', 180)]}]
