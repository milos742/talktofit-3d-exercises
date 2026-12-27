"""Exercises added for Fitler. Kept in one file of their own so that new upstream commits merge without conflicts."""
from lib import *
import numpy as np
from sets.l_pulls import rack, OV, UN

# --- levers on a bar. The hands stay on the bar, the body is held straight and level
BL = 'la ch.7 bi.7 co.8 lb.6 g.5 rd.4 fd.4'
def lever(name, m, keys, base, sec=4.0, times=HOLD, **kw):
    ex(name, m, keys, sec, times, {'pin': (0, 1.70, 0), 'gw': .16, 'th': OV, 'el': (.2, -1, .1), 'hf': 0, 'kb': 3, 'ha': 1, 'ap': 34, 'nod': -6, **base},
       **{'arm': 'bar', 'barf': 'sh', 'root': 'pin', 'at': 'hands', 'leg': 'fk', 'rig': 'grip', 'gear': rack, 'camera': (1, .28, .45), **kw})
lever('Back Lever', BL, [dict(lean=90, bar=(.20, -.57)), dict(lean=89, bar=(.21, -.57))], {})

# --- variants of exercises upstream already has
import copy
def like(src, name, muscle=None, base=None, keys=None, each=None, **kw):
    """A copy of the exercise called src under a new name. base: changes to the base pose, each: changes to every key pose,
    keys: new key poses. Other words change the entry (seconds, times, prop, held, gear, camera, rig, bar) or the modes of the engine."""
    old = next(e for e in ALL if e['name'] == src); spec = old['spec']
    k = [dict(x) for x in (keys if keys is not None else spec['keys'])]
    if each: k = [{**x, **each} for x in k]
    top = {q: kw.pop(q) for q in ('seconds', 'times', 'prop', 'held', 'gear', 'camera', 'rig', 'bar') if q in kw}
    flow = kw.pop('flow', spec['flow'])
    ex(name, muscle or ' '.join(f"{next(a for a, b in SHORT.items() if b == n)}{'' if v == 1 else str(v).lstrip('0')}" for n, v in old['muscles']), k,
       top.get('seconds', old['seconds']), top.get('times', spec['times']), {q: v for q, v in {**spec['base'], **(base or {})}.items() if v is not None},
       rig=top.get('rig', old['rig']), camera=top.get('camera', old['camera']), prop=top.get('prop', old['prop']), held=top.get('held', old['held']),
       gear=top.get('gear', old['gear']), bar=top.get('bar', old['bar']), flow=flow, **{**spec['modes'], **kw})

from sets.b_lunge import stepup, M as LEGS, BACK as BBACK, BB
from sets.i_raise import SW, RO, front, FA, FB, shrug, S0, S1
from sets.h_press import REST
from sets.k_rows import ptower, straight as bar_from
from sets.a_squat import SIDES_

like('Barbell Squat', 'Narrow Stance Squats', 'q g.8 ad.3 lb.4 h.3', base=dict(fw=.052, fo=8, kn=(.14, 0, 1)), keys=[dict(drop=.004, lean=2), dict(drop=.232, lean=40)])
like('Barbell Squat', 'Wide Stance Barbell Squat', 'q g.95 ad.8 lb.4 h.35', base=dict(fw=.165, fo=30, kn=(.6, 0, 1)), keys=[dict(drop=.004, lean=2), dict(drop=.215, lean=30)])
stepup('Barbell Step Ups', LEGS, BBACK, h=.36, **BB)
front('Dumbbell Scaption', 'fd sd.7 tp.4 ub.3', a=dict(FA, u=(.30, -1, .14), tw=92), b=dict(FB, u=(.48, .05, .86), tw=88))
ex('Cable Internal Rotation', 'ch fd.6 ub.3', [dict(elL=(-.8, 0, -.7)), dict(elL=(.92, 0, -.6))], 3.0, REP, {**SW, **REST, 'uL': RO['u'], 'ebL': 90, 'twL': 92}, rig='grip', gear=lambda g: (lambda p: g.cable(p, g.d_handle('L', p)))(g.side_tower(-.95, 1.06, .22)), camera=(-.5, .26, 1))
shrug('Cable Shrugs', dict(gw=.155), arm='hang', gear=ptower(.10, bar_from, .55))
like('Seated Calf Raise', 'Dumbbell Seated One-Leg Calf Raise', 'ca', keys=[dict(fpL=-16, fpR=0, hL=(.145, .11, .31), hR=(.145, .14, .31)), dict(fpL=32, fpR=0, hL=(.145, .235, .31), hR=(.145, .14, .31))], held='L')

