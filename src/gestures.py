from .features import finger_states,pinch_distance,normalize_landmarks

def classify_gesture(points, model=None):
    if model is not None:
        try:
            x=normalize_landmarks(points).reshape(1,-1)
            pred=str(model.predict(x)[0])
            conf=float(max(model.predict_proba(x)[0])) if hasattr(model,"predict_proba") else None
            return pred,conf
        except Exception: pass
    thumb,index,middle,ring,pinky=finger_states(points)
    if pinch_distance(points)<.055: return "pinch",.92
    if index and middle and not ring and not pinky: return "peace",.90
    if index and not middle and not ring and not pinky: return "point",.88
    if thumb and not index and not middle and not ring and not pinky: return "thumbs_up",.82
    if not any([thumb,index,middle,ring,pinky]): return "fist",.90
    if index and middle and ring and pinky: return "open_palm",.90
    return "unknown",.50
