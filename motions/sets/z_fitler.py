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
FB_ = .58; al = np.degrees(np.arcsin((SY - FB_ - .02) / BODYL)); B0 = dict(lean=90 - al, pin=(0, SY, 0), hf=0, kb=4, ap=34); BT = dict(lean=106, pin=(0, SY + .06, .02), hf=96, kb=100, ap=30, bend=8, nod=-14)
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
        at.c[i, d] = V(k[0], 0, best[1] if best else a[2])
        return at.c[i, d]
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
like('Leg Swings (Front to Back)', 'Leg Lift', 'h g.5 ca.3', keys=[dict(hfL=14, kbL=42, apL=0), dict(hfL=-6, kbL=104, apL=24, lean=3)], times=(.05, .42, .56, .95), seconds=3.4, flow=False, soft=False)
like('Standing Cable Hip Abduction', 'Side Leg Raises', 'ab g.7', keys=[dict(haL=-2, side=0), dict(haL=40, side=-7, pside=-4)], base=dict(h=(.62, 1.06, .10)), gear=rail)
like('Fire Hydrants', 'Hip Circles (prone)', 'ab hf.7 g.7', keys=[dict(haR=30, hfR=88), dict(haR=48, hfR=90, pturn=4), dict(haR=40, hfR=100, kbR=112, pturn=3), dict(haR=24, hfR=98, kbR=110), dict(haR=28, hfR=66)], times=[0, .22, .46, .68, .86], seconds=3.6, flow=True)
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
hold('Calf Stretch Hands Against Wall', 'ca h.3', dict(hip=(0, 0, .08), lean=24), dict(hip=(0, 0, .14), lean=30), {'fw': .07, 'fo': 6, 'fzR': .14, 'fzL': -.38, 'kn': (.1, 0, 1), 'knL': (.02, 0, 1), 'drop': .015, 'hL': (.20, 1.38, .74), 'hR': (.20, 1.38, .74), 'hp': 90, 'el': (.5, -.6, -.5)}, root='high', arm='flat', gear=wall(.80, 2.0), camera=(1, .2, .55))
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
BEHIND = dict(hL=(.20, .0, -.30), hR=(.20, .0, -.30), hy=180, el=(.6, -1, -.3))
SMR = dict(root='fix', leg='fk', lf='w', arm='ik', hand='w', rig='palm', camera=(1, .2, .55))
SMRF = {**SMR, 'arm': 'flat', 'rig': 'palm-flat'}      # palms flat on the floor
ex('Hamstring-SMR', 'h', [dict(hip=(0, .25, .24), hL=(.20, 0, .0), hR=(.20, 0, .0)), dict(hip=(0, .25, .06), hL=(.20, 0, -.18), hR=(.20, 0, -.18))], 5.0, ROLLT, {'lean': -42, 'hf': 84, 'kb': 4, 'ap': 20, 'ha': 3, 'nod': 6, **BEHIND}, gear=foam(.42), **SMRF)
ex('Calves-SMR', 'ca', [dict(hip=(0, .25, -.02), hL=(.20, 0, -.26), hR=(.20, 0, -.26)), dict(hip=(0, .25, .18), hL=(.20, 0, -.06), hR=(.20, 0, -.06))], 5.0, ROLLT, {'lean': -42, 'hf': 90, 'kb': 3, 'ap': 22, 'ha': 3, 'hfL': 85, 'nod': 6, **BEHIND}, gear=foam(.62), **SMRF)

FORE = lambda z: dict(hL=(.13, 0, z), hR=(.13, 0, z))
ex('Quadriceps-SMR', 'q', [dict(hip=(0, .25, .20), **FORE(.86)), dict(hip=(0, .25, -.04), **FORE(.62))], 5.0, ROLLT, {'lean': 76, 'hf': -86, 'kb': 6, 'ap': 30, 'ha': 3, 'nod': -14, 'el': (.2, -1, -.4)}, gear=foam(-.20), **SMRF)

from sets.m_core import SP, SPK, sidep
from sets.q_mobility import CROOK
def foamx(x, w=.46, d=FOAM):
    def g_(g): g.fix(0, d, d, 0x3F5870, [x * g.S, d / 2, -w / 2], [x * g.S, d / 2, w / 2]); g.box([-.05, .006, .10], [1.75, .012, .75], BLUE, .005)
    return g_
sidep('Iliotibial Tract-SMR', 'ab', [dict(pin=(.62, .25, 0)), dict(pin=(.36, .25, 0))], 5.0, ROLLT, base=dict(pside=82, **HIPS, **{k: v for k, v in HIPS.items() if False}), gear=foamx(-.20, d=.235))
sidep('Latissimus Dorsi-SMR', 'la', [dict(pin=(.62, .26, 0)), dict(pin=(.52, .26, 0))], 5.0, ROLLT, base=dict(pside=86, uL=(1, -.12, .05), elL=(1, -.1, 0), ebL=10, twL=90, uR=(.30, -1, .30), elR=(1, 0, -.5), ebR=40, twR=90), gear=foamx(-.78))
ex('Lower Back-SMR', 'lb', [dict(hip=(0, .17, .02), lean=-58), dict(hip=(0, .17, -.06), lean=-64)], 5.0, ROLLT, {**CROOK, 'hf': 142, 'kb': 104, **CHEST, 'nod': 12}, root='fix', leg='fk', lf='w', af='c', gear=foam(-.26), camera=(1, .2, .5))

# --- floor stretches
from sets.q_mobility import LYB, LYW
from sets.e_glutes import SIDE as SIDEL2, sidemat
ex('Lying Glute', 'g ab.5', [dict(hfR=178, kbR=88, hrR=82, haR=4), dict(hfR=188, kbR=90, hrR=88, haR=6)], 6.0, SLOW, {**LYB}, **{**LYW, 'legR': 'fk'})
LONG = dict(hip=(0, .105, 0), lean=12, hf=90, kb=3, ap=-6, ha=4, nod=-6)
def belt(g): g.stretch(lambda i: g.grip('L', i), lambda i: g.sole('R', i, .01, .10), .02); g.stretch(lambda i: g.grip('R', i), lambda i: g.sole('R', i, .01, .10), .02); g.mat(-.75, 1.1)
ex('Seated Hamstring and Calf Stretch', 'h ca.8 lb.3', [dict(lean=10, apR=-6, hL=(-.12, .40, .62), hR=(.04, .40, .62)), dict(lean=24, nod=-12, apR=-20, hL=(-.10, .36, .58), hR=(.06, .36, .58))], 6.0, SLOW, {**LONG, 'th': (0, 1, 0), 'el': (.8, -.6, 0)}, root='fix', leg='fk', lf='w', arm='ik', hand='w', rig='grip', gear=belt, camera=(1, .22, .55))
ex('Side Lying Groin Stretch', 'ad h.6 g.3', [dict(hfR=96, kbR=96, haR=38), dict(hfR=104, kbR=92, haR=50)], 6.0, SLOW, {**SIDELIE, 'floor': .019, 'hfL': 62, 'kbL': 92, 'haL': 0, 'uR': (.30, -.45, .85), 'elR': (.2, -1, .3), 'ebR': 30, 'twR': 90}, **{**SIDEL2, 'gear': sidemat}, leg='fk')
ex("Runner's Stretch", 'hf h.7 g.4 ca.3', [dict(hip=(0, .45, .06), lean=80), dict(hip=(0, .42, .13), lean=82, nod=-6)], 6.0, SLOW, {**HK, 'fzR': .52, 'fzL': -.50, 'tip': 30, 'hL': (.20, 0, .42), 'hR': (.22, 0, .44), 'th': (0, 1, .1), 'el': (.6, -.4, -.6)}, root='fix', arm='flat', gear=HKM, camera=(1, .2, .5))

# --- throws and kettlebell
from sets.n_power import thrown, BH
seq('Overhead Slam', 'la co.9 tr.6 sd.5 g.5 h.4', [(0, dict(drop=.01, lean=2, h=(-.055, -.10, .36))), (.18, dict(drop=-.012, lean=-6, fp=12, h=(-.05, .62, .08))), (.30, dict(drop=.10, lean=46, nod=-16, h=(-.055, -.38, .44))), (.40, dict(drop=.13, lean=52, nod=-18, h=(-.055, -.44, .40))), (.66, dict(drop=.15, lean=50, nod=-18, h=(-.055, -.46, .40))), (.84, dict(drop=.03, lean=10, h=(-.055, -.12, .38)))], 2.6, dict(fw=.105, fo=14, kn=(.3, 0, 1), **BH), arm='ik', root='bal', fast=True, gear=thrown((.33, .64), lambda g: V(0, .17, .62)), camera=(1, .16, .7))
KH = lambda **m: {k.replace('h', 'hR', 1) if k == 'h' else k: v for k, v in m.items()}
seq('Kettlebell Hang Clean', 'g h.8 fd.6 tp.5 q.5 fa.4 bi.3', [(0, dict(drop=.06, lean=50, hR=(-.06, -.52, -.22), nod=-14)), (.16, dict(drop=.01, lean=8, hR=(-.02, -.58, .20))), (.26, dict(drop=.0, lean=-2, hR=(.0, -.28, .28), elR=(.7, -.6, -.5))), (.36, dict(drop=.025, lean=0, hR=KR['h'], elR=KR['el'], thR=KR['th'])), (.56, dict(drop=.004, hR=KR['h'], elR=KR['el'], thR=KR['th'])), (.72, dict(drop=.0, lean=-2, hR=(.0, -.28, .28), elR=(.7, -.6, -.5))), (.86, dict(drop=.02, lean=14, hR=(-.02, -.56, .22)))], 3.6, {**KS, 'uL': (.55, -1, .05), 'elL': (.3, 0, -1), 'ebL': 14, 'twL': 72}, arm='ik', armL='fk', root='bal', prop='kettlebell-rack', held='R', load=.2, fast=True)

# --- recumbent bike: the seat has a back, the crank is in front of the hips
from sets.r_cardio import cycle, both, CR
from sets.r_cardio import sin, cos
def recumbent(name, sec, m='q g.8 h.7 ca.6'):
    BB = V(0, .40, .40); HIP = (.60, -.30)
    def f(p):
        def ft(q): return dict(fz=float(BB[2] - .03 + CR * sin(q)), fy=float(BB[1] + CR * cos(q) + .014), fp=-30 + 12 * sin(q - .12))
        out = both(ft(p), ft(p + .5)); out.update(hip=(0, HIP[0] + .004 * cos(2 * p), HIP[1]), lean=-30); return out
    def g_(g):
        S = g.S; bb = V(0, BB[1] * S, BB[2] * S); seat = V(0, (HIP[0] - .13) * S, (HIP[1] - .08) * S)
        g.box(seat, [.40, .07, .40], DARK, .03); g.box(seat + V(0, .30, -.36), [.40, .58, .07], DARK, .03); g.beam([0, .05, seat[2] - .30], [0, .05, bb[2] + .10], .08); g.beam([0, .05, seat[2]], seat - V(0, .04, 0), .07)
        g.beam([0, .05, bb[2] - .05], bb, .07); g.box([0, .03, bb[2] + .12], [.50, .06, .08]); g.box([0, .03, seat[2] - .30], [.50, .06, .08]); g.beam(seat + V(0, .30, -.36), seat + V(0, .62, -.36), .04)
        for s in (-1, 1): g.beam(seat + V(s * .22, -.02, .04), seat + V(s * .32, .10, .16), .025); g.tube(seat + V(s * .32, .10, .10), seat + V(s * .32, .10, .24), .018, RUBBER)
        g.fix(0, .24, .24, FRAME, bb - V(.03, 0, 0), bb + V(.03, 0, 0))
        for s, k, q in ((-1, 'L', 0.), (1, 'R', .5)):
            pd = lambda i, q=q, s=s: bb + V(s * .045, CR * S * cos(i / g.n + q), CR * S * sin(i / g.n + q)); g.move(1, .030, .018, STEEL, lambda i, s=s: bb + V(s * .045, 0, 0), pd); foot_ = lambda i, z, k=k: g.sole(k, i, .020, .045 + z); g.move(1, .10, .020, DARK, lambda i, w=foot_: w(i, -.04), lambda i, w=foot_: w(i, .045))
    cycle(name, m, f, sec, base=dict(fw=.075, fo=3, kn=(.08, .2, 1), th=(0, 1, .1), el=(.3, -1, -.2), h=(.32, HIP[0] + .0, HIP[1] + .20), nod=-4), root='fix', arm='ik', hand='w', soft=True, rig='grip', gear=g_, camera=(1, .14, .45))
recumbent('Recumbent Bike', .80)

# --- Smith machine leg press: lying under the bar, the feet push it up
def smith_feet(g):
    mid = lambda i: (g.sole('L', i, .0, .06) + g.sole('R', i, .0, .06)) / 2 + V(0, .02, 0)
    g.bars = np.array([mid(i) for i in range(g.n)]); g.live = (*g.live[:2], np.array(g.over(mid)))
    smith(g); g.mat(-1.1, .8)
ex('Smith Machine Leg Press', 'q g.8 h.4', [dict(hf=212, kb=104, ap=14), dict(hf=184, kb=14, ap=8)], 3.6, LOWER, {**LYB, 'u': (.55, -1, -.02), 'el': (1, 0, -.2), 'eb': 10, 'tw': 175, 'fw': .085}, **{**LYW, 'gear': smith_feet, 'camera': (.45, .5, 1)})

# --- a kettlebell handed from one hand to the other: who holds it is given by the share of the loop
def handoff(owner, r=.09):
    def g_(g):
        k = lambda i: owner((i / g.n) % 1); c = lambda i: g.grip(k(i), i) + V(0, -.16, 0)
        g.move(2, 2 * r, 2 * r, 0x2B2F33, lambda i: c(i) - V(0, r, 0), lambda i: c(i) + V(0, r, 0))
        g.rod(lambda i: g.grip(k(i), i) - g.across(k(i), i) * .06, lambda i: g.grip(k(i), i) + g.across(k(i), i) * .06, .013, 0x2B2F33)
        for s_ in (-1, 1): g.rod(lambda i, s_=s_: g.grip(k(i), i) + g.across(k(i), i) * s_ * .06, lambda i, s_=s_: c(i) + g.across(k(i), i) * s_ * .07 + V(0, .06, 0), .013, 0x2B2F33)
    return g_
PASSB = dict(fw=.16, fo=20, kn=(.5, 0, 1), drop=.10, lean=58, nod=-14, th=(-1, 0, 0), el=(.6, -.6, -.3))
MEET = lambda: dict(hL=(.03, -.56, -.06), hR=(.03, -.56, -.06))
ex('Kettlebell Pass Between The Legs', 'g h.8 lb.6 co.5 fa.4', [MEET(), dict(hR=(.34, -.48, .22), hL=(.12, -.46, .26)), MEET(), dict(hL=(.34, -.48, .22), hR=(.12, -.46, .26))], 3.6, [0, .25, .5, .75], PASSB, flow=True, arm='ik', root='bal', rig='grip', gear=handoff(lambda t: 'L' if t < .5 else 'R'), camera=(.8, .16, 1))
FRONT = lambda: dict(hL=(.06, -.50, .20), hR=(.06, -.50, .20))
ex('Kettlebell Figure 8', 'g h.8 lb.6 co.6 ob.4 fa.4', [FRONT(), dict(hR=(.03, -.58, -.12), hL=(.16, -.44, .16)), dict(hR=(.30, -.50, -.02), hL=(.04, -.58, -.12)), FRONT(), dict(hL=(.03, -.58, -.12), hR=(.16, -.44, .16)), dict(hL=(.30, -.50, -.02), hR=(.04, -.58, -.12))], 4.8, [0, .16, .33, .5, .66, .83], PASSB, flow=True, arm='ik', root='bal', rig='grip', gear=handoff(lambda t: 'L' if t < .25 else 'R' if t < .75 else 'L'), camera=(.8, .16, 1))