# --- crunches on the floor
from sets.m_core import floor, FEET as CFEET, OVER, SIDEARM, LEGF, matf
from gear import BLUE, DARK, FRAME, STEEL, PAD, RUBBER, WOOD, BAND
ARMSUP = dict(u=(.06, 1, .10), el=(1, 0, .2), eb=8, tw=100)
floor('Crunch - Hands Overhead', 'co ob.3', [dict(bend=0), dict(bend=36, lean=-86, nod=10)], 2.8, REP, {**CFEET, **ARMSUP})
TUCK = dict(hf=176, kb=92, ha=1, ap=12)
floor('Tuck Crunch', 'co hf.4 ob.3', [dict(bend=0), dict(bend=38, lean=-86, nod=12, hf=186)], 2.8, REP, {**TUCK, **HEAD}, **LEGF)
REACH = dict(u=(.10, -.25, 1), el=(1, 0, -.2), eb=8, tw=90)
floor('Toe Touchers', 'co hf.4', [dict(bend=0, u=(.10, .10, 1)), dict(bend=40, lean=-86, nod=14, u=(.08, -.45, 1))], 2.8, REP, {'hf': 174, 'kb': 10, 'ha': 1, 'ap': 20, **REACH}, **LEGF)
HEEL = dict(u=(.14, -1, .22), el=(.3, 0, -1), eb=6, tw=90)
floor('Alternate Heel Touchers', 'ob co.7', alt(dict(bend=12, nod=8), dict(bend=14, nod=8, side=16, uL=(.10, -1, .30))), 4.0, ALT, {**CFEET, 'fw': .10, 'fz': -.03, **HEEL})
ONEHEAD = dict(hdL=(.120, .142, .0), uR=(.30, -1, -.02), elR=(1, 0, -.2), ebR=8, twR=176)
floor('Oblique Crunches', 'ob co.7', [dict(bend=0), dict(bend=28, twist=-22, lean=-84, nod=10)], 3.0, REP, {**CFEET, **ONEHEAD, 'elL': (1, -.25, .50)})
X4 = dict(hfR=64, kbR=100, haR=30, hrR=58, apR=10)
floor('Elbow to Knee', 'ob co.8 hf.3', [dict(bend=0), dict(bend=34, twist=-30, lean=-82, nod=12)], 3.0, REP, {**CFEET, **HEAD, **X4}, legR='fk')

# --- on a ball, with a cable, standing crunch
from sets.p_straps import hands_floor, BODYL, SY
from sets.m_core import ROPEHEAD
from sets.e_glutes import SIDE as SIDEL, sidemat
def ball_at(f, d=.56):
    """A swiss ball under the point f(i) (only its floor position follows)."""
    return lambda g: g.move(2, d, d, BLUE, lambda i: V(f(g, i)[0], 0, f(g, i)[2]), lambda i: V(f(g, i)[0], d, f(g, i)[2]))
