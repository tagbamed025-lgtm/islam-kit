ID = 'COMP-16-umayr'; TAG = "'UMAYR IBN AL-HUMÂM · <b>BADR</b>"
TITLE = "Il jette ses dattes : la vie est trop longue – 'Umayr ibn al-Humâm"
LEAD = 0.2; RETAIN_HOLD = 1.4; SUB_CARD = 2.4   # lot du 25/12/2026 : 45 s maximum
THUMB = {'img': 'dattes-main', 'cut': True, 'tag': "'UMAYR IBN AL-HUMÂM · BADR", 'L1': "IL N'A MÊME", 'L1b': 'PAS FINI', 'L2': 'SES DATTES.', 's1': 170, 's2': 190}
SCENES = [{'at': 0, 'img': 'dattes-main', 'cut': True, 'blocks': [('c', "Il n'a même pas fini"), ('A', 'SES DATTES.', 190)]},
 {'at': 1, 'img': 'bouclier-epee', 'cut': True, 'blocks': [('c', "C'est le jour"), ('A', 'DE BADR.', 210)]},
 {'at': 2,
  'kind': 'card',
  'src': 'SAHÎH MUSLIM 1901',
  'blocks': [('i', 'LE PROPHÈTE ﷺ DIT :'), ('c', '« Levez-vous vers'), ('A', 'UN PARADIS', 170), ('c', 'large comme les cieux et la terre. »')]},
 {'at': 3, 'kind': 'text', 'blocks': [('a', "'UMAYR IBN AL-HUMÂM", 100), ('c', 'espère en faire partie. Il entend :'), ('A', '« TU EN FAIS PARTIE. »', 120)]},
 {'at': 5, 'img': 'dattes-main', 'cut': True, 'blocks': [('c', 'Il sort quelques dattes, commence à manger…')]},
 {'at': (5, 'puis'),
  'kind': 'card',
  'src': 'SAHÎH MUSLIM 1901',
  'blocks': [('i', 'PUIS DIT :'), ('c', "« Si je vis jusqu'à finir ces dattes,"), ('a', "C'EST UNE", 130), ('A', 'LONGUE VIE. »', 160)]},
 {'at': 6, 'img': 'dattes-sol', 'cut': True, 'blocks': [('A', 'IL LES JETTE,', 160), ('c', "s'avance, et tombe ce jour-là.")]},
 {'at': 7, 'kind': 'night', 'blocks': [('c', 'Nous, on remet le bien'), ('G', 'À DEMAIN.', 220)]},
 {'at': 8, 'kind': 'retient', 'img': 'dattes-sol', 'cut': True, 'src': 'SAHÎH MUSLIM 1901', 'blocks': [('c', 'Lui…', 100), ('A', "N'A PAS ATTENDU.", 150)]}]
