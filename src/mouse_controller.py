import time
import pyautogui

class MouseController:
    def __init__(self,margin=80,smoothing=.25,cooldown=.65):
        self.width,self.height=pyautogui.size()
        self.smoothing=smoothing; self.cooldown=cooldown
        self.last=None; self.last_click=0; self.dragging=False
        pyautogui.FAILSAFE=True; pyautogui.PAUSE=.01

    def move(self,x,y):
        target=(int(max(0,min(self.width-1,x*self.width))),int(max(0,min(self.height-1,y*self.height))))
        if self.last is None: self.last=target
        else:
            a=self.smoothing
            self.last=(int(self.last[0]+(target[0]-self.last[0])*a),int(self.last[1]+(target[1]-self.last[1])*a))
        pyautogui.moveTo(*self.last)

    def click(self):
        now=time.monotonic()
        if now-self.last_click>=self.cooldown:
            pyautogui.click(); self.last_click=now

    def stop_drag(self):
        if self.dragging: pyautogui.mouseUp(); self.dragging=False
