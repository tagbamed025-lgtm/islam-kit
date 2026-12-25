import os,shutil,pprint
F="que la paix et le salut d'Allah soient sur lui"; AR="sallallahou alayhi "
B='SAHÎH AL-BUKHÂRÎ '; M='SAHÎH MUSLIM '
def o(at,img,*b,**k): return dict(at=at,img=img,cut=True,blocks=list(b),**k)
def n(at,*b,**k): return dict(at=at,kind='night',blocks=list(b),**k)
def t(at,*b,**k): return dict(at=at,kind='text',blocks=list(b),**k)
def q(at,img,src,*b,**k): return dict(at=at,kind='card',src=src,blocks=list(b),**({'img':img,'cut':True} if img else {}),**k)
def r(at,img,src,*b): return dict(at=at,kind='retient',img=img,cut=True,src=src,blocks=list(b))
X={}
X['COMP-07-sad-muadh']=dict(tag="SA'D IBN MU'ÂDH · <b>MÉDINE</b>",title="À sa mort, le Trône d'Allah a tremblé – Sa'd ibn Mu'âdh",
 th=('tente',"SA'D IBN MU'ÂDH","À SA MORT,","LE TRÔNE","A TREMBLÉ."),
 s=f"""À la mort de cet homme… le Trône d'Allah a tremblé.
Sa'd ibn Mu'âdh est blessé à la bataille du Fossé.
Le Prophète {AR}{F} lui fait dresser une tente dans la mosquée, pour le visiter de près.
C'est là que Sa'd meurt.
Et le Prophète {AR}annonce : « Le Trône du Tout-Miséricordieux a tremblé à la mort de Sa'd ibn Mu'âdh. »
Ta valeur, ce n'est pas ce que les gens voient… c'est ce qu'Allah sait de toi.""",
 sc=[n(0,('c','À la mort de cet homme…',84),('a',"LE TRÔNE D'ALLAH",130),('G','A TREMBLÉ.',220),big=2),
 o(1,'fleche',('A',"SA'D IBN MU'ÂDH",130),('c','est blessé à la bataille du Fossé.')),
 o(2,'mosquee-palmes',('c','Le Prophète ﷺ lui fait dresser'),('A','UNE TENTE',170),('a','DANS LA MOSQUÉE,',110)),
 o((2,'pour'),'tente',('c','pour le visiter'),('A','DE PRÈS.',190)),
 n(3,('c',"C'est là que Sa'd"),('G','MEURT.',220)),
 q(4,None,B+'3803',('i','LE PROPHÈTE ﷺ ANNONCE :'),('c','« Le Trône du Tout-Miséricordieux'),('A','A TREMBLÉ',150),('c',"à la mort de Sa'd ibn Mu'âdh. »"),flash=False),
 r(5,'tente',B+'3803 ET 463',('c',"Ta valeur, ce n'est pas ce que les gens voient…"),('a',"C'EST CE QU'ALLAH",100),('A','SAIT DE TOI.',170))])
X['COMP-08-abderrahman']=dict(tag="'ABD AR-RAHMÂN IBN 'AWF · <b>MÉDINE</b>",title="On lui offre la moitié d'une fortune… il refuse – 'Abd ar-Rahmân ibn 'Awf",
 th=('deux-tas',"'ABD AR-RAHMÂN IBN 'AWF","LA MOITIÉ","D'UNE FORTUNE…","IL REFUSE."),
 s=f"""On lui offre la moitié d'une fortune… et il ne la prend pas.
'Abd ar-Rahmân ibn 'Awf vient d'arriver à Médine.
Le Prophète {AR}{F} lui donne un frère : Sa'd, un homme très riche.
Sa'd lui propose de partager ses biens en deux.
Il répond : « Qu'Allah te bénisse dans ta famille et dans tes biens. Où est votre marché ? »
Il y va, il gagne un peu, et il y retourne, matin après matin.
Il n'a pas demandé qu'on le porte… il a demandé où travailler.""",
 sc=[o(0,'deux-tas',('c','On lui offre la moitié'),('a',"D'UNE FORTUNE…",140),('A','ET IL NE LA PREND PAS.',120)),
 o(1,'sandales',('a',"'ABD AR-RAHMÂN IBN 'AWF",90),('c',"vient d'arriver"),('A','À MÉDINE.',180)),
 t(2,('c','Le Prophète ﷺ lui donne'),('A','UN FRÈRE :',200),('a',"SA'D, UN HOMME TRÈS RICHE.",90)),
 o(3,'bourse',('c',"Sa'd lui propose de partager ses biens"),('A','EN DEUX.',200)),
 q(4,None,B+'3780',('i','IL RÉPOND :'),('c',"« Qu'Allah te bénisse dans ta famille et dans tes biens."),('A','OÙ EST VOTRE MARCHÉ ? »',110)),
 o(5,'etal',('c','Il y va, il gagne un peu,')),
 o((5,'et'),'fromage-beurre',('c','et il y retourne,'),('A','MATIN APRÈS MATIN.',120)),
 r(6,'etal',B+'3780',('c',"Il n'a pas demandé qu'on le porte…"),('a','IL A DEMANDÉ',130),('A','OÙ TRAVAILLER.',170))])
