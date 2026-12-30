# ✋ GESTUREX AI

### AI-Powered Real-Time Hand Gesture Recognition and Virtual Interaction System

GESTUREX AI is a Python-based computer vision project that allows users to control computer activities using hand gestures. It uses a webcam, OpenCV and MediaPipe to detect hand movements and perform different virtual actions in real time.

## 🚀 Features

- **Real-Time Hand Tracking:** Detects and tracks hand movements through a webcam.
- **Gesture Recognition:** Recognizes supported hand gestures.
- **Virtual Mouse:** Controls the computer cursor using hand movements.
- **Air Drawing:** Draws on a virtual canvas using finger movements.
- **Presentation Control:** Navigates PowerPoint slides using hand gestures.
- **Session Monitoring:** Records session activity and statistics.

## ⚙️ How It Works

GESTUREX AI follows a simple computer vision workflow:

1. **Webcam Capture:** Captures live video of the user's hand.
2. **Hand Detection:** MediaPipe detects the hand and identifies 21 landmarks.
3. **Feature Extraction:** Processes landmark positions to understand finger movements.
4. **Gesture Recognition:** Identifies supported gestures using predefined rules or an optional trained model.
5. **Action Mapping:** Converts recognized gestures into virtual commands.
6. **Execution:** Performs the corresponding action in the selected mode.

## 🖥️ How to Use

### 1. 🖱️ Virtual Mouse Mode

1. Run the project using `python run.py`.
2. Press `1` to activate Mouse Mode.
3. Press `SPACE` to enable actions.
4. Move your index finger to control the mouse cursor.
5. Bring your thumb and index finger together to perform a click.

### 2. 🎨 Air Drawing Mode

1. Run the project.
2. Press `2` to activate Drawing Mode.
3. Press `SPACE` to enable drawing.
4. Move your index finger in front of the webcam to draw.
5. Make a fist to use the eraser.
6. Press `C` to clear the canvas.
7. Press `S` to save your drawing.

### 3. 📊 Presentation Control Mode

1. Open your PowerPoint presentation.
2. Press `F5` to start the slideshow.
3. Run GESTUREX AI.
4. Press `3` to activate Presentation Mode.
5. Press `SPACE` to enable gesture actions.
6. Show the supported hand gestures in front of the webcam.
7. Use the configured left and right navigation gestures to move between slides.

**Note:** Keep the PowerPoint slideshow active while using gesture controls.

## ⌨️ Keyboard Controls

| Key | Function |
|---|---|
| 1 | Mouse Mode |
| 2 | Drawing Mode |
| 3 | Presentation Mode |
| SPACE | Pause / Resume Actions |
| C | Clear Canvas |
| S | Save Drawing |
| H | Display Help |
| Q | Quit Application |

## 🛠️ Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- Scikit-learn
- PyAutoGUI
- Streamlit

## 📂 Project Structure

```text
GESTUREX_AI/
│
├── config/
├── data/
├── models/
├── outputs/
│
├── src/
│   ├── hand_tracker.py
│   ├── features.py
│   ├── gestures.py
│   ├── mouse_controller.py
│   ├── drawing.py
│   ├── actions.py
│   └── session_logger.py
│
├── tools/
│   ├── record_gestures.py
│   └── train_model.py
│
├── dashboard.py
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

**Prerequisites:** Python 3.11, VS Code and a working webcam.

**Step 1: Clone the repository**

```bash
git clone https://github.com/garimajangra017/GESTUREX-AI.git
```

**Step 2: Open the project folder**

```bash
cd GESTUREX-AI
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the environment (Windows)**

```powershell
venv\Scripts\activate
```

**Step 5: Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**Step 6: Run the application**

```bash
python run.py
```

## 🔮 Future Improvements

- Advanced gesture recognition using deep learning.
- Voice command integration.
- Virtual keyboard control.
- Improved gesture accuracy and response time.
- Additional touch-free computer controls.

## 👩‍💻 Author

**Garima Jangra**

GitHub: [@garimajangra017](https://github.com/garimajangra017)

---

⭐ If you like this project, don't forget to star the repository!

**GESTUREX AI – Control Your Digital World with Hand Gestures.** ✋
