import json,time
from pathlib import Path
import cv2
from src.hand_tracker import HandTracker
from src.gestures import classify_gesture
from src.mouse_controller import MouseController
from src.drawing import AirCanvas
from src.actions import presentation_action
from src.session_logger import SessionLogger

ROOT=Path(__file__).parent

def main():
    cfg=json.loads((ROOT/"config/settings.json").read_text(encoding="utf-8"))
    tracker=HandTracker(cfg["max_hands"],cfg["detection_confidence"],cfg["tracking_confidence"])
    cap=cv2.VideoCapture(cfg["camera_index"],cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH,cfg["camera_width"]); cap.set(cv2.CAP_PROP_FRAME_HEIGHT,cfg["camera_height"])
    if not cap.isOpened(): tracker.close(); raise RuntimeError("Webcam unavailable. Close other camera apps or change camera_index.")
    mouse=MouseController(cfg["screen_margin"],cfg["smoothing"],cfg["click_cooldown"])
    canvas=AirCanvas(cfg["camera_width"],cfg["camera_height"])
    logger=SessionLogger(ROOT/cfg["metrics_path"])
    model=None
    if cfg.get("use_ml_model"):
        import joblib
        mp=ROOT/cfg["model_path"]
        if mp.exists(): model=joblib.load(mp)
        else: print("ML model missing; using rule-based recognition.")
    mode="MOUSE"; enabled=False; help_on=True; last=time.time(); fps=0; last_action=""; action_at=0
    try:
        while True:
            ok,frame=cap.read()
            if not ok: raise RuntimeError("Could not read webcam frame.")
            frame=cv2.flip(frame,1); frame,hands=tracker.process(frame)
            gesture="no hand"; confidence=0
            if hands:
                p=hands[0]["landmarks"]; gesture,confidence=classify_gesture(p,model)
                x,y=p[8][0],p[8][1]
                if enabled and mode=="MOUSE":
                    if gesture=="point": mouse.move(x,y)
                    elif gesture=="pinch": mouse.click()
                    elif gesture=="fist": mouse.stop_drag()
                elif enabled and mode=="DRAW":
                    if gesture=="point": canvas.draw(x,y)
                    elif gesture=="fist": canvas.draw(x,y,True)
                    else: canvas.release()
                elif enabled and mode=="PRESENT":
                    now=time.monotonic()
                    if gesture in ("peace","thumbs_up") and gesture!=last_action and now-action_at>.8:
                        presentation_action(gesture); last_action=gesture; action_at=now
                    elif gesture not in ("peace","thumbs_up"): last_action=""
            else: canvas.release(); mouse.stop_drag()
            now=time.time(); dt=now-last; fps=(.9*fps+.1/dt) if fps and dt>0 else (1/dt if dt>0 else 0); last=now
            if mode=="DRAW": frame=cv2.addWeighted(frame,1,canvas.canvas,.9,0)
            status="ACTIVE" if enabled else "PAUSED"; color=(60,220,90) if enabled else (40,150,255)
            cv2.rectangle(frame,(10,10),(440,145),(18,24,42),-1)
            rows=[f"GESTUREX AI | {mode}",f"Gesture: {gesture}",f"Confidence: {confidence:.0%}" if confidence is not None else "Confidence: ML",f"FPS: {fps:.1f} | Hands: {len(hands)} | {status}"]
            for i,s in enumerate(rows): cv2.putText(frame,s,(22,40+i*28),cv2.FONT_HERSHEY_SIMPLEX,.62,color if i==3 else (230,235,245),2)
            if help_on: cv2.putText(frame,"1 Mouse | 2 Draw | 3 Present | SPACE Pause | C Clear | S Save | Q Quit",(14,frame.shape[0]-18),cv2.FONT_HERSHEY_SIMPLEX,.48,(230,230,230),1)
            cv2.imshow("GESTUREX AI - Real-time Interaction",frame)
            logger.write(fps,len(hands),gesture,mode,enabled)
            key=cv2.waitKey(1)&0xFF
            if key==ord("q"): break
            if key==ord("1"): mode="MOUSE"
            elif key==ord("2"): mode="DRAW"
            elif key==ord("3"): mode="PRESENT"
            elif key==32: enabled=not enabled; mouse.stop_drag()
            elif key==ord("c"): canvas.clear()
            elif key==ord("s"): print("Saved:",canvas.save(ROOT/"outputs"))
            elif key==ord("h"): help_on=not help_on
    finally:
        mouse.stop_drag(); cap.release(); tracker.close(); cv2.destroyAllWindows()

if __name__=="__main__": main()
