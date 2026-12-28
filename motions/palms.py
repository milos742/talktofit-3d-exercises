"""python3 palms.py [ids]: flags clips where a hand rests on the floor but the palm is not flat.

A hand counts as resting when part of it is within 3 cm of the floor. Its palm is flat when the back of the hand
(the grip bone's local z axis) points straight up; more than 25 degrees off is reported. With no ids it checks all
of our own clips (set z_fitler). Clips in OK rest their hands on purpose some other way (arms lying at the sides,
weights held near the floor, fingertips on the heels) and are skipped. Clips in TIP rest on the fingertips on
purpose (yoga folds and lunges, as usually taught): their palm may sit up to 45 degrees off flat.

Which to use: weight-bearing hands (push-ups, planks, all fours, downward dog, wide-legged fold) lie flat;
folds, lunges and standing balances where the hands only steady the body rest on the fingertips.

The usual fix is arm='flat' (or armL/armR='flat') with h=(x, 0, z): the hand is laid flat at that floor spot, fingers
forward, hy turns them, tip=30..40 rests the hand on its fingertips (heel of the hand lifted), hp=90 stands the flat hand up on a wall in front (fingers up), hp=-90 onto a shin.
In hand='w' and 'flat' modes x is mirrored per side: positive x puts each hand on its own side.
"""
import sys, json
import numpy as np
from check import read
from rig import Rig, ROOT

OK = {'tuck-crunch', 'oblique-crunches', 'elbow-to-knee', 'cable-reverse-crunch', 'crunch-legs-on-exercise-ball', 'lying-glute',
      'smith-machine-leg-press', 'double-kettlebell-dead-clean', 'corpse-pose', 'knee-to-chest-stretch', 'supine-spinal-twist',
      'supine-windshield-wipers', 'reclined-butterfly', 'legs-up-the-wall-pose', 'scissor-kick', 'camel-pose', 'flutter-kicks',
      'cross-body-crunch', 'stability-ball-hip-bridge', 'wall-hamstring-stretch', 'plow-pose', 'latissimus-dorsi-smr'}

TIP = {'standing-forward-fold', 'standing-forward-fold-to-half-lift', 'pyramid-pose', 'standing-split', 'runners-stretch',
       'low-lunge-to-half-split'}

def check(ex, rigs):
    h, a = read(ROOT / f'data/clips/{ex}-male.bin'); r = rigs.get(h['rig']) or rigs.setdefault(h['rig'], Rig(h['rig'])); J = r.joints
    M = a('good').reshape(-1, len(J), 3, 4).astype(float); own = np.array(J)[r.weight.argmax(1)]; worst = (0., '')
    for f in range(0, len(M), 4):
        s = r.pose(M[f])
        for k in 'LR':
            v = s[own == 'grip' + k]
            if not len(v) or v[:, 1].min() > .03: continue
            off = np.degrees(np.arccos(min(1., abs(M[f][J.index('grip' + k)][1, 2]))))
            if off > worst[0]: worst = (off, f'{k} at {f / len(M):.2f}')
    return worst

if __name__ == '__main__':
    ids = sys.argv[1:] or [c['id'] for c in json.load(open(ROOT / 'data/catalog.json')) if c['set'] == 'z_fitler' and c['id'] not in OK]
    rigs, bad = {}, 0
    for ex in ids:
        off, where = check(ex, rigs)
        if off > (45 if ex in TIP else 25): bad += 1; print(f'{ex:45s} palm {off:3.0f} deg off flat ({where})')
    print(len(ids), 'clips checked,', bad, 'with a hand not flat on the floor')