# --- sledgehammer onto a tyre, and a tyre flip
TYRE = 0x222528
def tyre_flat(z, d=1.0, t=.26):
    def g_(g): g.fix(0, d, d, TYRE, [0, 0, z * g.S], [0, t, z * g.S]); g.fix(0, d * .45, d * .45, 0x3A3F44, [0, t - .005, z * g.S], [0, t + .002, z * g.S])
    return g_
def sledge(z):
    def g_(g):
        tyre_flat(z)(g); d = lambda i: unit(g.grip('R', i) - g.grip('L', i)); head = lambda i: g.grip('L', i) + d(i) * .80
        g.rod(lambda i: g.grip('L', i) - d(i) * .05, head, .016, WOOD); g.move(0, .11, .11, DARK, lambda i: head(i) - g.across('L', i) * .0 - V(.09, 0, 0) * 0 + np.cross(d(i), V(1, 0, 0)) * .10, lambda i: head(i) - np.cross(d(i), V(1, 0, 0)) * .10)
    return g_
SL = dict(fzL=.20, fzR=-.16, fw=.11, fo=12, kn=(.3, 0, 1), th=(0, 1, 0), el=(.6, -.8, .2))
ex('Sledgehammer Swings', 'co ob.8 la.7 sd.5 fa.6 g.4', [dict(drop=.10, lean=42, hL=(-.15, -.26, .26), hR=(-.15, -.40, .44)), dict(drop=.0, lean=0, twist=-30, hL=(-.32, .20, .10), hR=(.0, .40, .0)), dict(drop=-.01, lean=-6, hL=(-.16, .58, .08), hR=(-.16, .60, -.10)), dict(drop=.11, lean=44, hL=(-.15, -.26, .26), hR=(-.15, -.40, .44))], 2.4, [0, .30, .48, .70], {**SL}, flow=True, arm='ik', root='bal', rig='grip', fast=True, gear=sledge(.90), camera=(1, .16, .6))

def flip_tyre(D=1.25, r=.17, n=36, gap=.015, NEAR=-.02):
    """A tyre (a fat ring, so the hole shows) lying in front of the feet, hinged on its far edge. In every frame it
    turns to the tilt at which its surface meets the middle of the palms, so the hands always touch it."""
    R = D / 2 - r
    def g_(g):
        near = g.mid(0)[2] + NEAR; P = V(0, 0, near + D - r)      # where the far side of the ring lies
        def centre(a): return V(0, r, P[2] + r * a) + R * V(0, np.sin(a), -np.cos(a))      # the far side rolls on the floor
        def axis(a): return V(0, np.cos(a), np.sin(a))
        def dist(q, a):
            v = q - centre(a); ax = axis(a); h = v @ ax; s = np.linalg.norm(v - ax * h); return np.hypot(s - R, h) - r
        grid = np.radians(np.arange(0, 115.5, .5))
        def tilt(i):
            d = np.array([min(dist(g.grip(k, i), a) for k in 'LR') for a in grid]); k = int(np.argmin(abs(d - gap))); return grid[k], d[k]
        T = g.over(tilt); A = [a for a, _ in T]
        def ring(j):
            def at(i):
                a = A[i]; ax = axis(a); u = X; w = np.cross(ax, u); t = 2 * np.pi * j / n; return centre(a) + R * (np.cos(t) * u + np.sin(t) * w)
            return at
        for j in range(n): g.move(0, 2 * r, 2 * r, TYRE, ring(j), ring(j + 1))
    return g_
TF = dict(fw=.13, fo=16, kn=(.4, 0, 1), th=(0, 1, .3), el=(.6, -.8, -.2))
ex('Tire Flip', 'g q.9 h.8 lb.7 ch.5 tr.5 sd.5 ca.4', [dict(drop=.30, lean=58, nod=-16, h=(.06, -.70, .46)), dict(drop=.20, lean=46, nod=-10, h=(.06, -.70, .63)), dict(drop=.10, lean=32, hip=(0, 0, .20), fzR=.35, h=(.06, -.40, .46)), dict(drop=.04, lean=34, hip=(0, 0, .36), fzR=.70, fzL=.30, h=(.04, -.11, .40), el=(.3, -.5, -1)), dict(drop=.10, lean=32, hip=(0, 0, .20), fzR=.35, h=(.06, -.40, .46)), dict(drop=.20, lean=46, nod=-10, h=(.06, -.70, .63))], 5.6, [0, .17, .30, .46, .64, .82], {**TF}, flow=True, arm='ik', root='bal', rig='palm', gear=flip_tyre(), camera=(1, .16, .6))

# --- RepDB exercises, batch 1: variants of upstream helpers
from sets.j_arms import curl, c as cu, U as CU, BI, over, OEB
from sets.e_glutes import calf
from sets.b_lunge import split, M as LM, DB as LDB, GOB as LGOB
from sets.d_hinge import carry, CM as CCM, thrust, on_hips
from sets.l_pulls import pullup, HOLDK
from sets.k_rows import KN
def keys_of(name): return [dict(k) for k in next(e for e in ALL if e['name'] == name)['spec']['keys']]
def with_(name, extra):
    old = next(e for e in ALL if e['name'] == name)['gear']; return lambda g: (old(g) if old else 0, extra(g))
like('Barbell Curl', 'EZ-Bar Curl', prop='ez')
like('Close-Grip Barbell Curl', 'Close-Grip EZ Bar Curl', prop='ez')
like('Dumbbell Curl', 'Standing Dumbbell Reverse Curl', 'fa bi.7', each=dict(tw=176))
like('Dumbbell Standing Single Arm Curl', 'One Arm Kettlebell Bicep Curl', prop='kettlebell')
K_ = keys_of('Kettlebell Curl'); like('Kettlebell Curl', 'Kettlebell Curl Iso Hold', 'bi fa.6', keys=[{**K_[1], 'eb': 88}, {**K_[1], 'eb': 90}], times=HOLD, seconds=4.0)
calf('Standing Barbell Calf Raise', base=back_bar(), prop='bar', arm='bar', barf='back')
calf('Standing Dumbbell Calf Raise', base=HANG, prop='dumbbell', held='LR')
calf('Bodyweight Calf Raise', base=HIPS)
C_ = keys_of('Bodyweight Calf Raise'); like('Bodyweight Calf Raise', 'Calf Raise Hold', keys=[C_[1], {**C_[1], 'drop': C_[1].get('drop', 0)}], times=HOLD, seconds=4.0)
split('Split Squats', LM, HIPS)
split('Split Squat with Dumbbells', LM + ' fa.3', HANG, **LDB)
like('Dumbbell Sumo Squat', 'Sumo Squat', 'ad g.9 q.85 h.4', base=dict(h=None, th=None, **CHEST), prop=None, arm='fk')
like('Heel Elevated Dumbbell Front Squat', 'Heel-Elevated Squat', 'q g.6 ad.4', base=dict(**CHEST), prop=None, held=None, arm='fk')
like('Dumbbell Overhead Squat', 'Overhead Squat', 'q g.8 sd.7 co.5 ub.5 ad.4', each=dict(u=(.62, 1, -.04)), base=dict(el=(1, 0, -.2), tw=178), prop='bar', held=None)
like('Barbell Upright Row', 'Smith Machine Upright Row', gear=smith)
like('Good Mornings', 'Smith Machine Good Morning', gear=smith)
like('Barbell Hip Thrust', 'Smith Machine Hip Thrust', gear=with_('Barbell Hip Thrust', smith))
like('Barbell Reverse Lunge', 'Smith Machine Reverse Lunge', gear=smith)
like('Barbell Split Squat', 'Smith Machine Split Squat', gear=smith)
like('Dumbbell Goblet Forward Lunge', 'Kettlebell Goblet Lunge', prop='goblet-kettlebell')
like('Dumbbell Reverse Lunge', 'Kettlebell Reverse Lunge', prop='kettlebell')
pullup('Close-Grip Pull-Ups', 'la bi.6 ub.8 rd.4 fa.5', gw=.10, el=(.4, -1, -.2))
P_ = keys_of('Pull Ups'); like('Pull Ups', 'Flexed Arm Hang', 'la bi.8 fa.7 ub.6', keys=[P_[1], P_[1]], times=HOLD, seconds=4.0)
OHC = dict(u=(.14, 1, .02), el=(1, 0, -.2), eb=6, tw=90)
carry('Dumbbell Overhead Carry', 'sd co.8 tp.6 tr.4 ob.5', {}, base={**{k + 'L': v for k, v in OHC.items()}, **{k + 'R': v for k, v in HANG.items()}}, prop='dumbbell', held='L', rig='overhead')
carry('Double Dumbbell Overhead Carry', 'sd co.8 tp.7 tr.5', OHC, prop='dumbbell', held='LR', rig='overhead')
carry('Kettlebell Overhead Carry', 'sd co.8 tp.6 tr.4 ob.5', {}, base={**{k + 'L': v for k, v in OHC.items()}, **{k + 'R': v for k, v in HANG.items()}}, prop='kettlebell', held='L', rig='overhead')
carry('Double Kettlebell Overhead Carry', 'sd co.8 tp.7 tr.5', OHC, prop='kettlebell', held='LR', rig='overhead')
over('Standing Dumbbell Triceps Extension', None, base={'lean': 0, 'u': (.06, 1, .02), 'el': (.12, .3, 1)}, keys=[dict(eb=124), dict(eb=8)], prop='goblet-dumbbell', root='bal')
over('Kettlebell Overhead Triceps Extension', None, base={'lean': 0, 'u': (.06, 1, .02), 'el': (.12, .3, 1)}, keys=[dict(eb=124), dict(eb=8)], prop='goblet-kettlebell', root='bal')
over('EZ-Bar Overhead Tricep Extension', None, base={'lean': 0, 'u': (.10, 1, .02), 'el': (.12, .3, 1), 'tw': 178}, keys=[dict(eb=124), dict(eb=8)], prop='ez', root='bal')
over('Barbell Overhead Extension', None, base={'lean': 0, 'u': (.10, 1, .02), 'el': (.12, .3, 1), 'tw': 178}, keys=[dict(eb=124), dict(eb=8)], prop='bar-light', root='bal')

# --- RepDB batch 2: push-ups and planks
from sets.g_push import box as pbox, bench_x, feet_bench
pushup('Push-Ups - Close Triceps Position', 'tr ch.8 fd.6 co.4', wide=.13, el=(.35, .1, -1), low=.24)
pushup('Deficit Push Ups', 'ch tr.8 fd.7 co.4', hy=.10, low=.16, gear=pbox(.10))
def band_back(g):
    back = lambda i: (g.at('neck', i) * .7 + g.at('waist', i) * .3) + V(0, .17, 0)
    g.stretch(lambda i: g.grip('L', i), back, .03); g.stretch(back, lambda i: g.grip('R', i), .03)
pushup('Banded Push-Up', 'ch tr.8 fd.7 co.4', gear=band_back)
PH = lambda k: [k[0], {**k[0], 'bend': 1}]
pushup('Incline Plank Hold', 'co fd.5 tr.3 g.3', hy=.44, gear=bench_x(.44), keys=PH, times=HOLD, sec=4.0)
pushup('Bench Decline Plank Hold', 'co fd.6 tr.3 g.3', fy=.42, arm=.492, gear=feet_bench(.42), keys=PH, times=HOLD, sec=4.0)
pushup('Single-Arm Plank', 'co ob.8 fd.6 g.4', wide=.16, base=dict(ha=9), armL='fk', hand=dict(uL=(.08, .12, 1), elL=(1, 0, .2), ebL=6, twL=90), keys=PH, times=HOLD, sec=4.0)
pushup('Plank Knee Tuck', 'co hf.7 fd.5 q.3', keys=lambda k: [k[0], {**k[0], 'hfR': 56, 'kbR': 108}, k[0], {**k[0], 'hfL': 56, 'kbL': 108}], times=[0, .25, .5, .75], flow=True, sec=3.2)
for _k in (1, 3): _p = ALL[-1]['spec']['base']['pin']; ALL[-1]['spec']['keys'][_k]['pin'] = (_p[0], _p[1] + 0.072, _p[2])
pushup('Spiderman Push-Up', 'ch tr.7 fd.7 ob.6 hf.5', keys=lambda k: [k[0], {**k[1], 'hfR': 58, 'kbR': 100, 'haR': 66, 'hrR': 10}, k[0], {**k[1], 'hfL': 58, 'kbL': 100, 'haL': 66, 'hrL': 10}], times=[0, .25, .5, .75], flow=True, sec=4.4)
for _k in (1, 3): _p = ALL[-1]['spec']['base']['pin']; ALL[-1]['spec']['keys'][_k]['pin'] = (_p[0], _p[1] + 0.146, _p[2])