shins = lambda g, i: (g.at('kneeL', i) + g.at('kneeR', i) + 3 * (g.at('ankleL', i) + g.at('ankleR', i))) / 8
FB_ = .58; al = np.degrees(np.arcsin((SY - FB_ - .02) / BODYL)); B0 = dict(lean=90 - al, pin=(0, SY, 0), hf=0, kb=4, ap=34); BT = dict(lean=114, pin=(0, SY, .04), hf=96, kb=84, ap=20, bend=10, nod=-14)
def rolling(d=.56):
    """A swiss ball that rolls under the shins: in every pose it moves along the floor until it just touches them."""
    r = d / 2
    def at(g, i):
        if (i, d) in at.c: return at.c[i, d]
        k, a = (g.at('kneeL', i) + g.at('kneeR', i)) / 2, (g.at('ankleL', i) + g.at('ankleR', i)) / 2
        q = np.array([k + (a - k) * t for t in np.linspace(0, 1.25, 26)]); best = None
        for z in np.linspace(k[2] + (a[2] - k[2]) * .3, a[2] + np.sign(a[2] - k[2]) * .12, 121):
            m = np.linalg.norm(q - V(k[0], r, z), axis=1).min() - (r + .045)
            if best is None or abs(m) < abs(best[0]): best = (m, z)
        at.c[i, d] = V(k[0], 0, best[1] if best else a[2]); return at.c[i, d]
    at.c = {}; return ball_at(at, d)
hands_floor('Exercise Ball Pull-In', 'co hf.7 fd.4', [B0, BT], gear=rolling())
def cable_feet(g):
    g.mat(-1.5, .25); p = g.tower(1.05, .30, back=1); c = [g.cuff(k) for k in 'LR']; g.cable(p, lambda i: (c[0](i) + c[1](i)) / 2)
like('Reverse Crunch', 'Cable Reverse Crunch', 'co hf.5', gear=cable_feet)
def behind_rope(g): p = g.tower(-.40, 2.05, back=-1); g.cable(p, g.rope(p, .27))
ex('Standing Rope Crunch', 'co ob.3', [dict(lean=4, bend=2), dict(lean=24, bend=52, nod=16, drop=.03)], 3.0, REP, {'fw': .09, 'fo': 10, 'kn': (.2, 0, 1), **ROPEHEAD, 'u': (.30, .30, .70), 'el': (.6, -1, .1), 'eb': 140}, af='c', rig='grip', gear=behind_rope, camera=(1, .24, .7))
waist = lambda g, i: g.at('waist', 0) + V(0, 0, 0)
ex('Exercise Ball Crunch', 'co ob.3', [dict(lean=-78, bend=-12, nod=6), dict(lean=-70, bend=30, nod=14)], 2.8, REP, {'hip': (0, .62, 0), 'fw': .10, 'fo': 10, 'fz': .52, 'kn': (.2, 1, .4), **HEAD}, root='fix', af='c', gear=ball_at(lambda g, i: g.at('waist', 0) * V(1, 0, 1) + V(0, 0, -.06), .62), camera=(1, .24, .5))
calves = lambda g, i: (g.at('ankleL', 0) + g.at('ankleR', 0) + g.at('kneeL', 0) + g.at('kneeR', 0)) / 4
floor('Crunch - Legs On Exercise Ball', 'co ob.3', [dict(bend=0), dict(bend=40, lean=-86, nod=12)], 2.8, REP, {'hf': 172, 'kb': 96, 'ha': 1, 'ap': 10, **HEAD}, gear=lambda g: (g.mat(-1.5, .25), ball_at(calves, calves(g, 0)[1] - .055)(g)), **LEGF)
ex('Oblique Crunches - On The Floor', 'ob co.6', [dict(side=0), dict(side=-24, nod=-6)], 3.0, REP, {**SIDELIE, 'floor': .019, 'hf': 30, 'kb': 50, 'ha': 0, 'hdR': (.120, .142, .0), 'elR': (1, -.25, .5)}, **{**SIDEL, 'gear': sidemat}, leg='fk')

