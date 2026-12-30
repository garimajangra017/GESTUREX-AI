import numpy as np

def normalize_landmarks(points):
    a=np.asarray(points,dtype=np.float32)
    if a.shape != (21,3): raise ValueError("Expected 21 landmarks")
    a=a-a[0]
    scale=float(np.max(np.linalg.norm(a[:,:2],axis=1)))
    if scale>1e-6: a=a/scale
    return a.flatten()

def finger_states(p):
    wrist=np.array(p[0][:2])
    tips=[8,12,16,20]; pips=[6,10,14,18]
    fingers=[np.linalg.norm(np.array(p[t][:2])-wrist)>np.linalg.norm(np.array(p[j][:2])-wrist)*1.12 for t,j in zip(tips,pips)]
    thumb=abs(p[4][0]-p[2][0])>abs(p[3][0]-p[2][0])*1.25
    return [bool(thumb)]+[bool(x) for x in fingers]

def pinch_distance(p):
    return float(np.linalg.norm(np.array(p[4][:2])-np.array(p[8][:2])))