# --- RepDB batch 3: kettlebell, dumbbell and barbell power moves
from sets.n_power import JM, RACK as JRACK, DIPJ, DRIVE, OH as JOH
LOOSE_L = {k + 'L': v for k, v in LOOSE.items()}
like('Kettlebell Swing', 'One-Arm Kettlebell Swings', 'g h.95 lb.6 co.6 ob.4 fd.4 fa.5', armL='fk', base=LOOSE_L)
like('Kettlebell Swing', 'One-Arm Dumbbell Swing', 'g h.95 lb.6 co.6 ob.4 fd.4 fa.5', armL='fk', base=LOOSE_L, prop='dumbbell')
seq('Push Press', 'fd sd.8 tr.8 q.6 g.5 co.4', [(0, JRACK), (.14, JRACK), (.26, DIPJ), (.38, DRIVE), (.52, JOH), (.66, JOH), (.85, {**JRACK, 'drop': .02})], 3.6, CB, **{**OL, 'shy': False})
like('Dumbbell Push Press', 'One-Arm Dumbbell Push Press', 'fd sd.8 tr.8 q.6 g.5 ob.4', held='L', armR='fk', base={k + 'R': v for k, v in HANG.items()})
KOH = dict(h=(.0, .63, .0), el=(1, -.4, .3), th=(-.9, 0, -.45), sh=(-.004, .03, 0))
KRK = lambda **m: dict(**KR, **m)
DKB = dict(arm='ik', root='bal', prop='kettlebell-rack', held='LR', load=.25, fast=True)
seq('Double Kettlebell Jerk', 'fd sd.8 tr.8 q.7 g.5 tp.4', [(0, KRK(drop=.004)), (.14, KRK(drop=.004)), (.26, KRK(drop=.075, lean=3)), (.36, dict(drop=-.02, fp=18, h=(.0, .30, .12), el=(1, -.6, .3), th=(-.9, 0, -.45))), (.44, dict(KOH, drop=.09, lean=2)), (.56, dict(KOH, drop=.004)), (.70, dict(KOH, drop=.004)), (.86, KRK(drop=.01))], 3.8, KS, **DKB)
seq('Double Kettlebell Split Jerk', 'fd sd.8 tr.8 q.8 g.6 tp.4', [(0, KRK(drop=.004)), (.12, KRK(drop=.004)), (.24, KRK(drop=.075, lean=3)), (.33, dict(drop=-.02, fp=18, h=(.0, .30, .12), el=(1, -.6, .3), th=(-.9, 0, -.45))), (.42, dict(KOH, drop=.13, fzR=.34, fzL=-.40, fpL=40, knL=(.06, -.35, 1))), (.54, dict(KOH, drop=.13, fzR=.34, fzL=-.40, fpL=40, knL=(.06, -.35, 1))), (.68, dict(KOH, drop=.004)), (.78, dict(KOH, drop=.004)), (.90, KRK(drop=.01))], 4.4, KS, **DKB)
seq('Double Kettlebell Dead Clean', 'g h.8 fd.6 tp.6 q.7 fa.4', [(0, dict(drop=.30, lean=52, h=(-.08, -.58, .04), nod=-14)), (.16, dict(drop=.05, lean=20, h=(-.06, -.58, .12))), (.26, dict(drop=.0, lean=-2, h=(.0, -.28, .28), el=(.7, -.6, -.5))), (.36, KRK(drop=.025, lean=0)), (.54, KRK(drop=.004)), (.70, dict(drop=.0, lean=-2, h=(.0, -.28, .28), el=(.7, -.6, -.5))), (.86, dict(drop=.30, lean=52, h=(-.08, -.58, .04), nod=-14))], 3.8, KS, **DKB)
seq('Kettlebell Rack Hold', 'co fd.5 ub.6 g.3', [(0, KRK(drop=.004)), (.5, KRK(drop=.004, lean=1))], 4.0, KS, **DKB)
like('Pistol Squat', 'Kettlebell Pistol Squat', 'q g.9 ad.4 hf.4 co.4', base=dict(GOBLET), arm='ik', af='c', prop='goblet-kettlebell')
like('Pistol Squat', 'Dumbbell Pistol Squat', 'q g.9 ad.4 hf.4 co.4', base=dict(GOBLET), arm='ik', af='c', prop='goblet-dumbbell')

# --- RepDB batch 4: standing yoga poses and stretches
from sets.e_glutes import STANDR, FK1
UPA = dict(u=(.10, 1, .06), el=(1, 0, -.2), eb=8, tw=90)
PRAY = dict(u=(.30, -1, .30), el=(-.6, .6, .5), eb=120, tw=40)
RPR = dict(h=(-.16, -.30, .26), th=(0, 1, 0), el=(1, -.3, -.2))
SIDEA = dict(u=(1, .0, .04), el=(0, -.2, -1), eb=6, tw=90); FWDA = dict(u=(.10, .05, 1), el=(1, 0, -.2), eb=8, tw=90)
def stand(name, m, a, b, base={}, sec=6.0, **kw): hold(name, m, a, b, {**STAND, **base}, sec=sec, **{'root': 'high', 'camera': (.7, .2, 1), **kw})
def one(name, m, a, b, base={}, sec=6.0, **kw): hold(name, m, a, b, {**STANDR, **base}, sec=sec, **{**FK1, 'camera': (.7, .2, 1), **kw})
stand('Mountain Pose', 'co g.4 q.3 ub.3', dict(sh=(0, 0, 0)), dict(sh=(0, .006, -.006), nod=-2), {'fw': .05, 'u': (.20, -1, .05), 'el': (.3, 0, -1), 'eb': 8, 'tw': 60})
one('Tree Pose', 'g ab.6 ad.6 co.5 ca.4', dict(**UPA), dict(**UPA, side=1), {'hfL': 38, 'kbL': 140, 'haL': 54, 'hrL': 46, 'apL': 30, **UPA}, )
stand('Chair Pose', 'q g.8 sd.5 lb.5', dict(drop=.17, lean=28, **UPA), dict(drop=.19, lean=30, **UPA), {'fw': .05, 'kn': (.05, 0, 1)})
stand('Revolved Chair Pose', 'q g.7 ob.8 ub.4', dict(drop=.18, lean=40, twist=-34, look=-16, **RPR), dict(drop=.19, lean=42, twist=-40, look=-20, **RPR), {'fw': .05, 'kn': (.05, 0, 1)}, arm='ik', rig='grip')
CRES = dict(drop=.17, lean=2, hip=(0, 0, .0), fzR=.46, fzL=-.60, fpL=56, knL=(.06, -.35, 1), knR=(.12, 0, 1))
stand('Crescent Lunge', 'hf q.8 g.6 sd.4', dict(**CRES, **UPA), dict(**CRES, **UPA, bend=-6, nod=6), {'fw': .07})
stand('Revolved Crescent Lunge', 'hf q.7 ob.8 g.5', {**CRES, 'lean': 30, 'twist': -38, 'look': -18, **RPR}, {**CRES, 'lean': 32, 'twist': -44, 'look': -22, **RPR}, {'fw': .07}, arm='ik', rig='grip')
W1 = dict(drop=.15, lean=0, fzR=.44, fzL=-.58, foL=40, fpL=6, knL=(.3, 0, 1), knR=(.12, 0, 1))
stand('Warrior I', 'q g.7 hf.7 sd.4', dict(**W1, **UPA), dict(**W1, **UPA, bend=-5, nod=6), {'fw': .10})
W2 = dict(drop=.13, fw=.42, foL=86, foR=8, hip=(.16, 0, 0), knL=(1, 0, .1), knR=(.1, 0, 1), look=-70)
stand('Warrior II', 'q g.7 ad.6 sd.6', dict(**W2, **SIDEA), {**W2, **SIDEA, 'drop': .16}, {})
W2S = {**W2, 'drop': .005, 'fw': .36, 'hip': (.04, 0, 0), 'knL': (.1, 0, 1)}; VERT = dict(uL=(.10, -1, .04), uR=(.10, 1, .04))
stand('Triangle Pose', 'ob h.7 ad.6 co.5', {**W2S, **SIDEA, **VERT, 'side': -56}, {**W2S, **SIDEA, **VERT, 'side': -60}, {})
stand('Extended Side Angle Pose', 'ob q.7 ad.7 g.5', {**W2, **SIDEA, 'side': -50, 'uL': (.10, -1, .10), 'uR': (-.7, .7, .05)}, {**W2, **SIDEA, 'side': -54, 'uL': (.10, -1, .10), 'uR': (-.7, .7, .05)}, {})
one('Warrior III', 'g h.8 lb.6 co.6 sd.3', dict(lean=88, hfL=-88, kbL=4, apL=30, **FWDA), dict(lean=90, hfL=-90, kbL=4, apL=30, **FWDA), {'drop': .02})
one('Half Moon Pose', 'g ab.8 ob.6 co.5 h.5', dict(lean=108, pturn=-70, hfL=-30, haL=70, kbL=4, **SIDEA, uR=(.10, -1, .05), uL=(.10, 1, .05)), dict(lean=110, pturn=-74, hfL=-30, haL=74, kbL=4, **SIDEA, uR=(.10, -1, .05), uL=(.10, 1, .05)), {'drop': .03, 'twR': 180, 'wrR': -80})
one('Dancer Pose', 'hf q.7 g.6 ch.4 sd.4', dict(lean=28, hfL=-34, kbL=122, apL=30, uL=(.25, -.55, -.80), elL=(1, 0, -.3), ebL=12, twL=170, uR=(.10, .70, .70), elR=(1, 0, -.2), ebR=8, twR=90), dict(lean=36, hfL=-46, kbL=124, apL=30, uL=(.25, -.45, -.86), elL=(1, 0, -.3), ebL=12, twL=170, uR=(.10, .65, .75), elR=(1, 0, -.2), ebR=8, twR=90), {'drop': .015})
FOLDA = dict(u=(.14, -1, .14), el=(1, 0, -.2), eb=10, tw=90)
one('Standing Split', 'h g.8 lb.5', dict(lean=125, hfL=-120, kbL=6, apL=30, nod=10), dict(lean=125, hfL=-134, kbL=6, apL=30, nod=12), {'drop': .03, 'tip': 40, 'hL': (.15, 0, .30), 'hR': (.15, 0, .30), 'th': (0, 1, .2), 'el': (.5, -.5, -.6)}, arm='flat')
stand('Standing Forward Fold', 'h lb.7 ca.4', dict(lean=112, bend=18, nod=16), dict(lean=118, bend=22, nod=20), {'fw': .05, 'tip': 40, 'hL': (.16, 0, .22), 'hR': (.16, 0, .22), 'th': (0, 1, .2), 'el': (.5, -.5, -.6)}, arm='flat')
ex('Standing Forward Fold to Half Lift', 'h lb.8 ub.4', [dict(lean=118, bend=22, nod=20, hL=(.16, 0, .22), hR=(.16, 0, .22), tip=40), dict(lean=80, bend=-6, nod=-8, hL=(.13, .50, .02), hR=(.13, .50, .02), hp=-90, tip=0)], 5.6, [(0, 0), (.08, 0), (.38, 1), (.62, 1), (.92, 0), (1, 0)], {**STAND, 'fw': .05, 'th': (0, 1, .2), 'el': (.5, -.5, -.6)}, root='high', arm='flat', camera=(.7, .2, 1))
stand('Wide-Legged Forward Fold', 'h ad.7 lb.6', dict(lean=104, bend=22, nod=14), dict(lean=104, bend=24, nod=18), {'fw': .36, 'fo': 4, 'drop': .03, 'h': (.15, 0, .10), 'th': (0, 1, .2), 'el': (.5, -.5, -.6)}, arm='flat')
stand('Pyramid Pose', 'h lb.5 ca.4', dict(lean=110, bend=10, nod=12), dict(lean=115, bend=14, nod=14), {'fw': .07, 'fzR': .30, 'fzL': -.36, 'foL': 30, 'tip': 40, 'hL': (.18, 0, .32), 'hR': (.18, 0, .32), 'th': (0, 1, .2), 'el': (.5, -.5, -.6)}, arm='flat')
stand('Standing Side Bend', 'ob la.6 co.4', dict(side=0, **UPA), dict(side=-24, pside=2, **UPA), {'fw': .07})
ex('Standing Side Bend Flow', 'ob la.6 co.4', [dict(side=-24, pside=2), dict(side=0), dict(side=24, pside=-2), dict(side=0)], 6.0, None, {**STAND, **UPA, 'fw': .07}, flow=True, root='high', camera=(.3, .2, 1))
stand('Tandem Stance', 'ca ab.6 co.5 g.4', dict(sh=(0, 0, 0)), dict(side=1.2, pside=-1), {'fw': .0, 'fzR': .14, 'fzL': -.14, **HIPS})
ex('Torso Twists', 'ob co.6 ub.4', [dict(twist=-40, look=-14), dict(twist=0), dict(twist=40, look=14), dict(twist=0)], 3.6, None, {**STAND, **CHEST, 'fw': .10}, flow=True, root='high', camera=(.6, .25, 1))
from sets.a_squat import box_behind
one('Standing Elevated Quad Stretch', 'q hf.8', dict(hfL=-28, kbL=104, apL=40), dict(hfL=-30, kbL=104, apL=40, hip=(0, 0, .01)), {**HIPS, 'drop': .03}, gear=lambda g: (lambda q: g.box([q[0], (q[1] - .08) / 2, q[2] - .10], [.42, q[1] - .08, .40], 0xC9A67B, .015))(g.at('ankleL', 0)))
stand('Standing Gastrocnemius Calf Stretch', 'ca h.5', dict(lean=34, nod=-6), dict(lean=42, nod=-8), {'fw': .07, 'fzR': .34, 'fyR': .10, 'fpR': -34, 'knR': (.02, 0, 1), 'drop': .03, 'knL': (.12, 0, 1), 'uR': (.10, -.25, 1), 'elR': (1, 0, -.2), 'ebR': 6, 'twR': 90, 'uL': (.35, -1, .25), 'elL': (.6, -.2, -.8), 'ebL': 40, 'twL': 60}, gear=lambda g: g.box([.10 * g.S, .05 * g.S, .34 * g.S], [.30, .10 * g.S, .32], WOOD, .012))
stand('Side Neck Stretch', 'ne tp.8', dict(tilt=0), dict(tilt=32, side=2), {'fw': .07, 'uR': (.30, -1, .05), 'elR': (.3, 0, -1), 'ebR': 10, 'twR': 60, 'uL': (.20, .95, .25), 'elL': (-1, .2, .2), 'ebL': 130, 'twL': 90}, camera=(.3, .12, 1))
stand('Cross-Body Shoulder Stretch', 'rd sd.6 ub.4', dict(uR=(-.95, .0, .30)), dict(uR=(-.95, .02, .20)), {'fw': .07, 'elR': (0, -.2, 1), 'ebR': 8, 'twR': 90, 'uL': (.10, -.35, 1), 'elL': (-1, .3, .2), 'ebL': 105, 'twL': 90})
stand('Overhead Triceps Stretch', 'tr la.6', dict(uR=(.04, 1, -.06)), dict(uR=(-.04, 1, -.10)), {'fw': .07, 'elR': (-.3, 0, -1), 'ebR': 150, 'twR': 90, 'uL': (.40, .9, .12), 'elL': (1, .5, 0), 'ebL': 125, 'twL': 90}, rig='grip')
def doorway(g):
    # a door frame just in front of the forearms: the person leans through the opening, the forearms press on the
    # frame's near face (the side the front camera does not see)
    z = np.percentile(g.skin(['gripL', 'gripR', 'fore0L', 'fore1L', 'fore2L', 'fore0R', 'fore1R', 'fore2R'], every=1)[:, 2], 99.7)
    for k in 'LR':
        xs = [abs(g.at('elbow' + k, i)[0]) for i in range(g.n)] + [abs(g.grip(k, i)[0]) for i in range(g.n)]; s = np.sign(g.at('elbow' + k, 0)[0]); a, b = min(xs) - .02, max(xs) + .06
        g.box([s * (a + b) / 2, 1.05, z + .07], [b - a, 2.1, .14], 0xDDE2E6, .01)
    w = 2 * max(abs(g.at('elbow' + k, 0)[0]) for k in 'LR') + .10; g.box([0, 2.12, z + .07], [w, .06, .14], 0xDDE2E6, .01)
stand('Doorway Chest Stretch', 'ch fd.8 bi.3', dict(hip=(0, 0, .02), lean=4, u=(1, .02, -.02)), dict(hip=(0, 0, .10), lean=8, u=(1, .02, -.40)), {'fw': .07, 'fzR': .12, 'fzL': -.12, 'el': (0, -1, .15), 'eb': 92, 'tw': 90, 'wr': 12}, gear=doorway)