X['COMP-09-talha']=dict(tag="TALHA · <b>UHUD</b>",title="Il a protégé le Prophète ﷺ avec sa propre main – Talha",
 th=('main-bandee',"TALHA · UHUD","CETTE MAIN A","PROTÉGÉ","LE PROPHÈTE ﷺ"),
 s=f"""Cette main était paralysée.
Et c'était une main d'honneur.
Elle appartenait à Talha ibn 'Ubaydillâh.
Le jour d'Uhud, en plein combat, il s'en sert pour protéger le Prophète {F}.
Des années plus tard, un homme nommé Qays la voit de ses yeux.
Il raconte : « J'ai vu la main de Talha, paralysée. Avec elle, il avait protégé le Prophète, le jour d'Uhud. »
Et toi… qu'es-tu prêt à donner pour ta foi ?""",
 sc=[o(0,'main-bandee',('c','Cette main était'),('A','PARALYSÉE.',190)),
 t(1,('c',"Et c'était une main"),('A',"D'HONNEUR.",220)),
 n(2,('c','Elle appartenait à'),('G','TALHA',260),('a',"IBN 'UBAYDILLÂH.",110),big=1),
 o(3,'mont-uhud',('a',"LE JOUR D'UHUD,",130),('c','en plein combat,')),
 o((3,'il'),'bouclier-fleches',("c","il s'en sert pour"),('A','PROTÉGER',190),('c','le Prophète ﷺ.')),
 t(4,('c','Des années plus tard, un homme nommé Qays'),('a','LA VOIT',170),('A','DE SES YEUX.',170)),
 q(5,None,B+'4063',('i','IL RACONTE :'),('c',"« J'ai vu la main de Talha,"),('A','PARALYSÉE.',170),('c',"Avec elle, il avait protégé le Prophète, le jour d'Uhud. »")),
 r(6,'main-bandee',B+'4063 ET 3724',('c',"Et toi… qu'es-tu prêt à"),('a','DONNER',170),('A','POUR TA FOI ?',160))])
X['COMP-10-khubayb']=dict(tag="KHUBAYB IBN 'ADÎ · <b>LA MECQUE</b>",title="Avant d'être exécuté, il demande deux rak'as – Khubayb ibn 'Adî",
 th=('chaines',"KHUBAYB IBN 'ADÎ","SA DERNIÈRE","DEMANDE :","PRIER."),
 s="""Il va être exécuté… et il demande à prier.
Khubayb ibn 'Adî est prisonnier à La Mecque, enchaîné.
Une femme dira : « Par Allah, je n'ai jamais vu un prisonnier meilleur que Khubayb. »
Un jour, elle le voit manger du raisin… alors qu'il n'y a aucun fruit à La Mecque.
Puis vient le dernier jour.
On lui accorde deux rak'as.
Il prie, et dit : « Si vous n'alliez pas croire que j'ai peur, j'aurais prolongé. »
Sa dernière demande… c'était une prière.""",
 sc=[n(0,('c','Il va être'),('a','EXÉCUTÉ…',200),('c','et il demande'),('G','À PRIER.',240),big=3),
 o(1,'chaines',('A',"KHUBAYB IBN 'ADÎ",130),('c','est prisonnier à La Mecque, enchaîné.')),
 q(2,None,B+'3045',('i','UNE FEMME DIRA :'),('c',"« Par Allah, je n'ai jamais vu"),('a','UN PRISONNIER',120),('A','MEILLEUR',170),('c','que Khubayb. »')),
 o(3,'raisin',('c','Un jour, elle le voit manger'),('A','DU RAISIN…',180)),
 t((3,'alors'),('c',"alors qu'il n'y a"),('A','AUCUN FRUIT',190),('a','À LA MECQUE.',140)),
 n(4,('c','Puis vient'),('G','LE DERNIER JOUR.',150)),
 o(5,'natte',('c','On lui accorde'),('A',"DEUX RAK'AS.",170)),
 q(6,None,B+'3045',('i','IL PRIE, ET DIT :'),('c',"« Si vous n'alliez pas croire que j'ai peur,"),('A',"J'AURAIS",170),('A','PROLONGÉ. »',170)),
 r(7,'natte',B+'3045',('c','Sa dernière demande…'),('a',"C'ÉTAIT",150),('A','UNE PRIÈRE.',190))])
