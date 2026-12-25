# Moteur commun des vidéos du vendredi : lit cfg.py du dossier courant.
import json, re, subprocess, os, numpy as np, soundfile as sf
from PIL import Image as _I
exec(open('cfg.py', encoding='utf-8').read())          # CHAP_AFTER, NAMES, HOOK_LINE, TITLE_CFG, EXTRA, KEY, BAND, shots()

LINES = json.load(open('align_lines.json'))
v, SR = sf.read('audio/voix_t.wav')
if v.ndim > 1: v = v.mean(1)
VLEN = len(v) / SR
LEAD = 0.6; END_CARD = 5.6; SUB_CARD = 3.6; CHAP_GAP = 3.3

r = subprocess.run(['ffmpeg', '-i', 'audio/voix_t.wav', '-af', 'silencedetect=noise=-38dB:d=0.05', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
S = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
E = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
SIL = [(s, e) for s, e in zip(S, E) if e < VLEN - 0.05 and s > 0.05]

# Recalage : chaque ponctuation est attribuée à un vrai silence (programmation dynamique : position Whisper + durée attendue)
import math
_F = [x for L in LINES for x in L]
_n = lambda w: len(re.sub(r"[^\wÀ-ÿ]", '', w)) + 1
_BD = [i for i, x in enumerate(_F) if re.search(r'[.,:;?!…»]$', x[0])]
if _BD[-1] != len(_F) - 1: _BD.append(len(_F) - 1)
_S2 = [(a, b) for a, b in SIL if b - a >= .08]
_v0 = SIL[0][1] if SIL and SIL[0][0] < .06 else 0
_ve = VLEN if not (E and E[-1] >= VLEN - .05 and S) else S[-1]
def _sp(a, b): return max(.02, b - a - sum(max(0, min(b, y) - max(a, x)) for x, y in _S2))
_rate = _sp(0, _ve) / sum(_n(x[0]) for x in _F)
_st = [(0.0, 0.0, None, None)]; _hist = []; _prev = -1        # (coût, fin du silence précédent, début, parent)
for bi, wi in enumerate(_BD):
    pe = _F[wi][2]; ns = _F[wi + 1][1] if wi + 1 < len(_F) else _ve; mid = (pe + ns) / 2
    strong = bool(re.search(r'[.?!…»]$', _F[wi][0]))
    if wi == len(_F) - 1: cand = [(_ve, _ve, 0)]
    else:
        cand = [(a, b, .35 * (0 if a <= mid <= b else min(abs(a - mid), abs(b - mid))) - .5 * min(b - a, .6)) for a, b in _S2 if a - 2.2 < mid < b + 2.2]
        cand.append((mid, mid, 1.2 if strong else .35))
    exp_ = sum(_n(_F[k][0]) for k in range(_prev + 1, wi + 1)) * _rate
    new = []
    for a, b, c in cand:
        best = None
        for pi, (pc, pt, _, _) in enumerate(_st):
            if a < pt + .05: continue
            lost = sum(max(0, min(a, y) - max(pt, x)) for x, y in _S2 if y - x > .3)
            k = pc + c + 1.1 * abs(math.log((_sp(pt, a) + .08) / (exp_ + .08))) + .9 * lost
            if best is None or k < best[0]: best = (k, pi)
        if best: new.append((best[0], b, a, best[1]))
    assert new, ('recalage impossible', _F[wi])
    _hist.append(new); _st = new; _prev = wi
k = min(range(len(_st)), key=lambda q: _st[q][0]); path = []
for h in reversed(_hist): path.append((h[k][2], h[k][1])); k = h[k][3]
path.reverse(); _t = 0.0; _p = 0
for wi, (a, b) in zip(_BD, path):
    seg = _F[_p:wi + 1]; tot = sum(_n(x[0]) for x in seg); acc = 0; ok = True
    for q, x in enumerate(seg):
        if not (_t - .15 <= x[1] <= a) or (q and x[1] < seg[q - 1][1] + .04): ok = False
    if ok and (a - max(seg[-1][1], _t)) < .3 * _n(seg[-1][0]) * _rate: ok = False
    for q, x in enumerate(seg):
        if not ok: x[1] = _t + (a - _t) * acc / tot
        acc += _n(x[0]); x[1] = max(x[1], _t) if q else _t
    for q, x in enumerate(seg): x[2] = seg[q + 1][1] if q + 1 < len(seg) else a
    _p = wi + 1; _t = b

FLAT = [(li, wi, w, s, e) for li, L in enumerate(LINES) for wi, (w, s, e) in enumerate(L)]
def widx(li, prefix, n=1):
    prefix = prefix.strip(' .,…!?')
    k = 0
    for i, x in enumerate(LINES[li]):
        ww = x[0].strip('«»,.…:;!? \u00a0').lower().replace('\u2019', "'")
        if prefix.endswith('$'):
            if ww == prefix[:-1].lower():
                k += 1
                if k == n: return i
        elif ww.startswith(prefix.lower()) or ("'" in ww and "'" not in prefix and ww.split("'")[-1].startswith(prefix.lower())):
            k += 1
            if k == n: return i
    raise Exception(f'mot {prefix} absent de la ligne {li}')
last = lambda li: len(LINES[li]) - 1

SPECIAL = {}
for li in CHAP_AFTER: SPECIAL[(li, last(li))] = CHAP_GAP
SPECIAL[(HOOK_LINE, last(HOOK_LINE))] = 1.7 if TITLE_CFG['mode'] == 'words' else 3.4
if TITLE_CFG['mode'] == 'words':
    TL = TITLE_CFG['line']; k_end = widx(TL, TITLE_CFG['end'])
    SPECIAL[(TL, k_end)] = max(1.5, SPECIAL.get((TL, k_end), 0))
for li, wp, val in EXTRA:                           # (ligne, préfixe du mot ou None = fin de ligne, pause totale)
    SPECIAL[(li, last(li) if wp is None else widx(li, wp))] = val
QURAN = globals().get('QURAN', []); AFTER_QURAN = globals().get('AFTER_QURAN', [])                   # cartes Coran muettes : {'line','word'?,'dur','ref','ar','fr'}
for c in QURAN: SPECIAL[(c['line'], last(c['line']) if not c.get('word') else widx(c['line'], c['word']))] = c['dur'] + c.get('gap', .9) + (CHAP_GAP if c['line'] in CHAP_AFTER and not c.get('word') else 0)
SPECIAL.setdefault((len(LINES) - 2, last(len(LINES) - 2)), 1.2)   # avant la dernière phrase

def target(i):
    li, wi, w, s, e = FLAT[i]
    if (li, wi) in SPECIAL: return SPECIAL[(li, wi)]
    if FLAT[i + 1][2].startswith('«'): return 1.0
    if re.search(r'[.?!…»]$', w): return 0.7
    if w.endswith(',') or w.endswith(':'): return 0.35
    return None

used = set(); CUTS = []
for i in range(len(FLAT) - 1):
    tg = target(i)
    if tg is None: continue
    a, b = FLAT[i][4], FLAT[i + 1][3]; g = (min(a, b) + max(a, b)) / 2
    best = None; bd = 9
    for j, (s, e) in enumerate(SIL):
        if j in used: continue
        dist = 0 if s <= g <= e else min(abs(g - s), abs(g - e))
        if dist < bd: bd, best = dist, j
    if best is not None and bd < 0.7:
        used.add(best); s, e = SIL[best]; nat = e - s; at = (s + e) / 2
    else: nat = 0.0; at = g
    CUTS.append((at, max(0.0, tg - nat), FLAT[i][0], FLAT[i][1], nat))
CUTS.sort()
def NT(t): return LEAD + t + sum(d for c, d, *_ in CUTS if c < t)

parts = [np.zeros(int(LEAD * SR))]; prev = 0
for c, d, *_ in CUTS:
    ci = int(c * SR); parts.append(v[prev:ci]); parts.append(np.zeros(int(d * SR))); prev = ci
parts.append(v[prev:]); voice = np.concatenate(parts)
VEND = (np.nonzero(np.abs(voice) > 10 ** (-45 / 20))[0][-1]) / SR
VEND_CARD = VEND + 1.2; DUR = VEND_CARD + END_CARD + SUB_CARD
voice = np.concatenate([voice, np.zeros(int(DUR * SR) + SR)])[:int(DUR * SR)]
sf.write('audio/voice_final.wav', voice, SR)

def snap(s, e):
    return s, max(e, s + .06)          # déjà calé par la programmation dynamique
    for a, b in SIL:
        if a - .12 <= s < b: s = b
        if a < e <= b + .12: e = a
    return s, max(e, s + .06)
LINES = [[[w, *snap(s, e)] for w, s, e in L] for L in LINES]
W = [[[w, round(NT(s), 3), round(NT(e), 3)] for w, s, e in L] for L in LINES]
for L in W:
    for x in L: x[1] = min(x[1], VEND); x[2] = min(x[2], VEND + .2)

def ls(i): return W[i][0][1]
def le(i): return W[i][-1][2]
def _cut(i, wi): return [x for x in CUTS if x[2] == i and x[3] == wi][0]
def pz(i, wp=None):
    wi = last(i) if wp is None else (wp if isinstance(wp, int) else widx(i, wp)); return NT(_cut(i, wi)[0] - 1e-4)
def pzlen(i, wp=None):
    wi = last(i) if wp is None else (wp if isinstance(wp, int) else widx(i, wp)); c = _cut(i, wi); return c[1] + c[4]
def wt(i, word, n=1): return W[i][widx(i, word, n)][1]

# ---------- titre ----------
if TITLE_CFG['mode'] == 'words':
    TL = TITLE_CFG['line']
    TITLE = {'t0': wt(TL, TITLE_CFG['h']) - .1, 'th': wt(TL, TITLE_CFG['h']), 'tn': wt(TL, TITLE_CFG['n']),
             't1': pz(TL, TITLE_CFG['end']) + pzlen(TL, TITLE_CFG['end']) - .35}
    TITLE_SPAN = (TITLE['th'], pz(TL, TITLE_CFG['end']))
else:
    a = pz(HOOK_LINE); TITLE = {'t0': a + .2, 'th': a + .3, 'tn': a + .8, 't1': a + pzlen(HOOK_LINE) - .6}
    TITLE_SPAN = (-1, -1)
HOOK = [pz(HOOK_LINE) - .0, pzlen(HOOK_LINE)]

# ---------- sous-titres ----------
STOP = set("le la les un une des de du d' à au aux en dans sur sous par pour et ou qui que quand si il elle ils ne n'a se son sa ses ce cette lui leur est avec dont mais où sans".split())
CH = []; inq = False
for li, L in enumerate(W):
    toks = []; band_from = BAND.get(li)
    if isinstance(band_from, str): _w, _, _n = band_from.partition('*'); band_from = widx(li, _w, int(_n or 1))
    band_to = 10**6 if band_from is None else next((k for k in range(band_from, len(L)) if re.search(r'[.?!»]$', L[k][0])), len(L) - 1)   # le bandeau s'arrête à la fin de la phrase
    cur = []
    for k, x in enumerate(L):
        w = x[0]
        if TITLE_SPAN[0] - .05 <= x[1] < TITLE_SPAN[1]: continue
        if band_from is not None and k == band_from and cur: toks.append(cur); cur = []
        if w.startswith('«') and cur: toks.append(cur); cur = []
        cur.append(k)
        nchar = sum(len(L[j][0]) for j in cur); lb = band_from is not None and band_from <= k <= band_to
        if re.search(r'[.,:;?!…»]$', w) or len(cur) >= (6 if lb else 4) or nchar > (34 if lb else 26):
            rest = []
            while len(cur) > 2 and L[cur[-1]][0].lower() in STOP and L[cur[-2]][0].lower() != 'salut' and k < len(L) - 1: rest.insert(0, cur.pop())
            toks.append(cur); cur = rest
    if cur: toks.append(cur)
    mt = []
    for ch in toks:
        if mt and len(ch) == 1 and len(mt[-1]) <= 4 and not re.search(r'[.,:;?!…»]$', L[mt[-1][-1]][0]) \
           and not (band_from is not None and ch[0] == band_from):
            mt[-1] = mt[-1] + ch
        else: mt.append(ch)
    for ch in mt:
        band = band_from is not None and band_from <= ch[0] <= band_to
        words = []
        for k in ch:
            w, s, e = L[k]
            if '«' in w: inq = True
            kk = 1 if w.lower().replace(' ', ' ').split(' ')[0].strip('«»,.…:;!? ') in KEY else 0
            words.append([w, s, e, kk]); q = inq
            if '»' in w: inq = False
        lines = [words]
        if band and len(words) > 3: m = (len(words) + 1) // 2; lines = [words[:m], words[m:]]
        CH.append({'lines': lines, 'band': band, 'quote': q or any('«' in x[0] for x in words),
                   't0': words[0][1], 't1': words[-1][2]})
for a, b in zip(CH, CH[1:]):
    a['hide'] = min(max(min(b['t0'] - 0.25, a['t1'] + 0.7), a['lines'][-1][-1][1] + 0.3), b['t0'] - 0.13)   # jamais deux textes à la fois
CH[-1]['hide'] = min(CH[-1]['t1'] + 1.4, VEND + 1.0)

CHAP = sorted([[pz(li) - 0.3, ls(li + 1) - 0.3, num, NAMES[num]] for li, num in CHAP_AFTER.items()])

# ---------- Coran, silences, sources ----------
QUR = []
for c in QURAN:
    a = pz(c['line'], c.get('word')) + .35
    QUR.append({'t0': a, 't1': a + c['dur'], 'ref': c['ref'], 'ar': c['ar'], 'fr': c['fr'], **{k: c[k] for k in ('rec', 'parts', 'audio') if k in c}})
MUTE = [[q['t0'] - .1, q['t1'] + .1] for q in QUR]
for li, wa in globals().get('QUIET', []):             # parole du Coran dite par la voix : (ligne, 1er mot ou None)
    MUTE.append([(ls(li) if wa is None else wt(li, wa)) - .5, le(li) + .3])
SRCS = [[ls(a), le(b) + .4, t] for a, b, t in globals().get('SRC', [])]

for c in CHAP:
    for q in QUR:
        if c[0] <= q['t1'] <= c[1]: c[0] = q['t1'] + .15
# ---------- plans ----------
X = []
def sh(t, img, cam=None, fx=None):
    fx = dict(fx or {})
    if img == 'CUT':
        w0, h0 = _I.open(f"cut/{fx['obj']}.png").size; fx['h'] = round(fx['w'] * h0 / w0)
    X.append({'t': round(t, 3), 'img': img, 'cam': cam, 'fx': fx})
# ---- plans automatiques : PLAN = lignes « <ligne>[+] [mot[*n]] IMAGE [option=valeur…] », FOC = point d'intérêt / lumière / flamme de chaque image
VARI = [(1.0, 1.2, .5), (1.32, 1.58, 1.0), (1.45, 1.15, .9), (1.12, 1.34, .7), (1.6, 1.4, 1.0), (1.2, 1.04, .4)]
def auto(plan, foc):
    cnt = {}
    for raw in plan.strip().split('\n'):
        t = raw.split('#')[0].split()
        if not t: continue
        L0 = t.pop(0); after = L0.endswith('+'); li = int(L0.rstrip('+'))
        word = None if re.fullmatch(r'V\d\d|OBJ', t[0]) else t.pop(0)
        img = t.pop(0); op = dict(x.split('=') for x in t)
        def tw(w):
            if w == '^': return ls(li)
            w, _, n = w.partition('*'); return wt(li, w, int(n or 1))
        t0 = (TITLE['t1'] if TITLE_CFG['mode'] == 'words' and li == TITLE_CFG['line'] else pz(li) + .1) if after else (0 if li == 0 and word is None else (ls(li) if word is None else tw(word)) - .2)
        if img == 'OBJ':
            sh(t0, 'CUT', None, {'obj': 'OBJ', 'anim': op.get('anim', 'rise'), 'w': int(op.get('w', OBJ_W)), 'y': int(op.get('y', 440))}); continue
        c = cnt.get(img, 0); cnt[img] = c + 1; v = int(op['v']) if 'v' in op else c % len(VARI)
        z0, z1, k = VARI[v]; F = foc[img]; fx, fy = F['f']; side = 1 if c % 2 else -1
        if 'at' in op: fx, fy = map(float, op['at'].split(',')); k = 1.0
        X0, Y0 = .5 + (fx - .5) * k + side * .03, .5 + (fy - .5) * k
        X1, Y1 = .5 + (fx - .5) * min(1, k + .25) - side * .03, .5 + (fy - .5) * min(1, k + .25)
        fxx = {'dust': float(op.get('dust', .5))}
        if 'dark' in op: fxx['dark'] = float(op['dark'])
        if 'desat' in op: fxx['desat'] = float(op['desat'])
        if 'shake' in op: fxx['shake'] = tw(op['shake'])
        if 'bloom' in op: fxx['bloom'] = [*F['l'], tw(op['bloom'])]
        if 'fl' in F: fxx['flicker'] = list(F['fl'])
        sh(t0, img, [X0, Y0, z0, X1, Y1, z1], fxx)
if globals().get('PLAN'): auto(PLAN, FOC)
elif 'shots' in globals(): shots()
for q in QUR:
    nxt = [x for x in X if q['t0'] - .05 <= x['t'] < q['t1']]
    assert not nxt, ('plan pendant le Coran', nxt)
    sh(q['t0'], 'QUR', None, {'q': QUR.index(q)})
    sh(q['t1'], *AFTER_QURAN[QUR.index(q)])
X.sort(key=lambda s: s['t'])
sh(VEND_CARD, 'END'); sh(VEND_CARD + END_CARD, 'SUB')

for i in range(len(X) - 1, 0, -1):                     # pas de plan-éclair : on fusionne sous 0,8 s
    if X[i]['t'] - X[i-1]['t'] < .8 and X[i]['img'] not in ('QUR', 'END', 'SUB') and X[i-1]['img'] not in ('QUR',):
        print('fusion', X[i-1]['img'], '->', X[i]['img'], X[i]['t']); X[i]['t'] = X[i-1]['t']; del X[i-1]
data = {'DUR': DUR, 'VEND': VEND_CARD, 'chunks': CH, 'chap': CHAP, 'title': TITLE, 'shots': X, 'rec': None, 'qur': QUR, 'mute': MUTE, 'src': SRCS, 'hook': HOOK,
        'pauses': [[NT(c - 1e-4), d + nat, li, wi] for c, d, li, wi, nat in CUTS]}
json.dump(data, open('data.json', 'w'), ensure_ascii=False)
print('DUR', round(DUR, 2), 'chunks', len(CH), 'shots', len(X))
for c in CHAP: print('chap', round(c[0], 2), round(c[1], 2), c[3])
print('title', {k: round(v, 2) for k, v in TITLE.items()})