# --- RepDB batch 5: on the back
LYA = dict(u=(.30, -1, -.02), el=(1, 0, -.2), eb=8, tw=176); TA = dict(u=(1, -.05, -.02), el=(0, 1, -.1), eb=6, tw=176)
FLAT = dict(hf=91, kb=4, ap=14, ha=4)
floor('Corpse Pose', 'co ub.3', [dict(nod=4), dict(nod=5, sh=(0, .004, 0))], 6.0, HOLD, {**FLAT, 'ha': 8, 'ap': 30, 'u': (.45, -1, -.02), 'el': (1, 0, -.2), 'eb': 10, 'tw': 176}, **LEGF)
floor('Knee-to-Chest Stretch', 'g h.6 lb.5', [dict(hfR=214, kbR=118), dict(hfR=226, kbR=122)], 6.0, SLOW, {**FLAT, 'uR': (.12, -.62, .78), 'elR': (1, 0, -.4), 'ebR': 62, 'twR': 90, 'uL': (.30, -1, -.02), 'elL': (1, 0, -.2), 'ebL': 8, 'twL': 176}, **LEGF)
floor('Happy Baby Pose', 'g ad.8 lb.5 h.4', [dict(hf=236, kb=96, ha=44), dict(hf=242, kb=98, ha=48)], 6.0, SLOW, {'ap': 4, 'u': (.35, -.55, .80), 'el': (1, 0, .3), 'eb': 10, 'tw': 90}, **LEGF)
floor('Supine Spinal Twist', 'ob lb.7 g.5 ch.3', [dict(hfR=150, kbR=96, haR=-30, hrR=10), dict(hfR=152, kbR=98, haR=-38, hrR=12)], 6.0, SLOW, {**FLAT, **TA, 'look': -24}, **LEGF)
floor('Supine Windshield Wipers', 'ob co.8 lb.4', [dict(haR=36, haL=-36), dict(haR=2, haL=2), dict(haR=-36, haL=36), dict(haR=2, haL=2)], 4.4, None, {'hf': 180, 'kb': 92, 'ap': 10, 'ha': 2, **TA}, flow=True, **LEGF)
floor('Reclined Butterfly', 'ad g.5', [dict(ha=34), dict(ha=38)], 6.0, SLOW, {'hf': 150, 'kb': 122, 'hr': 0, 'ap': 6, **LYA}, **LEGF)
def legs_wall(g):
    h, n = g.at('hips'), g.at('neck'); d = 1 if h[2] > n[2] else -1; z = h[2] + d * .17; g.box([0, .80, z + d * .03], [1.5, 1.6, .06], 0xDDE2E6, .01); g.mat(min(n[2], z) - .5, max(n[2], z) + .05)
floor('Legs-Up-the-Wall Pose', 'h ca.4 lb.3', [dict(hf=180), dict(hf=182)], 6.0, HOLD, {'kb': 3, 'ap': -4, 'ha': 3, **LYA, 'u': (.55, -1, -.02)}, **{**LEGF, 'gear': legs_wall, 'camera': (1, .3, -.5)})
floor('Fish Pose', 'ch ub.7 ne.6 hf.4', [dict(bend=-18, nod=26, lean=-84), dict(bend=-24, nod=32, lean=-82)], 6.0, SLOW, {**FLAT, 'u': (.18, -1, -.10), 'el': (1, 0, -.2), 'eb': 20, 'tw': 176}, **LEGF)
floor('Cocoons', 'co hf.7 ob.3', [dict(bend=0, hf=96, kb=6), dict(bend=34, lean=-84, nod=10, hf=212, kb=120, u=(.14, -.2, 1))], 3.2, REP, {**OVER, 'ap': 16, 'ha': 2}, **LEGF)
floor('Scissor Kick', 'co hf.8 ad.4', [dict(hfL=122, hfR=106, haL=6, haR=6), dict(hfL=110, hfR=118, haL=2, haR=2), dict(hfL=106, hfR=122, haL=6, haR=6), dict(hfL=118, hfR=110, haL=2, haR=2)], 1.8, None, {'kb': 6, 'ap': 20, **TA, 'nod': 10}, flow=True, **LEGF)
like('Lying Leg Curl', 'Single Leg Lying Leg Curl', 'h ca.35 g.3', keys=[dict(kbR=6, kbL=6), dict(kbR=104, kbL=6)])

# --- RepDB batch 6: sitting on the floor (feet placed on the floor, hands flat)
from sets.q_mobility import SITF, FLO, A90
def sit(name, m, a, b, base, sec=6.0, times=SLOW, **kw): ex(name, m, [a, b], sec, times, {**SITF, 'fw': .1, **base}, **{**FLO, 'camera': (.7, .25, 1), **kw})
sit('90/90 Hold', 'g ab.7 ad.7 hf.5', dict(A90), {**A90, 'lean': -22}, {})
sit('Lean-Back 90/90 Hold', 'g ab.7 ad.7 hf.6 co.3', {**A90, 'lean': -40, 'h': (.26, 0, -.56)}, {**A90, 'lean': -44, 'h': (.26, 0, -.58)}, {})
sit('Butterfly Stretch', 'ad g.5', dict(lean=6, ft=(.06, -.02, .34), kn=(1, .35, .3)), dict(lean=16, nod=-8, ft=(.06, -.02, .34), kn=(1, .30, .3)), {'h': (.16, 0, .36), 'hy': 0})
sit('Easy Pose', 'g ad.4 co.3 lb.3', dict(lean=2, ftR=(-.16, -.01, .22), ftL=(-.16, -.02, .30), kn=(1, .3, .4)), dict(lean=3, ftR=(-.16, -.01, .22), ftL=(-.16, -.02, .30), kn=(1, .3, .4), sh=(0, .004, 0)), {'h': (.32, 0, .16), 'hy': 0})
sit('Seated Forward Fold', 'h lb.7 ca.4', dict(lean=36, bend=16, nod=10, ft=(.10, -.02, .90)), dict(lean=44, bend=20, nod=14, ft=(.10, -.02, .90)), {'h': (.17, 0, .62), 'hy': 0, 'kn': (.1, 1, 0)})
sit('Head-to-Knee Pose', 'h lb.6 ad.4', dict(lean=34, bend=14, nod=10, twist=-8, ftR=(.10, -.02, .90), ftL=(-.02, -.01, .26), knL=(1, .2, .3), knR=(.1, 1, 0)), dict(lean=42, bend=18, nod=14, twist=-10, ftR=(.10, -.02, .90), ftL=(-.02, -.01, .26), knL=(1, .2, .3), knR=(.1, 1, 0)), {'hR': (.12, 0, .62), 'hL': (-.06, 0, .62), 'hy': 0})
sit('Seated Straddle Stretch', 'ad h.7 lb.5', dict(lean=24, bend=10, ft=(.55, -.02, .62)), dict(lean=32, bend=14, ft=(.55, -.02, .62)), {'h': (.22, 0, .48), 'hy': 0, 'kn': (.1, 1, 0)})
sit('Seated Spinal Twist', 'ob lb.7 g.5', dict(twist=-34, look=-16, ftL=(.08, -.02, .86), ftR=(-.12, -.01, .38), knR=(.1, 1, .3), knL=(.1, 1, 0)), dict(twist=-42, look=-22, ftL=(.08, -.02, .86), ftR=(-.12, -.01, .38), knR=(.1, 1, .3), knL=(.1, 1, 0)), {'lean': -6, 'hR': (.22, 0, -.30), 'hL': (-.14, 0, .34), 'hy': 0})
FWD = dict(u=(.12, .10, 1), el=(1, 0, -.2), eb=8, tw=90); TARM = dict(u=(1, .0, .02), el=(0, -.2, -1), eb=6, tw=90)
sit('Boat Pose', 'co hf.8 q.4', dict(lean=-38, ft=(.08, .46, .58), kn=(.1, 1, 0), **FWD), dict(lean=-40, ft=(.08, .48, .58), kn=(.1, 1, 0), **FWD), {}, arm='fk')
ex('V-Sit', 'co hf.8 q.4', [dict(lean=-56, ft=(.08, .12, .82), **FWD), dict(lean=-34, ft=(.08, .62, .52), u=(.12, .35, 1))], 3.0, REP, {**SITF, 'fw': .1, 'kn': (.1, 1, 0), 'el': (1, 0, -.2), 'eb': 8, 'tw': 90}, **{**FLO, 'arm': 'fk', 'camera': (.7, .25, 1)})
ex('Pilates Spine Stretch Forward', 'lb h.6 co.4', [dict(lean=-4, bend=0, nod=0), dict(lean=36, bend=26, nod=18)], 5.0, SLOW, {**SITF, 'fw': .1, 'ft': (.22, -.02, .86), 'kn': (.1, 1, 0), **FWD, 'u': (.12, -.05, 1)}, **{**FLO, 'arm': 'fk', 'camera': (.7, .25, 1)})
ex('Pilates Saw', 'ob h.6 lb.5', [dict(twist=0, lean=-2), dict(twist=-44, lean=30, bend=12, nod=8), dict(twist=0, lean=-2), dict(twist=44, lean=30, bend=12, nod=8)], 6.0, None, {**SITF, 'fw': .1, 'ft': (.30, -.02, .80), 'kn': (.1, 1, 0), **TARM}, flow=True, **{**FLO, 'arm': 'fk', 'camera': (.7, .3, 1)})
ex('Pilates Spine Twist', 'ob co.6 lb.4', [dict(twist=-46, look=-12), dict(twist=0), dict(twist=46, look=12), dict(twist=0)], 5.0, None, {**SITF, 'lean': -2, 'fw': .1, 'ft': (.08, -.02, .88), 'kn': (.1, 1, 0), **TARM}, flow=True, **{**FLO, 'arm': 'fk', 'camera': (.7, .3, 1)})

# --- RepDB batch 7: on all fours and kneeling
from sets.q_mobility import QW, QB, HK, HKM, HIPS
def fours(name, m, a, b, base={}, sec=6.0, times=SLOW, **kw): ex(name, m, [a, b], sec, times, {**QB, **base}, **{**QW, 'camera': (.8, .25, .7), **kw})
fours("Child's Pose", 'lb la.6 g.4', dict(hf=62, kb=156, lean=100, nod=-14, h=(.16, 0, .84)), dict(hf=66, kb=158, lean=101, nod=-16, h=(.16, 0, .88)), {'ha': 6})
fours('Puppy Pose', 'la ch.6 ub.5', dict(hf=2, kb=96, lean=118, bend=-8, nod=-30, h=(.16, 0, .96)), dict(hf=4, kb=98, lean=124, bend=-12, nod=-34, h=(.16, 0, 1.00)))
fours('Kneeling Wrist Stretch', 'fa', dict(lean=90, hy=180), dict(lean=90, hip=(0, .490, -.06), hy=180), {'h': (.17, 0, .44)})

DOG = dict(lean=144, hf=96, kb=3, ap=12, nod=-20)
def dog(name, m, keys, times=SLOW, sec=6.0, at=None, **kw):
    pushup(name, m, keys=lambda k: keys(k[0]), times=times, sec=sec, **kw)
    if at: ALL[-1]['spec']['modes']['at'] = at
dog('Downward-Facing Dog', 'h ca.7 fd.6 la.5', lambda p: [DOG, {**DOG, 'lean': DOG['lean'] + 2, 'hf': 99, 'nod': -24}])
dog('Downward Dog to Plank', 'co fd.7 h.5 tr.4', lambda p: [DOG, p], times=REP, sec=4.0)

UPDOG = dict(lean=42, hf=-40, kb=2, ap=72, bend=-12, nod=-4)
dog('Downward Dog to Upward Dog', 'lb ch.6 h.6 fd.6 tr.4', lambda p: [DOG, UPDOG], times=REP, sec=5.0)
dog('Three-Legged Downward Dog', 'h g.7 fd.6 ca.5', lambda p: [DOG, {**DOG, 'hfR': -4, 'kbR': 4, 'apR': 40}], at='tipL')
dog('Downward Dog Knee Tuck', 'co hf.7 fd.6 h.4', lambda p: [{**DOG, 'hfR': -4, 'kbR': 4, 'apR': 40}, {**p, 'lean': p['lean'] + 2, 'hfR': 110, 'kbR': 150, 'apR': 30}], times=REP, sec=4.0, at='tipL')
# the right foot leaves the floor before the knee drives in, so it never drags through the floor
KD_LIFT = {**DOG, 'hfR': 8, 'kbR': 60, 'apR': 30}
dog('Downward Dog to Knee Drive', 'co hf.7 fd.6 q.4', lambda p: [DOG, KD_LIFT, {**p, 'lean': p['lean'] + 2, 'hfR': 110, 'kbR': 150, 'apR': 30, 'nod': -16}, KD_LIFT], times=[0, .2, .5, .8], flow=True, sec=4.0, at='tipL')
dog('Downward Dog Pedal', 'ca h.7 fd.4', lambda p: [{**DOG, 'kbR': 30, 'apR': 40, 'hfR': 114}, dict(DOG), {**DOG, 'kbL': 30, 'apL': 40, 'hfL': 114}, dict(DOG)], times=[0, .25, .5, .75], flow=True, sec=3.0)
for _k in (0, 2): _p = ALL[-1]['spec']['base']['pin']; ALL[-1]['spec']['keys'][_k]['pin'] = (_p[0], _p[1] + .0, _p[2])
from sets.m_core import eplank, ep
eplank('Dolphin Pose', 'fd h.7 la.5 co.4', [{**ep(0), 'lean': 134, 'hf': 70, 'ap': 8, 'nod': -16}, {**ep(0), 'lean': 136, 'hf': 72, 'ap': 10, 'nod': -18}], sec=6.0, times=SLOW)

from sets.k_rows import KN, KNEEL
def knl(name, m, a, b, base={}, sec=6.0, times=SLOW, **kw): ex(name, m, [a, b], sec, times, {**KN, **base}, **{**KNEEL, 'gear': matf(-.8, .6), 'camera': (.8, .2, .8), **kw})
THIGHS = dict(u=(.14, -1, .30), el=(.4, 0, -1), eb=46, tw=80)
knl('Hero Pose', 'q ti.6 co.3', dict(hf=64, kb=154, lean=0, ap=70), dict(hf=64, kb=154, lean=-1, ap=70, sh=(0, .005, 0)), {**THIGHS, 'ha': 1})
knl('Camel Pose', 'hf ch.8 q.6 lb.5', dict(lean=-20, bend=-10, hf=-26, kb=90, nod=-10, hL=(.13, .30, -.30), hR=(-.13, .30, -.30)), dict(lean=-44, bend=-24, hf=-54, kb=80, nod=-30, hL=(.13, .17, -.44), hR=(-.13, .17, -.44)), {'ap': 66}, arm='ik', hand='w', rig='palm')
ex('Kneeling Hip Flexor', 'hf q.6 g.4', [dict(hip=(0, .49, .08), lean=-2), dict(hip=(0, .47, .14), lean=-5)], 6.0, SLOW, {**HK, **HIPS}, root='fix', rig='palm', gear=HKM, camera=(1, .22, .6))
HEART = dict(h=(-.165, -.30, .24), th=(0, 1, -.2), el=(.8, -.6, 0))
stand('Garland Pose', 'ad g.6 q.5 lb.4', dict(drop=.40, lean=24, **HEART), dict(drop=.41, lean=26, **HEART, nod=4), {'fw': .10, 'fo': 30, 'kn': (.75, 0, 1)}, arm='ik', rig='palm')