X['COMP-11-hudhayfa']=dict(tag="HUDHAYFA · <b>BATAILLE DU FOSSÉ</b>",title="Seul vers le camp ennemi, une nuit glaciale – Hudhayfa",
 th=('tente-vent',"HUDHAYFA","PERSONNE NE","SE LÈVE…","SAUF LUI."),
 s=f"""Une nuit glaciale.
Un vent violent.
Et personne ne se lève.
C'est la bataille du Fossé.
Trois fois, le Prophète {F} demande qui ira observer l'ennemi.
Silence.
Alors il dit : « Lève-toi, Hudhayfa. »
Il part… et ne sent plus le froid.
Il aperçoit le chef ennemi, place une flèche sur son arc… puis se rappelle l'ordre : ne pas les provoquer.
Il ne tire pas.
Le courage, c'est d'y aller… la foi, c'est d'obéir.""",
 sc=[n(0,('a','UNE NUIT',150),('G','GLACIALE.',220),('c','Un vent violent.',84)),
 t(2,('a','ET PERSONNE',150),('A','NE SE LÈVE.',190)),
 o(3,'tente-vent',('c',"C'est la bataille"),('A','DU FOSSÉ.',190)),
 t(4,('A','TROIS FOIS,',190),('c','le Prophète ﷺ demande qui ira'),('a',"OBSERVER L'ENNEMI.",120)),
 n(5,('G','SILENCE.',220)),
 q(6,None,M+'1788',('i','ALORS IL DIT :'),('c','« Lève-toi,'),('A','HUDHAYFA. »',180)),
 o(7,'manteau',('c','Il part… et ne sent plus'),('A','LE FROID.',190)),
 o(8,'feu-camp',('c','Il aperçoit'),('a','LE CHEF ENNEMI,',140)),
 o((8,'place'),'arc',('c','place une flèche sur son arc…')),
 t((8,'puis'),('c',"puis se rappelle l'ordre :"),('a','NE PAS LES',140),('A','PROVOQUER.',190),('c','Il ne tire pas.',84)),
 r(10,'arc',M+'1788',('c',"Le courage, c'est d'y aller…"),('a','LA FOI,',150),('A',"C'EST D'OBÉIR.",170))])