# --- arms on cables
from sets.j_arms import pre, preacher, over, BK, OEB
from sets.k_rows import KN, KNEEL, ropeh, FP
from sets.h_press import SPLIT
def cable_preacher(g): preacher(g); g.bar(); p = g.tower(g.at('elbowL')[2] + .75, .22, back=1); g.cable(p, lambda i: g.mid(i))
pre('Cable Preacher Curl', prop=None, gear=cable_preacher)
def high_pair(g):
    for s, k in SIDES_: p = g.side_tower(s * .95, 1.95, 0); g.cable(p, g.d_handle(k, p))
ex('High Cable Curls', 'bi fa.4 sd.3', [dict(eb=12), dict(eb=122)], 3.2, REP, {**SW, 'u': (1, .06, .0), 'el': (0, -1, -.12), 'tw': 4}, rig='grip', gear=high_pair, camera=(.3, .2, 1))
ex('Kneeling High Pulley Row', 'la ub.8 rd.5 bi.5', [dict(h=(-.09, .48, .42), th=(0, 1, -.05), el=(.9, -.6, 0)), dict(h=(-.13, .08, .16), th=(.1, .4, -1), el=(1, -.4, -.4))], 3.2, REP, {**KN, 'lean': 4}, arm='ik', rig='grip', gear=lambda g: (g.mat(-.65, .30), ptower(2.30, ropeh, .80)(g)), camera=(1, .24, .7), **KNEEL)
def kneel_bench(g):
    p = g.tower(g.at('hips')[2] - .80, 1.90); g.bar(); g.cable(p, lambda i: g.mid(i)); g.mat(-.65, .30)
    m = (g.at('elbowL') + g.at('elbowR') + g.at('shoulderL') + g.at('shoulderR')) / 4; g.box([0, m[1] - .11, m[2] + .02], [.95, .08, .30], PAD, .02); [g.beam([s * .38, 0, m[2] + .02], [s * .38, m[1] - .15, m[2] + .02], .05) for s in (-1, 1)]
ex('Kneeling Cable Triceps Extension', 'tr', [dict(eb=118), dict(eb=10)], 3.2, REP, {**KN, 'lean': 64, 'hf': 34, 'u': (.04, 1, .22), 'el': (.12, .4, 1), 'tw': 172, 'nod': -10}, af='c', rig='overhead', gear=kneel_bench, camera=(1, .24, .5), **KNEEL)

# --- placeholders, batch A: variants built from upstream helpers
from sets.d_hinge import rdl, HM, bridge, GM, HB
from sets.a_squat import smith
from sets.n_power import seq, jump, fly, SIMPLE, SD, LO_, MID_, LN, JB, OL, CB, CM, FLOOR_, KNEE, POWER, EXT, HIGH, TALL, KS, KR
from sets.g_push import pushup, PU
rdl('Smith Machine Stiff-Legged Deadlift', HM, 82, .016, gear=smith)
like('Machine Hack Squat', 'Narrow Stance Hack Squats', 'q g.7 ad.2', base=dict(fw=.048, fo=6))
bridge('Smith Machine Hip Raise', GM, HB, prop='bar-heavy', arm='bar', barf='hips', gear=smith, camera=(.55, .45, 1))
like('Barbell Wrist Curl', 'Finger Curls', 'fa', keys=[dict(wr=-48), dict(wr=30)])
jump('Star Jump', SIMPLE(fly(.26, fw=.26, fp=30, u=(1, .55, .12), eb=10)), 2.9, 'q g.9 ca.8 sd.6 ab.5 h.4')
SPL = lambda k, d=.20: {'drop': d, 'lean': 5, f'fz{k}': .36, f'fz{"L" if k == "R" else "R"}': -.38, f'fp{"L" if k == "R" else "R"}': 50, f'kn{"L" if k == "R" else "R"}': (.06, -.35, 1), 'u': (.22, -.75, .45)}
jump('Split Jump', [(0, SPL('R')), (.18, SPL('R', .10)), (.30, fly(.22, fzR=.10, fzL=-.14, u=(.22, -.3, .9))), (.46, SPL('L')), (.68, SPL('L', .10)), (.80, fly(.22, fzR=-.14, fzL=.10, u=(.22, -.3, .9)))], 2.6, 'q g.9 h.6 ca.7 ad.4')
seq('Clean Pull', 'h g.9 tp.8 lb.6 q.5 fa.4', [(0, FLOOR_), (.20, KNEE), (.34, POWER), (.44, EXT), (.56, EXT), (.72, KNEE), (.88, FLOOR_)], 4.2, CB, **OL)
seq('Two-Arm Kettlebell Clean', 'g h.8 fd.6 tp.5 q.5 fa.4', [(0, dict(drop=.055, lean=58, h=(-.10, -.50, -.30), nod=-14)), (.16, dict(drop=.01, lean=8, h=(-.04, -.58, .20))), (.26, dict(drop=.0, lean=-2, h=(.0, -.28, .28), el=(.7, -.6, -.5))), (.36, dict(drop=.025, lean=0, **KR)), (.56, dict(drop=.004, **KR)), (.72, dict(drop=.0, lean=-2, h=(.0, -.28, .28), el=(.7, -.6, -.5))), (.86, dict(drop=.02, lean=14, h=(-.04, -.56, .22)))], 3.6, KS, arm='ik', root='bal', prop='kettlebell-rack', held='LR', load=.25, fast=True)

