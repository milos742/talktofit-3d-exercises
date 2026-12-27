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

def wrong(e, has):
    """The mistakes of the exercises in this file, most common first."""
    from mistakes import M, add, neck
    if has('lever'): return [M('pike', 'Hips bend and the legs drop', 'hips', 'side', add(1, 1, hf=28, lean=4)), M('sag', 'Hips sag below the line', 'hips', 'side', add(1, 1, bend=-22, hf=-14)), M('knees', 'Knees bend', 'knees', 'side', add(1, 1, kb=55))]
    return [neck(28, 1.)]