X['COMP-12-usayd']=dict(tag="USAYD IBN HUDAYR · <b>MÉDINE</b>",title="Il récite le Coran la nuit… et son cheval s'affole – Usayd ibn Hudayr",
 th=('cheval',"USAYD IBN HUDAYR","IL RÉCITE,","SON CHEVAL","S'AFFOLE."),
 s=f"""En pleine nuit, il récite le Coran… et son cheval s'affole.
Usayd ibn Hudayr récite la sourate Al-Baqara.
Le cheval s'agite.
Il se tait : le cheval se calme.
Il reprend : le cheval s'agite encore.
Il lève la tête… et voit comme un nuage, rempli de lampes.
Au matin, il raconte tout au Prophète {F}, qui lui dit : « Ce sont les anges. Ils se sont approchés pour ta voix. »
La prochaine fois que tu ouvres le Coran… pense à cette nuit.""",
 sc=[n(0,('c','En pleine nuit, il récite'),('a','LE CORAN…',180)),
 o((0,'et'),'cheval',('c','et son cheval'),('A',"S'AFFOLE.",210)),
 o(1,'livre-lumiere',('A','USAYD IBN HUDAYR',130),('c','récite la sourate Al-Baqara.')),
 o(2,'cheval',('a','LE CHEVAL',130),('A',"S'AGITE.",200)),
 t(3,('c','Il se tait :'),('A','LE CHEVAL SE CALME.',130)),
 t(4,('c','Il reprend :'),('a','LE CHEVAL',150),('A',"S'AGITE ENCORE.",150)),
 dict(at=5,kind='night',img='nuage-lampes',br=1.15,blocks=[('c','Il lève la tête… et voit comme'),('a','UN NUAGE,',150),('G','REMPLI DE LAMPES.',130)],big=2),
 t(6,('c','Au matin, il raconte tout'),('a','AU PROPHÈTE ﷺ,',130)),
 q((6,'qui'),None,B+'5018',('i','QUI LUI DIT :'),('c','« Ce sont'),('A','LES ANGES.',190),('c','Ils se sont approchés pour ta voix. »')),
 r(7,'livre-lumiere',B+'5018',('c','La prochaine fois que tu ouvres le Coran…'),('a','PENSE À',150),('A','CETTE NUIT.',180))])
X['COMP-13-ubayy']=dict(tag="UBAYY IBN KA'B · <b>MÉDINE</b>",title="Allah l'a cité par son nom… et il a pleuré – Ubayy ibn Ka'b",
 th=('parchemin',"UBAYY IBN KA'B","ALLAH A","CITÉ SON NOM…","IL A PLEURÉ."),
 s=f"""Imagine qu'Allah ait cité ton nom.
C'est arrivé à Ubayy ibn Ka'b.
Un jour, le Prophète {AR}{F} lui dit : « Allah m'a ordonné de te réciter » le début de la sourate Al-Bayyina.
Ubayy demande : « Il m'a nommé ? »
La réponse tient en un mot : « Oui. »
Alors Ubayy se met à pleurer.
Toi aussi, Allah te connaît.
Il t'entend.
Ce soir, quand tu prieras… souviens-toi de ça.""",
 sc=[t(0,('c',"Imagine qu'Allah",90),('a','AIT CITÉ',170),('A','TON NOM.',240)),
 o(1,'calame',('c',"C'est arrivé à"),('A',"UBAYY IBN KA'B.",150)),
 q(2,None,B+'3809',('i','LE PROPHÈTE ﷺ LUI DIT :'),('c',"« Allah m'a ordonné"),('A','DE TE RÉCITER »',140),('c','le début de la sourate Al-Bayyina.')),
 o(3,'parchemin',('c','Ubayy demande :'),('A',"« IL M'A NOMMÉ ? »",140)),
 n(4,('c','La réponse tient en un mot :'),('G','« OUI. »',300),big=1),
 t(5,('c','Alors Ubayy se met'),('A','À PLEURER.',210)),
 o(6,'tapis',('c','Toi aussi, Allah'),('a','TE CONNAÎT.',160),('A',"IL T'ENTEND.",180)),
 r(8,'mains-ciel',B+'3809',('c','Ce soir, quand tu prieras…'),('a','SOUVIENS-TOI',140),('A','DE ÇA.',190))])