# --- placeholders, batch B
from sets.k_rows import down, ALTR
from sets.q_mobility import rail
like('Kettlebell Row', 'Alternating Kettlebell Row', keys=ALTR(down(56), (.13, -.20, .12)), times=ALT, seconds=5.2)
like('Leg Swings (Front to Back)', 'Leg Lift', 'h g.5 ca.3', keys=[dict(hfL=0, kbL=6, apL=10), dict(hfL=-6, kbL=104, apL=24, lean=3)], times=(.05, .42, .56, .95), seconds=3.4, flow=False, soft=False)
like('Standing Cable Hip Abduction', 'Side Leg Raises', 'ab g.7', keys=[dict(haL=-2, side=0), dict(haL=40, side=-7, pside=-4)], base=dict(h=(.62, 1.06, .10)), gear=rail)
like('Fire Hydrants', 'Hip Circles (prone)', 'ab hf.7 g.7', keys=[dict(haR=2, hfR=88), dict(haR=46, hfR=90, pturn=4), dict(haR=34, hfR=106, pturn=3), dict(haR=6, hfR=102), dict(haR=12, hfR=58)], times=[0, .22, .46, .68, .86], seconds=3.6, flow=True)
like('Nordic Hamstring Curl', 'Glute Ham Raise', 'h g.6 ca.3 lb.3')
like('Seated Calf Raise', 'Barbell Seated Calf Raise', 'ca', base=dict(h=(.22, .11, .31)), keys=[dict(fp=-16, h=(.22, -.10, .31)), dict(fp=32, h=(.22, .02, .31))], prop='bar-light', held=None)
pushup('Single-Arm Push-Up', 'ch tr.9 fd.7 co.7 ob.5', wide=.11, low=.24, base=dict(ha=11), armL='fk', hand=dict(uL=(.35, -.75, -.55), elL=(-1, -.1, -.35), ebL=95, twL=90))