# --- RepDB batch 8: on the side and face down
from sets.m_core import sidep, UPARM
from sets.q_mobility import PRO, PRW
from sets.e_glutes import loop as mini_loop
SL = {**SIDELIE, 'floor': .019}
def side(name, m, keys, base, sec=3.0, times=None, **kw): ex(name, m, keys, sec, times, {**SL, **base}, **{**SIDEL2, 'gear': sidemat, 'leg': 'fk', **kw})
TOPF = {'hfR': 74, 'kbR': 92, 'haR': 0, 'hrR': 0}
side('Side Lying Hip Adduction', 'ad', [dict(haL=0), dict(haL=-24)], {**TOPF, 'hfL': -2, 'kbL': 4})
side('Side-Lying Hip Adduction Hold', 'ad co.3', [dict(haL=-22), dict(haL=-24)], {**TOPF, 'hfL': -2, 'kbL': 4}, sec=6.0, times=SLOW)
side('Side-Lying Hip Abduction Hold', 'ab g.8', [dict(haR=36), dict(haR=38)], {'hfL': 24, 'kbL': 34, 'haL': 0, 'hfR': -4, 'kbR': 5}, sec=6.0, times=SLOW)
ex('Clamshell Hold', 'ab g.9', [dict(knR=(.92, 0, .45), pside=87), dict(knR=(.95, 0, .42), pside=87)], 6.0, SLOW, {**SIDELIE, 'floor': .019, 'ft': (.05, -.59, .02), 'kn': (0, 0, 1), 'fp': 40}, **{**SIDEL2, 'gear': sidemat}, leg='ikp')
sidep('Side Plank with Leg Lift', 'ob ab.8 g.6 co.6', [dict(), dict(haR=36, side=-1)], 3.0, REP, base=UPARM)
sidep('Side Plank Leg Lift Hold', 'ob ab.8 g.6 co.6', [dict(haR=34), dict(haR=36, side=-1)], 6.0, SLOW, base=UPARM)
SPH = dict(lean=68, hf=-22, bend=-14, nod=-16)
ex('Sphinx Pose', 'lb co.4 ub.3', [dict(lean=71, hf=-19, bend=-10, nod=-10), SPH], 6.0, SLOW, {**PRO, 'u': (.06, -1, .08), 'el': (0, -.2, -1), 'eb': 88, 'tw': 180}, **{**PRW, 'arm': 'fk', 'af': 'w', 'rig': 'palm'})
LOC = dict(u=(.14, .22, -1), el=(1, 0, 0), eb=4, tw=0)
ex('Locust Pose', 'lb g.8 h.5 ub.5', [dict(lean=88, bend=-4, hf=-2, nod=-4), dict(lean=80, bend=-16, hf=-14, nod=-14)], 6.0, SLOW, {**PRO, **LOC, 'kb': 2}, **{**PRW, 'arm': 'fk', 'af': 'w', 'rig': 'grip', 'on': ('pelvis', 'chest', 'thigh')})
ex('Bow Pose', 'lb q.7 ch.6 g.6', [dict(lean=86, bend=-6, hf=-4, kb=104, nod=-4), dict(lean=74, bend=-22, hf=-22, kb=96, nod=-18)], 6.0, SLOW, {**PRO, 'u': (.16, .45, -1), 'el': (1, 0, 0), 'eb': 6, 'tw': 0, 'ap': 30}, **{**PRW, 'arm': 'fk', 'af': 'w', 'rig': 'grip', 'on': ('pelvis', 'chest', 'thigh')})

# --- RepDB batch 9: stretches on a bench
from sets.b_lunge import BULG, rear, ON as LON
from sets.i_raise import SEATB, bench_seat
BENCH_C = 0x3A4048
def bench_at(joint, h=.44, d=.36, w=1.1, dz=0.):
    """A flat bench under a joint of the first pose (hands, feet)."""
    return lambda g: g.box([0, h / 2, g.at(joint, 0)[2] + dz], [w, h, d], BENCH_C, .02)
def bench_side(h=.44, x=-.62, w=.36, d=.5): return lambda g: g.box([x * g.S, h / 2, 0], [w, h, d], BENCH_C, .02)
ex('Bench Bulgarian Split Stretch', 'hf q.7 g.4', [dict(drop=.16, lean=4), dict(drop=.24, lean=0, hip=(0, 0, .02))], 6.0, SLOW, {**LON, 'fw': .066, **BULG, **HIPS}, root='high', gear=rear, camera=(1, .2, .7))
ex('Bench Couch Stretch', 'hf q.9', [dict(drop=.34, lean=6), dict(drop=.36, lean=-2, bend=-4)], 6.0, SLOW, {**LON, 'fw': .066, **BULG, 'fzL': -.50, **HIPS}, root='high', gear=rear, camera=(1, .2, .7))
def bench_under(joint, d=.36, w=1.1, dz=0., drop=.075):
    """A bench whose top is just under a joint of the first pose."""
    return lambda g: (lambda p: g.box([0, (p[1] - drop) / 2, p[2] + dz], [w, p[1] - drop, d], BENCH_C, .02))(g.at(joint, 0))
one('Bench Hamstring Stretch', 'h ca.5 lb.4', dict(hfL=56, kbL=3, apL=-6, lean=14), dict(hfL=56, kbL=2, apL=-16, lean=34, nod=-10), {'u': (.12, -1, .45), 'el': (.4, 0, -1), 'eb': 10, 'tw': 80}, gear=bench_under('ankleL', dz=.02))
stand('Bench Calf Stretch', 'ca', dict(lean=3), dict(lean=4, sh=(0, .004, 0)), {'fw': .07, 'fy': .25, 'fp': -26, 'drop': -.24, **HIPS}, gear=lambda g: g.box([0, .125 * g.S, .10 * g.S], [1.1, .25 * g.S, .20 * g.S], BENCH_C, .02))
stand('Bench Ankle Stretch', 'ca ti.4 q.3', dict(lean=14, drop=.04), dict(lean=20, drop=.07, hip=(0, 0, .06)), {'fw': .07, 'fzR': .32, 'fyR': .25, 'fpR': 0, 'knR': (.05, 0, 1), 'knL': (.12, 0, 1), **HIPS}, gear=lambda g: g.box([0, .125 * g.S, .40 * g.S], [1.1, .25 * g.S, .34], BENCH_C, .02))
from sets.q_mobility import FOURS
HB = {'el': (0, 1, 0), 'eb': 6, 'tw': 180}
def on_bench(dz=.02): return lambda g: (lambda e: g.box([0, (e[1] - .06) / 2, e[2] + dz], [1.1, e[1] - .06, .30], BENCH_C, .02))(g.at('wristR', 0))
fours('Bench Chest Stretch', 'ch la.6 fd.5', dict(hf=20, kb=110, lean=100, bend=-4, nod=-14), dict(hf=24, kb=114, lean=108, bend=-12, nod=-22), {'u': (.16, .12, 1), **HB}, arm='fk', rig='palm', gear=on_bench())
fours("Bench Child's Pose", 'la lb.6 ub.5', dict(hf=48, kb=138, lean=100, nod=-18), dict(hf=54, kb=144, lean=104, nod=-24), {'u': (.16, .22, 1), **HB}, arm='fk', rig='palm', gear=on_bench())
fours('Bench Lat Stretch', 'la ub.6 tr.3', dict(hf=24, kb=114, lean=98, nod=-16), dict(hf=30, kb=120, lean=106, nod=-24), {'u': (.16, .10, 1), 'el': (0, 1, 0), 'eb': 6, 'tw': 180}, arm='fk', rig='palm', gear=lambda g: (lambda e: g.box([0, (e[1] - .06) / 2, e[2] + .02], [1.1, e[1] - .06, .30], BENCH_C, .02))(g.at('wristR', 0)))

F4 = {**SEATB, 'hfR': 100, 'haR': 30, 'hrR': 85, 'kbR': 100, 'apR': 10, 'arR': 0, 'h': (.0, -.46, .40), 'th': (0, 1, 0), 'el': (.8, -.4, 0)}
ex('Bench Figure-4 Glute Stretch', 'g ab.6 lb.3', [dict(lean=6, nod=-4), dict(lean=28, nod=-12)], 6.0, SLOW, F4, root='fix', legR='fk', arm='ik', rig='palm', gear=bench_seat, camera=(.8, .2, 1))
from sets.m_core import LEGF
floor('Bench Hollow Hold', 'co hf.6', [dict(hf=106, lean=-88, bend=22), dict(hf=108, lean=-87, bend=23)], 6.0, SLOW, {'kb': 4, 'ha': 1, 'ap': 28, 'nod': 8, 'u': (.10, 1, .24), 'el': (1, 0, .2), 'eb': 8, 'tw': 90, 'floor': .44}, gear=lambda g: g.box([0, .21, g.at('hips', 0)[2] + .20], [.30, .42, 1.15], BENCH_C, .02), **LEGF)

# --- RepDB batch 10: with a band
from gear import BAND as BANDC
def anchor(g, p, h): g.beam([p[0], 0, p[2]], [p[0], h, p[2]], .06, color=0x8A9298)
def band_to(owner, at, h=None):
    """A band from a point of the body to a fixed post (at: x, y, z of the post, in metres)."""
    def f(g):
        x, y, z = at; anchor(g, (x, 0, z), (h or y) + .06); g.stretch(owner(g), lambda i: V(x, y, z), .03)
    return f
grip = lambda k: (lambda g: lambda i: g.grip(k, i))
sole = lambda k: (lambda g: lambda i: g.sole(k, i, .01, .10))
def hands_to_sole(k): return lambda g: (g.stretch(lambda i: g.grip('L', i), lambda i: g.sole(k, i, .01, .10), .025), g.stretch(lambda i: g.grip('R', i), lambda i: g.sole(k, i, .01, .10), .025), g.mat(-1.4, .5))
from sets.p_straps import straps
SUP = {'hip': (0, 0, -.6), 'lean': -90, 'nod': 4, 'hfR': 91, 'kbR': 5, 'ap': -4, 'el': (1, 0, -.2), 'eb': 34, 'tw': 90}
SUPK = dict(root='rest', on=('pelvis', 'chest'), af='c', leg='fk', lf='w', rig='grip', camera=(1, .2, .5))
ex('Banded Hamstring Stretch', 'h ca.5', [dict(hfL=138, kbL=6, eb=40), dict(hfL=154, kbL=4, eb=60)], 6.0, SLOW, {**SUP, 'haL': 2, 'u': (.08, .30, 1)}, **SUPK, gear=hands_to_sole('L'))
ex('Banded Adductor Stretch', 'ad h.5', [dict(haL=24, eb=40), dict(haL=46, eb=30)], 6.0, SLOW, {**SUP, 'hfL': 150, 'kbL': 4, 'u': (.30, .30, 1)}, **SUPK, gear=hands_to_sole('L'))
ex('Banded IT-Band Stretch', 'ab g.6 h.3', [dict(haL=-8, eb=40), dict(haL=-26, eb=30)], 6.0, SLOW, {**SUP, 'hfL': 146, 'kbL': 4, 'u': (-.20, .30, 1)}, **SUPK, gear=hands_to_sole('L'))
like('Seated Hamstring and Calf Stretch', 'Banded Calf Stretch', 'ca h.4', keys=[dict(lean=4, apR=-10, hL=(-.12, .40, .62), hR=(.04, .40, .62)), dict(lean=10, nod=-6, apR=-26, hL=(-.11, .38, .58), hR=(.05, .38, .58))])

stand('Banded Chest Stretch', 'ch fd.7 bi.3', dict(twist=-6, look=-4), dict(twist=-18, look=-10), {'fw': .07, 'uR': (1, .02, -.30), 'elR': (0, 1, 0), 'ebR': 8, 'twR': 90, 'uL': (.30, -1, .1), 'elL': (.5, 0, -1), 'ebL': 10, 'twL': 60}, rig='grip', gear=band_to(grip('R'), (1.15, 1.30, -.55)))
stand('Banded Lat Stretch', 'la tr.4 ub.4', dict(lean=50, drop=.04, hip=(0, 0, -.04)), dict(lean=62, drop=.07, hip=(0, 0, -.12), nod=-6), {'fw': .08, 'uR': (.06, .45, 1), 'elR': (1, 0, 0), 'ebR': 6, 'twR': 90, 'uL': (.20, -1, .3), 'elL': (.5, 0, -1), 'ebL': 30, 'twL': 60, 'kn': (.1, 0, 1)}, rig='grip', gear=band_to(grip('R'), (.20, 1.35, 1.05)))
stand('Banded Rear Delt Stretch', 'rd ub.6 sd.4', dict(uR=(-.95, .0, .30)), dict(uR=(-.95, .02, .18)), {'fw': .07, 'elR': (0, -.2, 1), 'ebR': 8, 'twR': 90, 'uL': (.30, -1, .1), 'elL': (.5, 0, -1), 'ebL': 10, 'twL': 60}, rig='grip', gear=band_to(grip('R'), (-1.05, 1.30, .35)))
BANDW = lambda g: g.stretch(lambda i: g.grip('L', i), lambda i: g.grip('R', i), .03)
ex('Banded Shoulder Stretch', 'fd rd.6 ch.5', [dict(u=(.80, -.45, .42)), dict(u=(.62, .50, .62)), dict(u=(.60, .80, .0)), dict(u=(.72, .30, -.65)), dict(u=(.60, .80, .0)), dict(u=(.62, .50, .62))], 7.0, [0, .14, .28, .5, .72, .86], {**STAND, 'fw': .07, 'el': (0, 1, -.2), 'eb': 4, 'tw': 175}, flow=True, root='high', rig='grip', gear=BANDW, camera=(.7, .2, 1))
stand('Banded Triceps Stretch', 'tr la.6', dict(uR=(.04, 1, -.06)), dict(uR=(-.04, 1, -.10)), {'fw': .07, 'elR': (-.3, 0, -1), 'ebR': 150, 'twR': 90, 'uL': (.25, -1, -.25), 'elL': (1, 0, .3), 'ebL': 112, 'twL': 90}, rig='grip', gear=lambda g: (lambda mid: (g.stretch(lambda i: g.grip('R', i), mid, .03), g.stretch(mid, lambda i: g.grip('L', i), .03)))(lambda i: g.at('neck', i) * .55 + g.at('waist', i) * .45 + V(0, 0, -.34)), camera=(.3, .2, -1))
ex('Banded Terminal Knee Extension', 'q', [dict(kbL=34, hfL=24, apL=0), dict(kbL=2, hfL=2, apL=0)], 2.4, REP, {**STANDR, **HIPS, 'drop': .005}, **{'root': 'fix', 'rig': 'palm', **FK1, 'camera': (.7, .2, 1)}, gear=band_to(lambda g: lambda i: g.at('kneeL', i) + V(0, 0, -.04), (.10, .46, 1.0)))

ex('Banded Ankle Stretch', 'ca ti.4', [dict(hip=(0, .515, -.02), lean=0), dict(hip=(0, .50, .10), lean=4, knR=(.12, .3, 1))], 6.0, SLOW, {**HK, 'fzR': .40, 'h': (.20, -.35, .25), 'hy': 0}, root='fix', rig='palm', gear=lambda g: (HKM(g), band_to(lambda g: lambda i: g.at('ankleR', i) + V(0, .02, 0), (.12, .08, -.55), h=.20)(g)), camera=(1, .22, .6))
from sets.d_hinge import thrust, ACROSS
thrust('Banded Hip Thrust', 'g h.4 ab.5', ACROSS, gear=lambda g: g.loop('thigh', .84, .05), af='c')
knl('Banded Kneeling Hip Thrust', 'g h.4', dict(hf=58, kb=150, lean=24, ap=70), dict(hf=0, kb=92, lean=-2, ap=66), {'u': (.15, -1, .10), 'el': (.4, 0, -1), 'eb': 12, 'tw': 80}, sec=2.6, times=REP, gear=lambda g: (matf(-.8, .6)(g), band_to(lambda g: lambda i: g.at('hips', i) + V(0, -.02, -.10), (0, .45, -.95))(g)))
ex('Banded Seated Hip Abduction', 'ab g.8', [dict(kn=(.2, .4, 1)), dict(kn=(1, .25, .55))], 2.4, REP, {**SEATB, 'h': (.20, -.40, .05), 'hy': 0}, root='fix', rig='palm', gear=lambda g: (bench_seat(g), g.loop('thigh', .84, .05)), camera=(.6, .25, 1))

