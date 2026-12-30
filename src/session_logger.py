import json
from pathlib import Path
from datetime import datetime,timezone

class SessionLogger:
    def __init__(self,path):
        self.path=Path(path); self.path.parent.mkdir(parents=True,exist_ok=True)
    def write(self,fps,hands,gesture,mode,enabled):
        row={"time":datetime.now(timezone.utc).isoformat(),"fps":round(float(fps),2),
             "hands":int(hands),"gesture":gesture,"mode":mode,"controls_enabled":bool(enabled)}
        with self.path.open("a",encoding="utf-8") as f: f.write(json.dumps(row)+"\n")