# --- placeholders, batch C: stretches and holds
from sets.q_mobility import hold, SLOW, CAM, BY, wall, seated, HK, HKM
from sets.i_raise import PASS
from sets.b_lunge import back as lback, ON
STAND = dict(fw=.085, fo=8, kn=(.1, 0, 1), drop=.004)
hold('Middle Back Stretch', 'ob lb.6 ub.5', dict(twist=0), dict(twist=40, pturn=-4, look=16), {**STAND, **HIPS}, sec=6.4, root='high')
CLASP = dict(u=(.10, -.05, 1), el=(.25, -.2, 1), eb=6, tw=150)
hold('Upper Back Stretch', 'ub rd.7 tp.5', dict(**CLASP), dict(bend=14, nod=-16, sh=(0, .0, .045), u=(.06, -.02, 1)), {**STAND, **CLASP}, root='high')
hold('Stomach Vacuum', 'co ob.5', dict(bend=0), dict(bend=3, nod=-3, sh=(0, .012, 0)), {**STAND, **HIPS}, sec=6.0, root='high')
ex('Chest And Front Of Shoulder Stretch', 'ch fd.8 bi.3', [{**k, 'tw': 92} for k in PASS[:3]], 6.0, [(0, 0), (.06, 0), (.24, 1), (.40, 2), (.66, 2), (.82, 1), (.96, 0), (1, 0)], {**SW, 'eb': 6}, rig='overhead', gear=lambda g: g.bar(.16, .012, WOOD), root='high')
hold('Standing Hip Flexors', 'hf q.6 g.3', lback('L', far=.42, deep=.05, lean=0, hip=(0, 0, -.16)), lback('L', far=.42, deep=.08, lean=-5, hip=(0, 0, -.12)), {**ON, **HIPS}, root='high')
hold('Calf Stretch Hands Against Wall', 'ca h.3', dict(hip=(0, 0, .08), lean=24), dict(hip=(0, 0, .14), lean=30), {'fw': .07, 'fo': 6, 'fzR': .14, 'fzL': -.38, 'kn': (.1, 0, 1), 'knL': (.02, 0, 1), 'drop': .015, 'hL': (-.20, 1.38, .78), 'hR': (.20, 1.38, .78), 'th': (0, 1, .2), 'el': (.5, -.6, -.5)}, root='high', arm='ik', hand='w', gear=wall(.80, 2.0), camera=(1, .2, .55))
SPIN = dict(hd=(.115, .155, -.02))
from sets.q_mobility import SW_, TH
from sets.i_raise import SEATB
ex('Spinal Stretch', 'lb ob.8 ub.5', [dict(twist=0), dict(twist=38, look=14), dict(twist=30, lean=40, nod=-10), dict(twist=0)], 7.2, [(0, 0), (.06, 0), (.26, 1), (.40, 1), (.62, 2), (.78, 2), (.96, 3), (1, 3)], {**SEATB, 'lean': 1, **HEAD}, **SW_)
ex('Seated Glute', 'g ab.5 lb.3', [dict(lean=4), dict(lean=34, nod=-10)], 6.0, SLOW, {**SEATB, **TH, 'hfR': 100, 'kbR': 98, 'haR': 34, 'hrR': 56, 'apR': 10}, legR='fk', **SW_)

# --- foam rolling (SMR): the roller stays on the floor and the body rolls over it
FOAM = .15
def foam(z, x=0., w=.46, mat=(-1.0, .9)):
    def g_(g): g.fix(0, FOAM, FOAM, 0x3F5870, [x - w / 2, FOAM / 2, z * g.S], [x + w / 2, FOAM / 2, z * g.S]); g.mat(*mat)
    return g_
ROLLT = [(0, 0), (.06, 0), (.46, 1), (.54, 1), (.94, 0), (1, 0)]
BEHIND = dict(hL=(-.20, .0, -.30), hR=(.20, .0, -.30), th=(0, 1, -.3), el=(.6, -1, -.3))
SMR = dict(root='fix', leg='fk', lf='w', arm='ik', hand='w', rig='palm', camera=(1, .2, .55))
ex('Hamstring-SMR', 'h', [dict(hip=(0, .25, .24), hL=(-.20, 0, .0), hR=(.20, 0, .0)), dict(hip=(0, .25, -.08), hL=(-.20, 0, -.32), hR=(.20, 0, -.32))], 5.0, ROLLT, {'lean': -30, 'hf': 88, 'kb': 4, 'ap': 20, 'ha': 3, 'nod': 6, **BEHIND}, gear=foam(.42), **SMR)
ex('Calves-SMR', 'ca', [dict(hip=(0, .25, -.02), hL=(-.20, 0, -.26), hR=(.20, 0, -.26)), dict(hip=(0, .25, .18), hL=(-.20, 0, -.06), hR=(.20, 0, -.06))], 5.0, ROLLT, {'lean': -30, 'hf': 87, 'kb': 3, 'ap': 22, 'ha': 3, 'hfL': 74, 'nod': 6, **BEHIND}, gear=foam(.62), **SMR)

