ID = 'COMP-20-thabit'; TAG = 'THÂBIT IBN QAYS · <b>MÉDINE</b>'
TITLE = "Il s'enferme chez lui, persuadé d'être perdu – Thâbit ibn Qays"
LEAD = 0.2; RETAIN_HOLD = 1.4; SUB_CARD = 2.4   # lot du 25/12/2026 : 45 s maximum
THUMB = {'img': 'porte-fermee', 'cut': True, 'tag': 'THÂBIT IBN QAYS', 'L1': 'PERSUADÉ', 'L1b': "D'ÊTRE PERDU…", 'L2': "IL S'ENFERME.", 's1': 170, 's2': 190}
SCENES = [{'at': 0, 'img': 'porte-fermee', 'cut': True, 'blocks': [('c', "Il s'est enfermé chez lui, tête baissée,"), ('a', "PERSUADÉ D'ÊTRE", 120), ('A', 'PERDU.', 220)]},
 {'at': 1, 'img': 'bougie', 'cut': True, 'blocks': [('A', 'THÂBIT IBN QAYS', 140), ('c', 'élevait la voix plus haut que celle du Prophète ﷺ.')]},
 {'at': 2, 'kind': 'night', 'blocks': [('c', 'Alors il en est sûr :'), ('a', 'IL EST DES GENS', 130), ('G', 'DU FEU.', 250)]},
 {'at': 3, 'kind': 'text', 'blocks': [('c', 'Mais le Prophète remarque'), ('A', 'SON ABSENCE…', 170)]},
 {'at': (3, 'et'),
  'kind': 'card',
  'src': 'SAHÎH AL-BUKHÂRÎ 4846',
  'blocks': [('i', 'ET LUI FAIT DIRE :'), ('c', "« Tu n'es pas des gens du Feu."), ('a', 'TU ES DES GENS', 120), ('A', 'DU PARADIS. »', 160)],
  'flash': False},
 {'at': 4, 'kind': 'text', 'blocks': [('a', 'REGRETTE', 180), ('c', 'tes fautes, oui.', 90)]},
 {'at': 5,
  'kind': 'retient',
  'img': 'porte-lumiere',
  'cut': True,
  'src': 'SAHÎH AL-BUKHÂRÎ 4846',
  'blocks': [('a', 'MAIS NE DÉSESPÈRE', 110), ('A', 'JAMAIS…', 200), ('c', "de la miséricorde d'Allah.")]}]