X['COMP-14-ukkacha']=dict(tag="'UKKÂCHA IBN MIHSAN · <b>MÉDINE</b>",title="70 000 entreront au Paradis sans compte… il a osé demander – 'Ukkâcha",
 th=('porte-jardin',"'UKKÂCHA IBN MIHSAN","70 000 AU","PARADIS…","IL DEMANDE."),
 s=f"""Soixante-dix mille personnes entreront au Paradis… sans rendre de compte.
Le Prophète {F} l'annonce.
Tous se demandent qui elles sont.
Il décrit ces gens, et termine ainsi : « et ils placent leur confiance en leur Seigneur. »
'Ukkâcha ibn Mihsan demande : « Suis-je l'un d'eux, ô Messager d'Allah ? »
« Oui. »
Un autre pose la même question.
Réponse : « 'Ukkâcha t'a devancé. »
Quand une porte du bien s'ouvre devant toi… n'attends pas.""",
 sc=[o(0,'porte-jardin',('A','70 000 PERSONNES',130),('c','entreront au Paradis… sans rendre de compte.')),
 t(1,('c',"Le Prophète ﷺ l'annonce."),('a','TOUS SE DEMANDENT',110),('A','QUI ELLES SONT.',150)),
 q(3,None,B+'5705',('i','IL DÉCRIT CES GENS, ET TERMINE AINSI :',24),('c','« et ils placent'),('A','LEUR CONFIANCE',140),('c','en leur Seigneur. »')),
 o(4,'main-levee',('a',"'UKKÂCHA IBN MIHSAN",100),('c','demande :')),
 q((4,'suis'),None,B+'5705',('A',"« SUIS-JE L'UN D'EUX,",110),('c',"ô Messager d'Allah ? »")),
 n(5,('G','« OUI. »',320),big=0),
 t(6,('c','Un autre pose la même question.')),
 q(7,None,B+'5705',('i','RÉPONSE :'),('a',"« 'UKKÂCHA",140),('A',"T'A DEVANCÉ. »",150)),
 r(8,'porte-jardin',B+'5705',('c',"Quand une porte du bien s'ouvre devant toi…"),('A',"N'ATTENDS PAS.",170))])
X['COMP-15-rabia']=dict(tag="RABÎ'A IBN KA'B · <b>MÉDINE</b>",title="« Demande. » Il pouvait tout demander – Rabî'a ibn Ka'b",
 th=('coffre',"RABÎ'A IBN KA'B","IL POUVAIT TOUT","DEMANDER…","IL A CHOISI ÇA."),
 s=f"""« Demande. »
Un seul mot, du Prophète {F}.
Toi, qu'aurais-tu demandé ?
Rabî'a ibn Ka'b passait la nuit auprès de lui, et lui apportait l'eau de ses ablutions.
Il répond : « Je te demande d'être avec toi au Paradis. »
« Ou autre chose ? »
« C'est cela. »
Alors il reçoit ce conseil : « Aide-moi donc pour toi-même, en te prosternant beaucoup. »
Tu veux la même chose ?
La réponse est… dans tes prosternations.""",
 sc=[t(0,('A','« DEMANDE. »',230),('c','Un seul mot, du Prophète ﷺ.')),
 o(2,'coffre',('c',"Toi, qu'aurais-tu"),('A','DEMANDÉ ?',200)),
 o(3,'cruche',('A',"RABÎ'A IBN KA'B",140),('c',"passait la nuit auprès de lui, et lui apportait l'eau de ses ablutions.",60)),
 q(4,None,M+'489',('i','IL RÉPOND :'),('c',"« Je te demande d'être"),('a','AVEC TOI',150),('A','AU PARADIS. »',160)),
 t(5,('c','« Ou autre chose ? »',84),('A',"« C'EST CELA. »",170)),
 q(7,None,M+'489',('i','ALORS IL REÇOIT CE CONSEIL :'),('c','« Aide-moi donc pour toi-même, en te'),('a','PROSTERNANT',140),('A','BEAUCOUP. »',170)),
 n(8,('c','Tu veux'),('G','LA MÊME CHOSE ?',160)),
 r(9,'tapis',M+'489',('c','La réponse est…'),('a','DANS TES',140),('A','PROSTERNATIONS.',150))])
