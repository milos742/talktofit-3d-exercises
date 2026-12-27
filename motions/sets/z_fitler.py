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
from gear import BLUE, DARK, FRAME, STEEL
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

def wrong(e, has):
    """The mistakes of the exercises in this file, most common first."""
    from mistakes import M, add, neck
    if has('lever'): return [M('pike', 'Hips bend and the legs drop', 'hips', 'side', add(1, 1, hf=28, lean=4)), M('sag', 'Hips sag below the line', 'hips', 'side', add(1, 1, bend=-22, hf=-14)), M('knees', 'Knees bend', 'knees', 'side', add(1, 1, kb=55))]
    return [neck(28, 1.)]