FORE = lambda z: dict(hL=(-.13, .02, z), hR=(.13, .02, z))
ex('Quadriceps-SMR', 'q', [dict(hip=(0, .25, .20), **FORE(.86)), dict(hip=(0, .25, -.04), **FORE(.62))], 5.0, ROLLT, {'lean': 76, 'hf': -86, 'kb': 6, 'ap': 30, 'ha': 3, 'nod': -14, 'th': (0, 1, 0), 'el': (.2, -1, -.4)}, gear=foam(-.20), **SMR)

from sets.m_core import SP, SPK, sidep
from sets.q_mobility import CROOK
def foamx(x, w=.46):
    def g_(g): g.fix(0, FOAM, FOAM, 0x3F5870, [x * g.S, FOAM / 2, -w / 2], [x * g.S, FOAM / 2, w / 2]); g.box([-.05, .006, .10], [1.75, .012, .75], BLUE, .005)
    return g_
sidep('Iliotibial Tract-SMR', 'ab', [dict(pin=(.62, .15, 0)), dict(pin=(.36, .15, 0))], 5.0, ROLLT, base=dict(pside=82, **HIPS, **{k: v for k, v in HIPS.items() if False}), gear=foamx(-.20))
sidep('Latissimus Dorsi-SMR', 'la', [dict(pin=(.62, .10, 0)), dict(pin=(.52, .10, 0))], 5.0, ROLLT, base=dict(pside=86, uL=(1, -.12, .05), elL=(1, -.1, 0), ebL=10, twL=90, uR=(.30, -1, .30), elR=(1, 0, -.5), ebR=40, twR=90), gear=foamx(-.78))
ex('Lower Back-SMR', 'lb', [dict(hip=(0, .17, .02), lean=-58), dict(hip=(0, .17, -.06), lean=-64)], 5.0, ROLLT, {**CROOK, 'hf': 142, 'kb': 104, **CHEST, 'nod': 12}, root='fix', leg='fk', lf='w', af='c', gear=foam(-.17), camera=(1, .2, .5))

# --- floor stretches
from sets.q_mobility import LYB, LYW
from sets.e_glutes import SIDE as SIDEL2, sidemat
ex('Lying Glute', 'g ab.5', [dict(hfR=178, kbR=88, hrR=82, haR=4), dict(hfR=188, kbR=90, hrR=88, haR=6)], 6.0, SLOW, {**LYB}, **{**LYW, 'legR': 'fk'})
LONG = dict(hip=(0, .105, 0), lean=12, hf=90, kb=3, ap=-6, ha=4, nod=-6)
def belt(g): g.stretch(lambda i: g.grip('L', i), lambda i: g.sole('R', i, .01, .10), .02); g.stretch(lambda i: g.grip('R', i), lambda i: g.sole('R', i, .01, .10), .02); g.mat(-.75, 1.1)
ex('Seated Hamstring and Calf Stretch', 'h ca.8 lb.3', [dict(lean=10, apR=-6, hL=(-.12, .40, .62), hR=(.04, .40, .62)), dict(lean=24, nod=-12, apR=-20, hL=(-.10, .36, .58), hR=(.06, .36, .58))], 6.0, SLOW, {**LONG, 'th': (0, 1, 0), 'el': (.8, -.6, 0)}, root='fix', leg='fk', lf='w', arm='ik', hand='w', rig='grip', gear=belt, camera=(1, .22, .55))
ex('Side Lying Groin Stretch', 'ad h.6 g.3', [dict(hfR=96, kbR=96, haR=38), dict(hfR=104, kbR=92, haR=50)], 6.0, SLOW, {**SIDELIE, 'floor': .019, 'hfL': 62, 'kbL': 92, 'haL': 0, 'uR': (.30, -.45, .85), 'elR': (.2, -1, .3), 'ebR': 30, 'twR': 90}, **{**SIDEL2, 'gear': sidemat}, leg='fk')
ex("Runner's Stretch", 'hf h.7 g.4 ca.3', [dict(hip=(0, .50, .06), lean=40), dict(hip=(0, .47, .13), lean=44, nod=-6)], 6.0, SLOW, {**HK, 'fzR': .52, 'fzL': -.50, 'hL': (-.20, .01, .52), 'hR': (.22, .01, .56), 'th': (0, 1, .1), 'el': (.6, -.4, -.6)}, root='fix', arm='ik', hand='w', rig='palm-flat', gear=HKM, camera=(1, .2, .5))