X['COMP-16-umayr']=dict(tag="'UMAYR IBN AL-HUMÂM · <b>BADR</b>",title="Il jette ses dattes : la vie est trop longue – 'Umayr ibn al-Humâm",
 th=('dattes-main',"'UMAYR IBN AL-HUMÂM · BADR","IL N'A MÊME","PAS FINI","SES DATTES."),
 s=f"""Il n'a même pas fini ses dattes.
C'est le jour de Badr.
Le Prophète {F} dit : « Levez-vous vers un Paradis large comme les cieux et la terre. »
'Umayr ibn al-Humâm espère en faire partie.
Il entend : « Tu en fais partie. »
Il sort quelques dattes, commence à manger… puis dit : « Si je vis jusqu'à finir ces dattes, c'est une longue vie. »
Il les jette, s'avance, et tombe ce jour-là.
Nous, on remet le bien à demain.
Lui… n'a pas attendu.""",
 sc=[o(0,'dattes-main',('c',"Il n'a même pas fini"),('A','SES DATTES.',190)),
 o(1,'bouclier-epee',('c',"C'est le jour"),('A','DE BADR.',210)),
 q(2,None,M+'1901',('i','LE PROPHÈTE ﷺ DIT :'),('c','« Levez-vous vers'),('A','UN PARADIS',170),('c','large comme les cieux et la terre. »')),
 t(3,('a',"'UMAYR IBN AL-HUMÂM",100),('c','espère en faire partie. Il entend :'),('A','« TU EN FAIS PARTIE. »',120)),
 o(5,'dattes-main',('c','Il sort quelques dattes, commence à manger…')),
 q((5,'puis'),None,M+'1901',('i','PUIS DIT :'),('c',"« Si je vis jusqu'à finir ces dattes,"),('a',"C'EST UNE",130),('A','LONGUE VIE. »',160)),
 o(6,'dattes-sol',('A','IL LES JETTE,',160),('c',"s'avance, et tombe ce jour-là.")),
 n(7,('c','Nous, on remet le bien'),('G','À DEMAIN.',220)),
 r(8,'dattes-sol',M+'1901',('c','Lui…',100),('A',"N'A PAS ATTENDU.",150))])
X['COMP-17-abu-talha']=dict(tag="ABÛ TALHA · <b>MÉDINE</b>",title="Il donne le jardin qu'il aime le plus – Abû Talha",
 th=('palmeraie',"ABÛ TALHA · MÉDINE","SON JARDIN","PRÉFÉRÉ…","IL LE DONNE."),
 s=f"""Il avait un jardin qu'il aimait plus que tout.
Il l'a donné.
C'était la palmeraie d'Abû Talha, en face de la mosquée.
Le Prophète {F} venait y boire.
Puis un verset est révélé :
« Vous n'atteindrez la piété que si vous faites largesses de ce que vous chérissez. »
Alors ce jardin, il en fait une aumône pour Allah, et le partage entre ses proches.
Donner ce qui nous reste, c'est facile.
Donner ce qu'on aime… voilà la piété.""",
 sc=[o(0,'palmeraie',('c',"Il avait un jardin qu'il aimait"),('A','PLUS QUE TOUT.',150)),
 t(1,('c','Il',90),('A',"L'A DONNÉ.",230)),
 o(2,'regime-dattes',('c',"C'était la palmeraie"),('A',"D'ABÛ TALHA,",170),('c','en face de la mosquée.')),
 o(3,'puits',('c','Le Prophète ﷺ'),('a','VENAIT Y BOIRE.',140)),
 t(4,('c','Puis'),('A','UN VERSET',190),('c','est révélé :')),
 q(5,None,'CORAN 3:92 · TRAD. HAMIDULLAH',('c',"« Vous n'atteindrez la (vraie)"),('a','PIÉTÉ',150),('c','que si vous faites largesses de ce que vous'),('a','CHÉRISSEZ. »',150),coran=True),
 o(6,'main-ouverte',('c','Alors ce jardin, il en fait'),('A','UNE AUMÔNE',170),('c','pour Allah, et le partage entre ses proches.')),
 t(7,('c','Donner ce qui nous reste,'),('a',"C'EST FACILE.",170)),
 r(8,'palmeraie',B+'1461 · CORAN 3:92',('a',"DONNER CE QU'ON AIME…",100),('A','VOILÀ LA PIÉTÉ.',150))])
