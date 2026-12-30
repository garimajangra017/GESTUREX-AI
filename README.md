# ✋ GESTUREX AI – Control Your Digital World with Hand Gestures

**AI-Powered Real-Time Hand Gesture Recognition and Virtual Interaction System**

GESTUREX AI is a computer vision-based project that allows users to interact with their computer using natural hand gestures. It uses Python, OpenCV and MediaPipe to detect and track hand movements in real time and translate them into virtual actions.

The project aims to make human-computer interaction more natural, touch-free and interactive without depending entirely on a traditional mouse or keyboard.

---

## 🚀 Key Features

### 1. Real-Time Hand Tracking
- Detects and tracks hands using a webcam.
- Identifies 21 hand landmarks.
- Displays hand structure and movement in real time.
- Supports real-time gesture analysis.

### 2. AI-Based Gesture Recognition
- Recognizes different hand gestures.
- Identifies hand positions and finger movements.
- Uses landmark-based features for gesture classification.
- Supports an optional custom gesture training workflow.

### 3. Virtual Mouse Control
- Controls the mouse cursor using hand movement.
- Uses finger positions for cursor navigation.
- Supports pinch-based clicking.
- Provides touch-free computer interaction.

### 4. Air Drawing Canvas
- Allows users to draw in the air using hand movements.
- Supports multiple brush colours.
- Includes an eraser function.
- Allows users to clear the canvas.
- Saves drawings as PNG images.

### 5. Presentation Control
- Supports gesture-based presentation navigation.
- Allows previous and next slide actions through hand gestures.
- Designed for hands-free presentation interaction.

### 6. Session Monitoring
- Records session-related activity and metrics.
- Stores session information locally.
- Includes a dashboard for viewing recorded session statistics.

---

## ⚙️ How It Works

GESTUREX AI follows a computer vision-based workflow:

1. **Webcam Input:** Captures live video from the webcam.
2. **Hand Detection:** MediaPipe detects the hand in each frame.
3. **Landmark Extraction:** Identifies 21 hand landmarks.
4. **Feature Extraction:** Processes landmark coordinates into useful features.
5. **Gesture Recognition:** Identifies supported hand gestures.
6. **Action Mapping:** Converts recognized gestures into virtual commands.
7. **Real-Time Output:** Performs the corresponding action on the computer.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language |
| OpenCV | Image processing and webcam handling |
| MediaPipe | Hand detection and landmark tracking |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning and gesture model training |
| PyAutoGUI | Virtual mouse and keyboard interaction |
| Streamlit | Session monitoring dashboard |
| JSON | Configuration and session data storage |

---

## 📂 Project Structure

```text
GESTUREX_AI/
│
├── config/
│   └── settings.json
│
├── data/
│
├── models/
│
├── outputs/
│
├── src/
│   ├── __init__.py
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

---

## 💻 Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.11
- VS Code
- Webcam
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/garimajangra017/GESTUREX-AI.git
```

### Step 2: Open Project Folder

```bash
cd GESTUREX-AI
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the Project

```bash
python run.py
```

---

## 🎮 Application Controls

| Key | Function |
|---|---|
| 1 | Activate Mouse Mode |
| 2 | Activate Drawing Mode |
| 3 | Activate Presentation Mode |
| SPACE | Pause / Resume Actions |
| C | Clear Drawing Canvas |
| S | Save Drawing |
| H | Display Help |
| Q | Quit Application |

**Drawing Controls:** The drawing module includes multiple brush colours and eraser support. Keyboard colour selection requires integration in the main application controller.

---

## 🎯 Project Objectives

- Develop a real-time hand gesture recognition system.
- Explore computer vision and machine learning concepts.
- Enable touch-free computer interaction.
- Implement gesture-based virtual mouse control.
- Create an interactive air drawing environment.
- Explore gesture-controlled presentation navigation.
- Build a modular and expandable application.

---

## 🔮 Future Enhancements

- Advanced gesture recognition using deep learning.
- Custom gesture recognition with improved model integration.
- Voice command integration.
- Virtual keyboard control.
- Volume and brightness control.
- Improved gesture accuracy and response time.
- More interactive dashboard visualizations.
- Additional accessibility features.

---

## 📌 Applications

- Human-computer interaction
- Touch-free computer control
- Interactive learning
- Digital presentations
- Virtual drawing
- Computer vision research
- Accessibility-oriented applications

---

## 👩‍💻 Author

**Garima Jangra**

GitHub: [@garimajangra017](https://github.com/garimajangra017)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

Your support and feedback are appreciated!

---

**GESTUREX AI – Making Human-Computer Interaction More Natural, Interactive and Intelligent.** ✋
