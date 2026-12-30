import csv
from pathlib import Path
import numpy as np,joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report,confusion_matrix

def main():
    root=Path(__file__).resolve().parents[1]; path=root/"data/gestures.csv"
    if not path.exists(): raise SystemExit("Record samples first: python tools/record_gestures.py --label wave")
    rows=[r for r in csv.reader(path.open(encoding="utf-8")) if len(r)==64]
    if len(rows)<30 or len({r[0] for r in rows})<2: raise SystemExit("Need 30+ samples across at least 2 labels.")
    y=np.array([r[0] for r in rows]); X=np.array([[float(v) for v in r[1:]] for r in rows],dtype=np.float32)
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
    model=RandomForestClassifier(n_estimators=250,class_weight="balanced",random_state=42).fit(Xtr,ytr)
    pred=model.predict(Xte); print(classification_report(yte,pred,zero_division=0)); print("Confusion matrix:",confusion_matrix(yte,pred,labels=model.classes_))
    out=root/"models/gesture_model.joblib"; out.parent.mkdir(exist_ok=True); joblib.dump(model,out); print("Saved",out)
if __name__=="__main__": main()