X['COMP-18-khadija']=dict(tag="KHADÎJA · <b>LA MECQUE</b>",title="Allah lui a envoyé Son salut – Khadîja",
 th=('plat',"KHADÎJA","ALLAH LUI","A ENVOYÉ","SON SALUT."),
 s=f"""Elle apportait un repas… et Allah lui envoyait Son salut.
Jibrîl vient au Prophète {F} et lui dit : voici Khadîja, elle arrive avec un plat.
Quand elle sera là, transmets-lui le salut de son Seigneur, et le mien.
Et annonce-lui une demeure au Paradis, « sans bruit ni fatigue ».
Une femme.
Un plat dans les mains.
Et le salut du Seigneur des mondes.
Ces gestes que tu fais chez toi, et que personne ne remarque… Allah les voit.""",
 sc=[o(0,'plat',('c','Elle apportait un repas…'),('a','ET ALLAH LUI ENVOYAIT',100),('A','SON SALUT.',190)),
 t(1,('A','JIBRÎL',220),('c','vient au Prophète ﷺ et lui dit :')),
 o((1,'voici'),'maison-mecque',('c','voici'),('A','KHADÎJA,',210),('c','elle arrive avec un plat.')),
 q(2,None,B+'3820',('c','Quand elle sera là, transmets-lui'),('A','LE SALUT',180),('a','DE SON SEIGNEUR,',120),('c','et le mien.')),
 o(3,'demeure-perle',('c','Et annonce-lui une demeure'),('A','AU PARADIS,',170),('c','« sans bruit ni fatigue ».')),
 t(4,('c','Une femme. Un plat dans les mains.')),
 n(6,('c','Et le salut'),('G','DU SEIGNEUR',190),('G','DES MONDES.',190),big=1),
 r(7,'plat',B+'3820',('c','Ces gestes que tu fais chez toi, et que personne ne remarque…',62),('A','ALLAH LES VOIT.',150))])
X['COMP-19-asma']=dict(tag="ASMÂ' BINT ABÎ BAKR · <b>L'HÉGIRE</b>",title="Elle coupe sa ceinture en deux pour l'Hégire – Asmâ' bint Abî Bakr",
 th=('ceinture-coupee',"ASMÂ' BINT ABÎ BAKR","ELLE COUPE","SA CEINTURE","EN DEUX."),
 s=f"""Elle n'avait rien pour attacher les provisions… alors elle a coupé sa ceinture.
C'est l'Hégire.
Chez Abû Bakr, sa fille Asmâ' prépare la nourriture du Prophète {F} pour la route de Médine.
Elle dit à son père : « Je ne trouve que ma ceinture. »
Il répond : « Coupe-la en deux. »
Un morceau pour l'eau, un pour la nourriture.
On l'appellera « la femme aux deux ceintures ».
Tu crois n'avoir presque rien à offrir ?
Offre-le… quand même.""",
 sc=[o(0,'ceinture',('c',"Elle n'avait rien pour attacher les provisions…",66),('a','ALORS ELLE A COUPÉ',110),('A','SA CEINTURE.',170)),
 n(1,('c',"C'est"),('G',"L'HÉGIRE.",260)),
 o(2,'pain-dattes',('c',"Chez Abû Bakr, sa fille"),('A',"ASMÂ'",200),('c','prépare la nourriture du Prophète ﷺ pour la route de Médine.',58)),
 q(3,None,B+'2979',('i','ELLE DIT À SON PÈRE :'),('c','« Je ne trouve que'),('A','MA CEINTURE. »',150)),
 o(4,'ceinture-coupee',('c','Il répond :'),('A','« COUPE-LA EN DEUX. »',130)),
 o(5,'outre',('c','Un morceau'),('A',"POUR L'EAU,",180)),
 o((5,'un',2),'sac-provisions',('c','un pour'),('A','LA NOURRITURE.',160)),
 t(6,('c',"On l'appellera"),('a','« LA FEMME',140),('A','AUX DEUX CEINTURES ».',120)),
 n(7,('c',"Tu crois n'avoir presque rien"),('G','À OFFRIR ?',210)),
 r(8,'sac-provisions',B+'2979',('a','OFFRE-LE…',170),('A','QUAND MÊME.',180))])