# --- RepDB batch 11: hangs, levers and dips
from sets.l_pulls import pullup, HOLDK, PM, LOW as PLOW, UPP as PUPP
pullup('Behind-the-Neck Pull-Up', 'la ub.9 rd.6 bi.5 tp.3', gw=.24, el=(1, -.5, -.25), top=dict(bar=(.12, -.10), lean=6, nod=26), low=dict(nod=10))
pullup('Hanging Tuck Hold', 'co hf.8 fa.5 la.3', keys=HOLDK, sec=4.0, times=HOLD, base=dict(hf=104, kb=124, ha=2, ap=26))
pullup('Hanging L-Sit', 'co hf.9 q.5 fa.5', keys=HOLDK, sec=4.0, times=HOLD, base=dict(hf=90, kb=4, ha=1, ap=26))
lever('Front Lever', 'la co.9 ch.5 lb.4 g.4 tr.4', [dict(lean=-90, bar=(.40, .44)), dict(lean=-89, bar=(.41, .44))], {'nod': 6})
like('Bench Dips', 'Triceps Dip Hold on Bench', 'tr fd.6 ch.4', keys=[{'hip': (0, .30, .195), 'lean': 2}, {'hip': (0, .31, .195), 'lean': 2}], times=HOLD, seconds=4.0)

REV = {'h': (.22, .0, 0), 'th': (-1, 0, 0), 'el': (.25, .2, -1), 'fw': .06, 'fo': 4, 'kn': (.05, 1, .2), 'nod': 4}
REVK = dict(root='fix', arm='flat', rig='palm-flat', gear=matf(-.5, 1.4), camera=(1, .22, .5))
PLK = {**REV, 'hy': 180, 'h': (.22, 0, -.24), 'fz': 1.02, 'fp': -50}; TAB = {**REV, 'hy': 180, 'h': (.22, 0, -.15), 'fz': .58, 'fp': 0}
ex('Reverse Plank', 'g h.7 tr.5 co.5 rd.4', [dict(hip=(0, .44, .20), lean=-70), dict(hip=(0, .45, .20), lean=-71, nod=8)], 4.0, HOLD, PLK, **REVK)
ex('Reverse Plank Dips', 'tr g.6 rd.5', [dict(hip=(0, .44, .20), lean=-70), dict(hip=(0, .31, .23), lean=-64)], 2.8, REP, PLK, **REVK)
ex('Reverse Tabletop Hold', 'g h.6 tr.4 rd.4', [dict(hip=(0, .50, .32), lean=-86), dict(hip=(0, .51, .32), lean=-87, nod=8)], 4.0, HOLD, TAB, **REVK)
ex('Reverse Tabletop Hip Pulses', 'g h.6 tr.3', [dict(hip=(0, .32, .26), lean=-62), dict(hip=(0, .50, .32), lean=-86)], 2.0, REP, TAB, **REVK)
ex('Crab Dips', 'tr rd.5 g.4', [dict(hip=(0, .50, .32), lean=-86), dict(hip=(0, .38, .36), lean=-78)], 2.6, REP, TAB, **REVK)

INV = dict(root='fix', arm='flat', rig='palm-flat', leg='fk', gear=matf(-.6, .6), camera=(1, .2, .6))
HS = {'h': (.20, 0, 0), 'hy': 10, 'hf': 0, 'kb': 3, 'ha': 2, 'ap': 30, 'nod': 20}
ex('Handstand Hold', 'fd tr.7 sd.6 tp.5 co.6', [dict(hip=(0, 1.11, 0), lean=180), dict(hip=(0, 1.11, .01), lean=179, bend=2)], 4.0, HOLD, HS, **INV)
def wall_back(g): g.box([0, 1.2, g.at('hips', 0)[2] - .30], [1.6, 2.4, .06], 0xDDE2E6, .01); matf(-.6, .6)(g)
ex('Handstand Push-Ups', 'fd tr.8 sd.6 tp.5', [dict(hip=(0, 1.11, 0), lean=180), dict(hip=(0, .90, .04), lean=174, nod=26)], 3.4, LOWER, {**HS, 'h': (.26, 0, .04), 'hf': -6}, **{**INV, 'gear': wall_back})
ex('Crow Pose', 'fd co.8 tr.6 fa.5', [dict(hip=(0, .58, -.10), lean=118), dict(hip=(0, .62, -.08), lean=124, nod=-4)], 4.0, HOLD, {'h': (.20, 0, .10), 'hy': 10, 'hf': 128, 'kb': 142, 'ha': 22, 'hr': 0, 'ap': 40, 'nod': -10}, **INV)
ex('Planche', 'fd co.9 ch.6 tr.6', [dict(hip=(0, .46, -.32), lean=96), dict(hip=(0, .47, -.32), lean=95)], 4.0, HOLD, {'h': (.24, 0, -.06), 'hy': 20, 'hf': 2, 'kb': 3, 'ha': 1, 'ap': 40, 'nod': -12}, **INV)
pushup('Planche Lean', 'fd ch.6 tr.5 co.6', fz=-.22, keys=lambda k: [k[0], {**k[0], 'bend': 1}], times=HOLD, sec=4.0, hand=dict(hy=20))
pushup('Pseudo Planche Push Ups', 'ch fd.8 tr.7 co.5', fz=-.20, hand=dict(hy=30), el=(.2, .1, -1))

# --- RepDB batch 12: floor core, ball and wall
floor('Flutter Kicks', 'co hf.8 q.3', [dict(hfL=112, hfR=100), dict(hfL=100, hfR=112)], 1.0, [0, .5], {'kb': 5, 'ap': 22, 'ha': 3, **TA, 'nod': 10}, flow=True, **LEGF)
floor('Cross-Body Crunch', 'ob co.8', [dict(bend=0), dict(bend=34, lean=-86, twist=-26, look=-6, nod=12), dict(bend=0), dict(bend=34, lean=-86, twist=26, look=6, nod=12)], 4.4, [0, .25, .5, .75], {**CFEET, **HEAD}, flow=True)
from sets.d_hinge import BALL, swiss
ex('Stability Ball Hip Bridge', 'g h.7 co.4', [{**up_(0), 'fz': .21, 'fp': -52}, {**up_(26), 'fz': .21, 'fp': -52}], 3.0, REP, {**BRIDGE, 'fy': 2 * BALL - .01, 'fw': .05}, gear=swiss, **ONBACK)
pushup('Stability Ball Push-Up (Hands on Ball)', 'ch tr.8 fd.7 co.6', wide=.13, hy=.53, el=(.4, .1, -1), gear=ball_at(lambda g, i: (g.grip('L', 0) + g.grip('R', 0)) / 2 + V(0, 0, .0), .56))
def wall_at_hands(g): z = np.percentile(g.skin(['gripL', 'gripR'])[:, 2], 99.5) + .002; g.box([0, 1.1, z + .03], [1.6, 2.2, .06], 0xDDE2E6, .01)      # the wall at the palms
pushup('Wall Push Ups', 'ch tr.7 fd.6', hy=1.10, low=.24, el=(.6, .1, -.8), hand=dict(hp=90), fz=-.06, arm=.41, gear=wall_at_hands, camera=(1, .2, -.45))
for k_ in ALL[-1]['spec']['keys']: k_['ap'] = 12 - k_['lean']      # heels down: a wall push-up stands on whole feet
from sets.a_squat import wall as sq_wall
ex('Stability Ball Wall Squat', 'q g.7 ad.4', [dict(hip=(0, .93, -.30), lean=-4), dict(hip=(0, .55, -.38), lean=-6)], 3.6, LOWER, {'fw': .085, 'fo': 6, 'fz': .10, 'u': (.25, -1, .35), 'el': (.4, 0, -1), 'eb': 30, 'tw': 150}, root='fix', gear=lambda g: (ball_at(lambda g, i: V(0, 0, g.at('waist', i)[2] - .27), .56)(g) if False else 0, g.box([0, 1.0, -1.06], [1.3, 2.0, .06], 0xDDE3E6, .01), g.move(2, .56, .56, BLUE, lambda i: V(0, g.at('waist', i)[1] - .28, g.at('waist', i)[2] - .40), lambda i: V(0, g.at('waist', i)[1] + .28, g.at('waist', i)[2] - .40))), camera=(1, .22, .7))
def door_wall(g):
    h, n = g.at('hips'), g.at('neck'); d = 1 if h[2] > n[2] else -1; z = h[2] + d * .19; g.box([-.50, .80, z + d * .03], [1.0, 1.6, .06], 0xDDE2E6, .01); g.mat(min(n[2], z) - .5, max(n[2], z) + 1.0)
floor('Wall Hamstring Stretch', 'h ca.5', [dict(hfL=172), dict(hfL=176, apL=-10)], 6.0, SLOW, {**FLAT, **LYA, 'hfR': 92, 'kbR': 4, 'kbL': 4}, **{**LEGF, 'gear': door_wall, 'camera': (1, .3, -.5)})

UPSD = dict(on=('chest', 'upper', 'head'))
BACKH = dict(u=(.22, -1, -.10), el=(1, 0, 0), eb=112, tw=90)
floor('Supported Shoulderstand', 'co lb.5 g.4 tr.3', [dict(lean=-172, bend=-4), dict(lean=-174, bend=-6)], 6.0, SLOW, {**BACKH, 'hf': 180, 'kb': 4, 'ap': 20, 'ha': 1, 'nod': 75}, **{**LEGF, **UPSD})
floor('Plow Pose', 'lb h.7 ub.5', [dict(lean=-160, hf=290), dict(lean=-163, hf=295)], 6.0, SLOW, {'u': (.15, -.30, -1), 'el': (1, 0, 0), 'eb': 6, 'tw': 176, 'kb': 4, 'ap': 30, 'ha': 1, 'nod': 75}, **{**LEGF, **UPSD})

# --- RepDB batch 13: walking and swings
from sets.d_hinge import carry, stride
WALKA = {'uL': (.12, -1, .32), 'uR': (.12, -1, -.26), 'elL': (.3, 0, -1), 'elR': (.3, 0, -1), 'ebL': 24, 'ebR': 14, 'twL': 80, 'twR': 80}
carry('Walking', 'q g.5 ca.4 h.3', WALKA, sec=.6, rig='palm')
ex('Heel-to-Toe Walk', 'ca co.5 ab.4 ad.4', stride({'u': (.6, -1, .05), 'el': (.3, 0, -1), 'eb': 10, 'tw': 90}, L=.15, knee=.06), 4.0, [0, .25, .5, .75], {'fw': .0, 'fo': 2, 'kn': (.08, 0, 1), 'lean': 2}, flow=True, root='high', lift=0, rig='palm')
like('Leg Swings (Front to Back)', 'Lateral Leg Swing', 'ab ad.8 g.5', keys=[dict(haL=34, hfL=6, kbL=8, side=4), dict(haL=6, hfL=14, kbL=14), dict(haL=-22, hfL=20, kbL=10, side=-2), dict(haL=6, hfL=14, kbL=14)])
def sandbag(g): c = lambda i: g.at('neck', i) * .45 + g.at('waist', i) * .55 + V(0, 0, .24); g.move(0, .32, .32, 0x6B5B45, lambda i: c(i) + V(-.25, 0, 0), lambda i: c(i) + V(.25, 0, 0))
carry('Sandbag Carry', 'co fa.6 ub.6 q.4 g.4', {'u': (.30, -.55, .75), 'el': (1, -.2, 0), 'eb': 100, 'tw': 90}, sec=.7, rig='grip', gear=sandbag)

# --- RepDB batch 14: variants of machine, bar and dumbbell exercises
like('Machine Leg Extension', 'Single-Leg Leg Extension', 'q', keys=[{'kbR': 92, 'kbL': 92, 'ap': -5}, {'kbL': 8, 'kbR': 92, 'ap': -12}])
like('Dumbbell Preacher Curl', 'One Arm Dumbbell Preacher Curl', 'bi fa.4', keys=[{'ebR': 14, 'ebL': 96}, {'ebR': 122, 'ebL': 96}], held='R')
like('Barbell Incline Bench Press', 'Close-Grip Incline Bench Press', 'tr ch.8 fd.7', base={'gw': .13}, each={'el': (.45, -.85, -.35)})
like('Machine Hack Squat', 'Hack Squat Calf Raise', 'ca', keys=[{'hip': (0, .98, -.06), 'fp': -16}, {'hip': (0, 1.06, -.075), 'fp': 22}], seconds=2.4)
CSR = keys_of('Chest-Supported Dumbbell Row')[0]
like('Chest-Supported Dumbbell Row', 'Chest Supported Dumbbell Shrug', 'tp ub.5 fa.4', keys=[{**CSR, 'sh': (0, -.012, 0)}, {**CSR, 'sh': (0, .052, -.01)}], seconds=2.4)
like('Barbell Behind The Back 30 Degree Shrug', 'Barbell Shrug Behind The Back', 'tp fa.4', base={'lean': 4})
UPR, DNR = dict(hL=(.0, -.06, .42), hR=(.0, -.06, .42), drop=.05, lean=10), dict(hL=(.0, -.56, .40), hR=(.0, -.56, .40), drop=.15, lean=34)
like('Battle Ropes', 'Battle Rope Double Slam', 'sd fd.8 co.6 la.5 q.4', keys=[UPR, DNR], times=(.05, .40, .55, .95), seconds=1.1, flow=False)
PDK = keys_of('Wide-Grip Lat Pulldown')
like('Wide-Grip Lat Pulldown', 'Wide-Grip Pulldown Behind The Neck', 'la ub.9 rd.6 bi.5 tp.3', keys=[PDK[0], {**PDK[1], 'bar': (.03, -.10), 'lean': 6, 'nod': 24}])

# --- RepDB batch 15: svend presses, bodyweight and dumbbell variants
def svend(name, m, gear, gap, sec=3.0):
    # x of an ik hand is an offset from its own shoulder, mirrored per side: -.16 brings a palm to the midline
    x = -.16 + gap / 2; SVA, SVB = dict(h=(x, -.20, .23)), dict(h=(x, -.18, .52))
    ex(name, m, [SVA, SVB], sec, REP, {**STAND, 'fw': .08, 'th': (0, 1, 0), 'el': (.9, -.4, 0)}, root='high', arm='ik', rig='palm', gear=gear, camera=(.8, .2, 1))