# --- throws and kettlebell
from sets.n_power import thrown, BH
seq('Overhead Slam', 'la co.9 tr.6 sd.5 g.5 h.4', [(0, dict(drop=.01, lean=2, h=(-.055, -.10, .36))), (.18, dict(drop=-.012, lean=-6, fp=12, h=(-.05, .62, .08))), (.30, dict(drop=.10, lean=46, nod=-16, h=(-.055, -.38, .44))), (.40, dict(drop=.13, lean=52, nod=-18, h=(-.055, -.44, .40))), (.66, dict(drop=.15, lean=50, nod=-18, h=(-.055, -.46, .40))), (.84, dict(drop=.03, lean=10, h=(-.055, -.12, .38)))], 2.6, dict(fw=.105, fo=14, kn=(.3, 0, 1), **BH), arm='ik', root='bal', fast=True, gear=thrown((.33, .64), lambda g: V(0, .17, .62)), camera=(1, .16, .7))
KH = lambda **m: {k.replace('h', 'hR', 1) if k == 'h' else k: v for k, v in m.items()}
seq('Kettlebell Hang Clean', 'g h.8 fd.6 tp.5 q.5 fa.4 bi.3', [(0, dict(drop=.06, lean=50, hR=(-.06, -.52, -.22), nod=-14)), (.16, dict(drop=.01, lean=8, hR=(-.02, -.58, .20))), (.26, dict(drop=.0, lean=-2, hR=(.0, -.28, .28), elR=(.7, -.6, -.5))), (.36, dict(drop=.025, lean=0, hR=KR['h'], elR=KR['el'], thR=KR['th'])), (.56, dict(drop=.004, hR=KR['h'], elR=KR['el'], thR=KR['th'])), (.72, dict(drop=.0, lean=-2, hR=(.0, -.28, .28), elR=(.7, -.6, -.5))), (.86, dict(drop=.02, lean=14, hR=(-.02, -.56, .22)))], 3.6, {**KS, 'uL': (.55, -1, .05), 'elL': (.3, 0, -1), 'ebL': 14, 'twL': 72}, arm='ik', armL='fk', root='bal', prop='kettlebell-rack', held='R', load=.2, fast=True)

def wrong(e, has):
    """The mistakes of the exercises in this file, most common first."""
    from mistakes import M, add, neck
    if has('lever'): return [M('pike', 'Hips bend and the legs drop', 'hips', 'side', add(1, 1, hf=28, lean=4)), M('sag', 'Hips sag below the line', 'hips', 'side', add(1, 1, bend=-22, hf=-14)), M('knees', 'Knees bend', 'knees', 'side', add(1, 1, kb=55))]
    return [neck(28, 1.)]