X['COMP-20-thabit']=dict(tag="THÂBIT IBN QAYS · <b>MÉDINE</b>",title="Il s'enferme chez lui, persuadé d'être perdu – Thâbit ibn Qays",
 th=('porte-fermee',"THÂBIT IBN QAYS","PERSUADÉ","D'ÊTRE PERDU…","IL S'ENFERME."),
 s=f"""Il s'est enfermé chez lui, tête baissée, persuadé d'être perdu.
Thâbit ibn Qays élevait la voix plus haut que celle du Prophète {F}.
Alors il en est sûr : il est des gens du Feu.
Mais le Prophète remarque son absence… et lui fait dire : « Tu n'es pas des gens du Feu. Tu es des gens du Paradis. »
Regrette tes fautes, oui.
Mais ne désespère jamais… de la miséricorde d'Allah.""",
 sc=[o(0,'porte-fermee',('c',"Il s'est enfermé chez lui, tête baissée,"),('a',"PERSUADÉ D'ÊTRE",120),('A','PERDU.',220)),
 o(1,'bougie',('A','THÂBIT IBN QAYS',140),('c','élevait la voix plus haut que celle du Prophète ﷺ.')),
 n(2,('c','Alors il en est sûr :'),('a','IL EST DES GENS',130),('G','DU FEU.',250)),
 t(3,('c','Mais le Prophète remarque'),('A','SON ABSENCE…',170)),
 q((3,'et'),None,B+'4846',('i','ET LUI FAIT DIRE :'),('c',"« Tu n'es pas des gens du Feu."),('a','TU ES DES GENS',120),('A','DU PARADIS. »',160),flash=False),
 t(4,('a','REGRETTE',180),('c','tes fautes, oui.',90)),
 r(5,'porte-lumiere',B+'4846',('a','MAIS NE DÉSESPÈRE',110),('A','JAMAIS…',200),('c',"de la miséricorde d'Allah."))])
X['COMP-21-fatima']=dict(tag="FÂTIMA · <b>MÉDINE</b>",title="Elle demande un serviteur… et reçoit bien mieux – Fâtima",
 th=('meule',"FÂTIMA","ELLE DEMANDE","DE L'AIDE…","ELLE REÇOIT MIEUX."),
 s=f"""La meule lui abîmait les mains.
Et c'était la fille du Prophète {F}.
Fâtima vient demander un serviteur pour l'aider.
Le soir, son père vient les voir, elle et 'Alî, et leur propose mieux.
Au moment de dormir, dites trente-trois fois : Soubhân Allâh.
Trente-trois fois : Al-hamdou lillâh.
Trente-quatre fois : Allâhou akbar.
« C'est mieux pour vous qu'un serviteur. »
Tu es épuisé ?
Ce soir, avant de dormir… essaie.""",
 sc=[o(0,'meule',('c','La meule lui abîmait'),('A','LES MAINS.',200)),
 t(1,('c',"Et c'était"),('A','LA FILLE',210),('a','DU PROPHÈTE ﷺ.',130)),
 o(2,'farine-ble',('A','FÂTIMA',200),('c',"vient demander un serviteur pour l'aider.")),
 o(3,'lanterne-nuit',('c',"Le soir, son père vient les voir, elle et 'Alî, et leur propose"),('A','MIEUX.',210)),
 o(4,'chapelet',('c','Au moment de dormir, dites'),('a','33 FOIS :',130),('A','SOUBHÂN ALLÂH.',150),vh=560),
 t(5,('a','33 FOIS :',130),('A','AL-HAMDOU LILLÂH.',140),('a','34 FOIS :',130),('A','ALLÂHOU AKBAR.',160)),
 q(7,None,B+'5361',('c',"« C'est"),('A','MIEUX',200),('c',"pour vous qu'un serviteur. »")),
 n(8,('c','Tu es',90),('G','ÉPUISÉ ?',250)),
 r(9,'couchage',B+'5361',('c','Ce soir, avant de dormir…'),('A','ESSAIE.',220))])
for ID,x in X.items():
    d=f'/home/claude/travail/comp/{ID}';os.makedirs(d,exist_ok=True)
    e=f'/home/claude/islam-kit/moteur/apparition-commun/{ID}';os.makedirs(e,exist_ok=True)
    i,tg,a,b,c=x['th']
    cfg=f"ID = {ID!r}; TAG = {x['tag']!r}\nTITLE = {x['title']!r}\nLEAD = 0.2; RETAIN_HOLD = 1.4; SUB_CARD = 2.4   # lot du 25/12/2026 : 45 s maximum\nTHUMB = {dict(img=i,cut=True,tag=tg,L1=a,L1b=b,L2=c,s1=170,s2=190)!r}\nSCENES = {pprint.pformat(x['sc'],width=170,sort_dicts=False)}\n"
    for p in (d,e):
        open(p+'/cfg.py','w').write(cfg);open(p+'/script.txt','w').write(x['s']+'\n')
    for f in ('voix_t.wav','align_words.json'):
        if os.path.exists(f'/home/claude/w/{ID}/{f}'): shutil.copy(f'/home/claude/w/{ID}/{f}',d)
print(len(X))