mid = lambda g, i: (g.grip('L', i) + g.grip('R', i)) / 2
def plate_between(d=.45): return lambda g: g.move(0, d, d, 0x2A2D31, lambda i: mid(g, i) + V(-.018, -.04, 0), lambda i: mid(g, i) + V(.018, -.04, 0))
def kb_between(g): g.move(2, .20, .20, 0x2A2D31, lambda i: mid(g, i) + V(0, -.02, 0), lambda i: mid(g, i) + V(0, .18, 0))
def db_between(g): (g.move(0, .09, .09, 0x2A2D31, lambda i: mid(g, i) + V(0, -.16, 0), lambda i: mid(g, i) + V(0, -.07, 0)), g.move(0, .09, .09, 0x2A2D31, lambda i: mid(g, i) + V(0, .07, 0), lambda i: mid(g, i) + V(0, .16, 0)), g.move(0, .03, .03, STEEL, lambda i: mid(g, i) + V(0, -.08, 0), lambda i: mid(g, i) + V(0, .08, 0)))
svend('Svend Press', 'ch fd.6 tr.4', plate_between(.45), .05)
svend('Kettlebell Svend Press', 'ch fd.6 tr.4 fa.4', kb_between, .21)
svend('Dumbbell Svend Press', 'ch fd.6 tr.4', db_between, .10)
svend('Single Dumbbell Svend Press', 'ch fd.6 tr.4', db_between, .10)
like('Dumbbell Lateral Raise', 'Bodyweight Lateral Raise', 'sd tp.3', prop=None, held=None)
like('Standing Dumbbell Overhead Press', 'Bodyweight Overhead Press', 'fd sd.6 tr.6', prop=None, held=None)
CU = keys_of('Dumbbell Curl'); OP = keys_of('Standing Dumbbell Overhead Press')
ex('Dumbbell Curl and Press', 'bi fd.8 sd.5 tr.6', [{'h': (.16, -.56, .02), 'el': (.06, 0, -1)}, {'h': (.12, -.04, .22), 'el': (.06, -.2, -1)}, OP[0], OP[1], OP[0], {'h': (.12, -.04, .22), 'el': (.06, -.2, -1)}], 5.6, [0, .16, .30, .50, .70, .84], {'fw': .085, 'fo': 10, 'drop': .004, 'th': (-1, 0, 0)}, flow=True, arm='ik', prop='dumbbell', held='LR', load=.15, camera=(.8, .2, 1))
FP = keys_of('Cable Rope Face Pulls')
ex('Dumbbell Face Pull', 'rd ub.7 tp.5', [{'h': (.0, -.30, .40), 'th': (-1, 0, 0), 'el': (.9, -.6, 0), 'lean': 50, 'drop': .07}, {'h': (.16, .06, .10), 'th': (-1, 0, 0), 'el': (1, .1, -.35), 'lean': 50, 'drop': .07}], 3.0, REP, {'fw': .09, 'fo': 10, 'kn': (.2, 0, 1)}, root='high', arm='ik', af='c', prop='dumbbell', held='LR', load=.1, camera=(1, .2, .8))

# --- RepDB batch 16: kettlebell and landmine variants
MS = keys_of('Single Arm Kettlebell Military Press to Side'); R0, R1 = MS
like('Single Arm Kettlebell Military Press to Side', 'One Arm Kettlebell Front Squat', 'q g.8 co.6 ub.3', keys=[{**R0, 'drop': .004}, {**R0, 'drop': .24, 'lean': 18}], base={'fw': .11, 'fo': 16, 'kn': (.3, 0, 1)}, seconds=4.0, root='high')
LUN = {'drop': .215, 'lean': 4, 'hip': (0, 0, -.2852), 'fzR': -.62, 'fpR': 50, 'knR': (.06, -.35, 1)}
FWL = {'drop': .215, 'lean': 4, 'hip': (0, 0, .31), 'fzR': .62, 'fpL': 50, 'knL': (.06, -.35, 1)}
like('Single Arm Kettlebell Military Press to Side', 'Kettlebell Lunge Press', 'q g.7 fd.7 tr.5 co.4', keys=[{**R0, 'drop': .004}, {**R0, **FWL}, {**R1, **FWL}, {**R0, **FWL}, {**R0, 'drop': .004}], times=[(0, 0), (.06, 0), (.24, 1), (.42, 2), (.54, 2), (.72, 3), (.92, 4), (1, 4)], seconds=6.0, base={'fw': .058, 'fo': 5, 'kn': (.1, 0, 1)}, root='high', stepping=True)
like('Single Arm Kettlebell Military Press to Side', 'Kettlebell Offset Reverse Lunge and Press', 'q g.7 fd.7 co.6 tr.5', keys=[{**R0, 'drop': .004}, {**R0, **LUN}, {**R0, 'drop': .004}, {**R1, 'drop': .004}], times=[(0, 0), (.05, 0), (.22, 1), (.30, 1), (.48, 2), (.62, 3), (.74, 3), (.92, 2), (1, 0)], seconds=7.0, base={'fw': .058, 'fo': 5, 'kn': (.1, 0, 1)}, root='high', stepping=True)
GL = keys_of('Kettlebell Goblet Lunge')
like('Kettlebell Goblet Lunge', 'Kettlebell Rotational Lunge', 'q g.7 ob.7 co.5', keys=[GL[0], {**GL[1], 'twist': 32, 'look': 8}, GL[0], {**GL[2], 'twist': -32, 'look': -8}], times=[(0, 0), (.04, 0), (.20, 1), (.30, 1), (.46, 2), (.54, 2), (.70, 3), (.80, 3), (.96, 0), (1, 0)], seconds=7.0)
SD = keys_of('Kettlebell Sumo Deadlift')
like('Kettlebell Sumo Deadlift', 'Kettlebell Sumo High Pull', 'tp sd.8 g.7 q.5', keys=[SD[0], SD[1], {'drop': -.01, 'lean': -2, 'h': (-.135, -.12, .10), 'el': (1, .6, -.3), 'sh': (0, .04, 0)}, SD[1]], times=[(0, 0), (.05, 0), (.32, 1), (.48, 2), (.54, 2), (.70, 1), (.95, 0), (1, 0)], seconds=3.6)
LP = keys_of('Single-Arm Landmine Press')
like('Single-Arm Landmine Press', 'Landmine Single-Arm Overhead Hold', 'fd sd.6 tr.6 co.6', keys=[LP[1], {**LP[1], 'lean': 13}], times=HOLD, seconds=4.0)
ZS = keys_of('Zercher Squat')
like('Zercher Squat', 'Barbell Zercher Hold', 'ub co.8 bi.6 q.3', keys=[ZS[0], {**ZS[0], 'lean': 3}], times=HOLD, seconds=4.0)

# --- RepDB batch 17: pilates and the rest of the bodyweight moves
dog('Pilates Leg Pull Front', 'co g.7 fd.6 tr.3', lambda p: [p, {**p, 'hfR': -18, 'kbR': 3, 'apR': 40}], times=REP, sec=3.0, at='tipL')
ex('Pilates Leg Pull Back', 'g h.7 tr.5 co.6', [dict(hip=(0, .44, .20), lean=-70), dict(hip=(0, .45, .20), lean=-71, hfR=48, kbR=3, apR=30)], 3.0, REP, PLK, **{**REVK, 'legR': 'fk'})
ex('Pilates Roll Down', 'co lb.5 hf.4', [dict(lean=-2, bend=0, nod=0), dict(lean=-66, bend=26, nod=26)], 5.0, SLOW, {**SITF, 'fw': .1, 'ft': (.12, -.02, .50), 'kn': (.3, 1, .2), **FWD}, **{**FLO, 'arm': 'fk', 'camera': (.7, .25, 1)})
floor('Pilates Roll Over', 'co hf.7 lb.5', [dict(hf=110, lean=-90), dict(hf=280, lean=-158, nod=60)], 5.0, SLOW, {'u': (.20, -1, .05), 'el': (1, 0, 0), 'eb': 6, 'tw': 176, 'kb': 4, 'ap': 30, 'ha': 1}, **{**LEGF, **UPSD})
fours('Glute Kickback Hold', 'g h.5 co.4', dict(hfR=-96, kbR=92, apR=10), dict(hfR=-100, kbR=94, apR=10), {}, at='kneeL')
knl('Reverse Nordic Curl', 'q hf.5 co.4', dict(lean=0, hf=0, kb=92, ap=66), dict(lean=-44, hf=0, kb=136, ap=66), {'u': (.15, -.05, 1), 'el': (1, 0, 0), 'eb': 8, 'tw': 90}, sec=3.6, times=LOWER)
PCW = lambda k: [k[0], k[1], {**k[0], 'h': (.13, 0, 0)}, {**k[1], 'h': (.13, 0, 0), 'el': (.35, .1, -1)}]
pushup('Pushups (Close and Wide Hand Positions)', 'ch tr.8 fd.7 co.4', wide=.36, keys=PCW, times=[(0, 0), (.05, 0), (.22, 1), (.27, 1), (.45, 0), (.55, 2), (.72, 3), (.77, 3), (.95, 2), (1, 0)], sec=6.0)
def straight_bar(g): y, z = g.grip('L', 0)[1] - .02, (g.grip('L', 0)[2] + g.grip('R', 0)[2]) / 2; g.tube([-.7, y, z], [.7, y, z], .02); [g.beam([s * .7, 0, z], [s * .7, y + .04, z], .07) for s in (-1, 1)]
like('Parallel Bar Dips', 'Straight Bar Dips', 'ch tr.9 fd.7', base={'h': (.22, 1.20, .17), 'th': (-1, 0, 0), 'el': (.6, .1, -1)}, keys=[{'hip': (0, 1.27, -.02), 'lean': 10}, {'hip': (0, 1.00, -.16), 'lean': 42, 'hf': 14, 'nod': -6}], gear=straight_bar)

# --- RepDB batch 18: rows and single-arm machine work
from sets.k_rows import vhandle, dhandle, RM, srow
ex('Kneeling Cable Row', 'ub la.9 rd.7 bi.6 co.3', [dict(h=(-.12, -.18, .58), lean=10), dict(h=(-.115, -.36, .18), lean=-4)], 3.2, REP, {**KN, 'ap': 70, 'th': (0, 1, 0), 'el': (.35, -.6, -1), 'nod': 0}, rig='grip', gear=lambda g: (g.mat(-.65, .30), ptower(.85, vhandle)(g)), camera=(1, .22, .55), root='pin', at='knees', leg='fk', arm='ik')
srow('Cable Bent-Over Row', RM, (-.02, -.58, .30), (.01, -.42, .06), OV, (.6, -.5, -1), ptower(.12, bar_from, z=1.0), base=dict(lean=50, drop=.07, kn=(.35, 0, 1), nod=-12))
CS1 = keys_of('Chest-Supported Dumbbell Row')
like('Chest-Supported Dumbbell Row', 'Single-Arm Chest-Supported Dumbbell Row', keys=[{'hL': CS1[0]['h'], 'hR': CS1[0]['h']}, {'hL': CS1[1]['h'], 'hR': CS1[0]['h'], 'twist': -4}], held='L')
LR1 = keys_of('Machine Lateral Raise')
like('Machine Lateral Raise', 'Single-Arm Plate-Loaded Lateral Raise', keys=[{'uL': LR1[0]['u'], 'elL': LR1[0]['el'], 'uR': LR1[0]['u'], 'elR': LR1[0]['el']}, {'uL': LR1[1]['u'], 'elL': LR1[1]['el'], 'uR': LR1[0]['u'], 'elR': LR1[0]['el'], 'side': 3}])
PS = keys_of('Pistol Squat')
like('Pistol Squat', 'Shrimp Squat', 'q g.9 h.4 co.5', keys=[{**PS[0], 'hf': -14, 'kb': 96, 'ap': 30}, {**PS[1], 'drop': .28, 'lean': 40, 'hf': -8, 'kb': 116, 'ap': 34}])
like('Pistol Squat', 'Single-Leg High Box Squat', 'q g.9 h.3 co.4', keys=[PS[0], {**PS[1], 'drop': .17, 'lean': 30, 'hf': 66, 'kb': 10}], gear=box_behind(.56, -.30))
ex('Band Pull Apart', 'rd ub.9 tp.5', [{**FWDA, 'u': (.10, .12, 1), 'tw': 0}, {**SIDEA, 'u': (1, .10, .06), 'tw': 0}], 3.0, REP, STAND, root='high', rig='grip', gear=BANDW, camera=(.7, .2, 1))
copen_k = lambda g: (lambda q: (g.slab([q[0] + .02, q[1] - .055, 0], V(0, 1, 0), (.42, 1.0, .08)), [(g.beam([q[0] + .02, 0, z], [q[0] + .02, q[1] - .12, z], .06), g.box([q[0] + .02, .02, z], [.42, .04, .06])) for z in (-.36, .36)]))(g.at('kneeR'))
like('Copenhagen Plank', 'Bent-Knee Copenhagen Raises', base={'pin': (.34, .575, 0), 'kbR': 90}, at='kneeR', gear=copen_k)

# --- RepDB batch 19: rollouts, floor mobility, pilates on the side
def wheel(g): c = lambda i: (g.grip('L', i) + g.grip('R', i)) / 2; g.move(0, .19, .19, 0x2A2D31, lambda i: c(i) + V(-.03, 0, 0), lambda i: c(i) + V(.03, 0, 0)); g.rod(lambda i: c(i) + V(-.14, 0, 0), lambda i: c(i) + V(.14, 0, 0), .014)
RO_K = dict(root='pin', at='knees', leg='fk', arm='ik', af='c', rig='grip', camera=(1, .2, .55))
ex('Ab Roller', 'co la.6 tr.4 hf.4', [dict(lean=50, hf=50, kb=88, h=(-.12, -.46, .40)), dict(lean=70, hf=4, kb=24, h=(-.12, .40, .54))], 3.8, REP, {'ha': 3, 'pin': (0, .056, 0), 'nod': -8, 'th': (-1, 0, 0), 'el': (1, -.4, 0), 'ap': 80}, gear=lambda g: (g.mat(-.7, .9), wheel(g)), **RO_K)
def roll_bar(g):
    c = lambda i: (g.grip('L', i) + g.grip('R', i)) / 2
    g.rod(lambda i: c(i) + V(-.75, 0, 0), lambda i: c(i) + V(.75, 0, 0), .014)
    for s in (-1, 1): g.move(0, .45, .45, 0x2A2D31, lambda i, s=s: c(i) + V(s * .50, 0, 0), lambda i, s=s: c(i) + V(s * .56, 0, 0))
