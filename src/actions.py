import pyautogui

def presentation_action(gesture):
    if gesture=="peace": pyautogui.press("right"); return "Next slide"
    if gesture=="thumbs_up": pyautogui.press("left"); return "Previous slide"
    return ""
