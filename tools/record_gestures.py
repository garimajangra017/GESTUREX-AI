import argparse,csv
from pathlib import Path
import cv2
from src.hand_tracker import HandTracker
from src.features import normalize_landmarks

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--label",required=True); ap.add_argument("--samples",type=int,default=150); args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]; dest=root/"data/gestures.csv"; dest.parent.mkdir(parents=True,exist_ok=True)
    tracker=HandTracker(max_hands=1); cap=cv2.VideoCapture(0,cv2.CAP_DSHOW)
    if not cap.isOpened(): raise RuntimeError("Cannot open webcam")
    n=0
    try:
        with dest.open("a",newline="",encoding="utf-8") as f:
            writer=csv.writer(f)
            while n<args.samples:
                ok,frame=cap.read()
                if not ok: break
                frame=cv2.flip(frame,1); frame,hands=tracker.process(frame)
                if hands: writer.writerow([args.label,*normalize_landmarks(hands[0]["landmarks"]).tolist()]); n+=1
                cv2.putText(frame,f"{args.label}: {n}/{args.samples}",(20,40),cv2.FONT_HERSHEY_SIMPLEX,.7,(0,255,255),2)
                cv2.imshow("Record samples - Q to stop",frame)
                if cv2.waitKey(1)&0xFF==ord("q"): break
    finally: cap.release(); tracker.close(); cv2.destroyAllWindows()
    print(f"Recorded {n} samples in {dest}")
if __name__=="__main__": main()