ex('Barbell Ab Rollout - On Knees', 'co la.6 tr.4 hf.4', [dict(lean=42, hf=42, kb=88, h=(.02, -.40, .26)), dict(lean=62, hf=4, kb=32, h=(.02, .40, .42))], 3.8, REP, {'ha': 3, 'pin': (0, .056, 0), 'nod': -8, 'th': (-1, 0, 0), 'el': (1, -.4, 0), 'ap': 80}, gear=lambda g: (g.mat(-.7, .9), roll_bar(g)), **RO_K)
COWA = dict(uR=(.04, 1, -.08), elR=(-.3, 0, -1), ebR=150, twR=90, uL=(.25, -1, -.25), elL=(1, 0, .3), ebL=112, twL=90)
like('Easy Pose', 'Cow Face Pose', 'tr sd.6 ch.5 g.4', each=COWA, arm='fk')
EAG = dict(drop=.11, lean=14, knR=(.05, 0, 1), hfL=72, kbL=100, haL=-22, hrL=-20, apL=20, u=(-.30, .30, 1), el=(1, 0, 0), eb=104, tw=60)
ex('Eagle Pose', 'q g.7 ad.6 rd.5 co.4', [EAG, {**EAG, 'drop': .12, 'lean': 16}], 6.0, SLOW, {'fwR': .022, 'foR': 5}, root='balx', legL='fk', lf='w', camera=(.7, .2, 1))
KHF = keys_of('Kneeling Hip Flexor'); RS = keys_of("Runner's Stretch")
like("Runner's Stretch", 'Low Lunge to Half Split', 'h hf.7 q.4 ca.4', keys=[{**RS[0], 'lean': 82}, {'hip': (0, .46, -.22), 'lean': 84, 'fzR': .80, 'fzL': -.22, 'fpR': -45, 'knR': (.1, .6, 1), 'nod': -10, 'hL': (.2, 0, .40), 'hR': (.22, 0, .44)}], seconds=6.0)
PIG = dict(hfR=92, haR=34, hrR=-90, kbR=110, apR=30, hfL=-88, haL=4, kbL=3, apL=80, h=(.24, 0, .18), el=(.7, 0, -1), hy=0)
ex('Pigeon Stretch', 'g hf.8 ab.5', [PIG, {**PIG, 'lean': 46, 'hfR': 132, 'hfL': -44, 'nod': -14, 'h': (.20, 0, .52)}], 6.0, SLOW, {'hip': (0, .17, 0), 'lean': 4}, root='fix', leg='fk', arm='flat', rig='palm-flat', gear=matf(-1.1, .8), camera=(.8, .25, .7))

# --- RepDB batch 20: wall crunch, ball pike, pilates side work
def crunch_wall(g):
    h = g.at('hips', 0); f = g.sole('L', 0, .0, .06); z = f[2] + .04; g.box([0, .80, z + .03], [1.5, 1.6, .06], 0xDDE2E6, .01); g.mat(h[2] - 1.3, z)
    g.move(0, .32, .32, 0x2A2D31, lambda i: mid(g, i) + V(0, -.01, 0), lambda i: mid(g, i) + V(0, .02, 0))
floor('Weighted Wall Crunch', 'co ob.3', [dict(bend=0), dict(bend=36, lean=-86, nod=12)], 2.8, REP, {'hf': 180, 'kb': 92, 'ha': 2, 'ap': -2, 'h': (-.14, -.08, .12), 'th': (0, 0, 1), 'el': (1, -.3, 0)}, **{**LEGF, 'arm': 'ik', 'gear': crunch_wall, 'camera': (1, .3, -.5)})
like('Exercise Ball Pull-In', 'Ball Pike', 'co hf.7 sd.5 fd.4', keys=[B0, {'lean': 132, 'pin': (0, SY, .02), 'hf': 56, 'kb': 4, 'ap': 40, 'nod': -20}])
like('Single Arm Kettlebell Military Press to Side', 'One-Arm Kettlebell Bottoms-Up Press', 'sd tr.6 fa.6 co.5', prop='kettlebell')
like('Single Arm Kettlebell Military Press to Side', 'Kettlebell Bottoms-Up Hold', 'fa sd.6 co.5', keys=[R0, {**R0, 'drop': .006}], times=HOLD, seconds=5.0, prop='kettlebell')
HC = keys_of('Kettlebell Hang Clean')
like('Kettlebell Hang Clean', 'Kettlebell Swing Clean', keys=[{'drop': .075, 'lean': 66, 'hR': (-.145, -.40, -.46), 'nod': -16}] + HC[1:-1] + [{**HC[-1], 'drop': .03, 'lean': 30, 'hR': (-.10, -.50, -.10)}])
DC = keys_of('Double Kettlebell Dead Clean'); OVH = {'h': (.02, .62, 0), 'el': (1, -.4, .3), 'th': (-.9, 0, -.45), 'sh': (-.004, .03, 0)}
HIKE = {'drop': .075, 'lean': 66, 'h': (-.08, -.40, -.46), 'nod': -16}
like('Double Kettlebell Dead Clean', 'Double Kettlebell Swing Snatch', 'g h.8 sd.7 ub.6 co.5', keys=[HIKE, {'drop': .01, 'lean': 10, 'h': (-.08, -.58, .22)}, {**DC[2], 'h': (0, -.18, .30)}, {**OVH, 'drop': .04, 'lean': 0}, {**OVH, 'drop': .004, 'lean': 0}, {'drop': .0, 'lean': 4, 'h': (0, -.20, .32), 'el': (.7, -.6, -.5)}, {'drop': .01, 'lean': 12, 'h': (-.08, -.58, .22)}, HIKE], prop='kettlebell-rack')
SPLITC = {'fzL': .34, 'fzR': -.40, 'fpR': 46, 'knL': (.2, 0, 1), 'knR': (.06, -.4, 1), 'drop': .16}
like('Double Kettlebell Dead Clean', 'Double Kettlebell Dead Split Snatch', 'g q.8 h.7 sd.7 ub.6 co.5', keys=[DC[0], DC[1], {**DC[2], 'h': (0, -.18, .30)}, {**OVH, **SPLITC, 'lean': 0}, {**OVH, **SPLITC, 'lean': 0, 'drop': .15}, {**OVH, 'drop': .004, 'lean': 0}, {**DC[5], 'drop': .01}, DC[0]], prop='kettlebell-rack')
from sets.r_cardio import run
HFA = lambda k, o: {f'hf{k}': -6, f'kb{k}': 128, f'ap{k}': 40, f'hf{o}': 2, f'kb{o}': 4, f'ap{o}': 6, f'u{k}': (.20, -1, .55), f'u{o}': (.20, -1, -.45), f'eb{k}': 90, f'eb{o}': 90, 'drop': -.016}
HFM = {'hfL': 2, 'kbL': 6, 'apL': 8, 'hfR': 2, 'kbR': 6, 'apR': 8, 'uL': (.20, -1, .05), 'uR': (.20, -1, .05), 'ebL': 90, 'ebR': 90, 'drop': -.016}
ex('Heel Flicks', 'h q.6 ca.8 g.4', [HFA('R', 'L'), HFM, HFA('L', 'R'), HFM], 1.1, [0, .25, .5, .75], {'el': (.35, 0, -1), 'tw': 78, 'lean': 2}, flow=True, fast=95, leg='fk', root='high', rig='palm', camera=(.7, .2, 1))
def side_band(g):
    a = g.at('ankleL', 0); x = float(np.sign(a[0]) or 1) * .95; anchor(g, (x, 0, a[2]), .16); g.stretch(lambda i: g.at('ankleL', i) + V(0, .02, 0), lambda i: V(x, .10, a[2]), .03)
like('Band Hip Abduction', 'Band Hip Adductions', 'ad hf.3 co.3', keys=[{'haL': 14, 'side': 0}, {'haL': -16, 'hfL': 10, 'side': 4, 'pside': 3}], gear=side_band)
PSB = {'uL': (0, -1, 0), 'elL': (0, 0, -1), 'ebL': 4, 'twL': 180, 'ha': 0, 'hf': 0, 'kb': 3, 'ap': 8, 'pin': (.62, .098, 0)}
ex('Pilates Side Bend', 'ob co.9 sd.6 ab.5', [{'pside': 58, 'side': -1, 'uR': (.30, -1, .35), 'elR': (1, 0, -.2), 'ebR': 8, 'twR': 90}, {'pside': 61, 'side': -12, 'uR': (-.35, 1, .02), 'elR': (1, 0, -.2), 'ebR': 8, 'twR': 90}], 4.0, SLOW, {**PSB, 'hL': (.59, 0, -.20)}, root='pin', at='ankleL', leg='fk', armL='flat', rig='palm-flat', camera=(.25, .22, 1), gear=sidemat)
PKS = {'pside': 34, 'hfL': 0, 'kbL': 92, 'apL': 60, 'haL': 0, 'haR': 52, 'kbR': 3, 'apR': 30, 'pin': (0, .056, 0), 'uL': (0, -1, 0), 'elL': (0, 0, -1), 'ebL': 4, 'twL': 180, 'hdR': (.12, .142, .0), 'elR': (1, -.25, .5)}
ex('Pilates Kneeling Side Kick', 'g ab.8 ob.6 co.6 hf.4', [{'hfR': 44}, {'hfR': -22}], 2.6, REP, {**PKS, 'hL': (.587, 0, .054)}, root='pin', at='kneeL', leg='fk', armR='ik', armL='flat', rig='palm-flat', camera=(.25, .22, 1), gear=sidemat)

# --- RepDB batch 22: figure-4, adductor on a bench, banded curl
def band_knee(g): [g.stretch(lambda i, k=k: g.grip(k, i), lambda i: g.at('kneeL', i) + V(0, .04, -.02), .025) for k in 'LR']; g.mat(-1.4, .5)
like('Banded Hamstring Stretch', 'Banded Figure-4 Stretch', 'g hf.4 lb.3', keys=[{'hfL': 184, 'kbL': 92, 'eb': 60}, {'hfL': 200, 'kbL': 96, 'eb': 76}], base={'hfR': 176, 'haR': 44, 'hrR': 84, 'kbR': 104, 'apR': 10, 'u': (.12, .2, 1)}, gear=band_knee)
def bench_heel(g): a = g.at('ankleL', 0); h = max(a[1] - .07, .2); g.box([a[0] + float(np.sign(a[0])) * .05, h / 2, a[2]], [.40, h, 1.1], BENCH_C, .02)
like('Band Hip Abduction', 'Bench Adductor Stretch', 'ad h.3', keys=[{'drop': .05, 'side': 0}, {'drop': .14, 'side': 10, 'pside': 4, 'lean': 8}], base={'haL': 66, 'hfL': 0, 'kbL': 3, 'apL': -10, 'fwR': .03, 'knR': (.3, 0, 1)}, gear=bench_heel, seconds=6.0, times=SLOW)
def band_curl(g): [g.stretch(lambda i, k=k: g.grip(k, i) + V(0, -.02, 0), lambda i, k=k: g.sole(k, i, .01, .10), .025) for k in 'LR']
like('Close-Grip Barbell Curl', 'Close-Grip EZ-Bar Curl with Band', prop='ez', gear=band_curl)
like('Banded Hamstring Stretch', 'On-Your-Back Quad Stretch', 'q hf.7', keys=[{'hfL': 86, 'kbL': 146, 'hrL': 80, 'haL': 12}, {'hfL': 84, 'kbL': 152, 'hrL': 80, 'haL': 12}], base={'u': (.30, -1, -.02), 'el': (1, 0, -.2), 'eb': 8, 'tw': 176}, gear=matf(-1.4, .5), camera=(-1, .35, .5))
def bench_back(g): h = g.at('hips', 0); g.box([0, (h[1] - .12) / 2, h[2] - .45], [.30, h[1] - .12, 1.1], BENCH_C, .02)
ex('Flat Bench Leg Pull-In', 'co hf.8 ob.3', [dict(hf=48, kb=4, lean=-42), dict(hf=124, kb=116, lean=-38, bend=10)], 3.0, REP, {'hip': (0, .545, 0), 'ha': 2, 'ap': 30, 'h': (-.05, -.42, -.22), 'th': (0, 1, 0), 'el': (.6, .3, -1), 'nod': 6}, root='fix', leg='fk', arm='ik', rig='grip', gear=bench_back, camera=(1, .22, .5))

# --- RepDB batch 23: bridge press, side throw, rope climb
FPK = keys_of('Kettlebell Floor Press')
like('Kettlebell Floor Press', 'One Arm Kettlebell Floor Glute Bridge Press', 'g ch.8 tr.6 h.5 co.4', keys=[{'hL': FPK[1]['h'], 'hR': (.34, -.14, .05), 'el': FPK[1]['el']}, {'hL': FPK[0]['h'], 'hR': (.34, -.14, .05), 'el': FPK[0]['el']}], base={'hip': (0, .33, -.4), 'lean': -112, 'fz': .30, 'nod': 16}, held='L')
like('Medicine Ball Throw', 'Medicine Ball Side Throw', 'ob co.8 g.6 sd.4', keys=[{'h': (-.06, -.30, .30), 'twist': 50, 'pturn': 14, 'drop': .07, 'lean': 8}, {'h': (-.06, -.32, .30), 'twist': 56, 'pturn': 16, 'drop': .08, 'lean': 8}, {'h': (-.05, -.04, .58), 'twist': -26, 'pturn': -10, 'drop': .03, 'lean': 4}, {'h': (-.05, -.02, .58), 'twist': -30, 'pturn': -12, 'drop': .03, 'lean': 4}, {'h': (-.05, -.10, .50), 'twist': -10, 'drop': .03, 'lean': 4}, {'h': (-.06, -.30, .30), 'twist': 50, 'pturn': 14, 'drop': .07, 'lean': 8}], base={'fzR': .0, 'fzL': .0, 'fw': .16, 'fpL': 0, 'fo': 12})
def climb_rope(g): z = (g.grip('L', 0)[2] + g.grip('R', 0)[2]) / 2; g.beam([0, 0, z], [0, 4.2, z], .035, color=0xC2A574); g.box([0, 4.25, z], [.5, .1, .3], 0x8A9298, .01)
RC = lambda a, b: {'hL': (-.165, a, .32), 'hR': (-.165, b, .32)}
RCL = {'hf': 62, 'kb': 84, 'haL': 2, 'haR': 10, 'ap': 30, 'hfR': 50, 'kbR': 100}
ex('Rope Climb', 'la bi.9 fa.9 ub.7 co.6', [{**RC(.62, .30), 'hip': (0, 1.80, 0), 'lean': 3}, {**RC(.30, .62), 'hip': (0, 1.80, 0), 'lean': 3, 'hfL': 50, 'kbL': 100, 'hfR': 62, 'kbR': 84}], 2.4, REP, {**RCL, 'th': (0, 0, 1), 'el': (.4, -.3, -1), 'nod': 0}, root='fix', leg='fk', arm='ik', rig='grip', gear=climb_rope, camera=(1, .1, .8))
from sets.r_cardio import sled as rsled
srow('Sled Row', 'ub la.9 rd.7 bi.6 q.4 co.4', (.0, -.30, .58), (.06, -.34, .14), (0, 1, 0), (.4, -.6, -1), rsled(1.8, strap=True), base=dict(lean=24, drop=.12, fw=.13, fo=14, kn=(.4, 0, 1), nod=-6))

# --- RepDB batch 24: archer pull-up and the last floor flows
from sets.k_rows import prone_incline
BOR = keys_of('Barbell Bent Over Row')
like('Chest-Supported Dumbbell Row', 'Chest-Supported Smith Machine Row', keys=[BOR[0], {'bar': (-.33, .24)}], base={'h': None, 'gw': .165, 'th': (-1, 0, 0), 'el': (.45, -.1, -1)}, arm='bar', barf='press', zbar=True, prop='bar-heavy', held=None, gear=lambda g: (prone_incline()(g), smith(g)))

def wrong(e, has):
    """The mistakes of the exercises in this file, most common first."""
    from mistakes import M, add, neck
    if has('lever'): return [M('pike', 'Hips bend and the legs drop', 'hips', 'side', add(1, 1, hf=28, lean=4)), M('sag', 'Hips sag below the line', 'hips', 'side', add(1, 1, bend=-22, hf=-14)), M('knees', 'Knees bend', 'knees', 'side', add(1, 1, kb=55))]
    return [neck(28, 1.)]
