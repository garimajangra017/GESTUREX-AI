# ✋ GESTUREX AI – Control Your Digital World with Hand Gestures

\<p align="center"> \<img src="docs/images/gesturex-banner.png" alt="GESTUREX AI Banner" width="100%"> \</p>

\<p align="center"> \<strong>AI-Powered Real-Time Hand Gesture Recognition & Virtual Interaction System\</strong> \</p>

\<p align="center"> \<img src="[https://img.shields.io/badge/Python-3.11-blue?logo=python](https://img.shields.io/badge/Python-3.11-blue?logo=python)"> \<img src="[https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv)"> \<img src="[https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)"> \<img src="[https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-yellow?logo=scikitlearn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-yellow?logo=scikitlearn)"> \<img src="[https://img.shields.io/badge/Status-Development-purple](https://img.shields.io/badge/Status-Development-purple)"> \</p>

---

## 🌟 About The Project

**GESTUREX AI** is an AI-powered computer vision project that allows users to interact with their computer using natural hand gestures.

The system uses a webcam to detect and track hand movements in real time. It identifies different hand gestures and translates them into virtual computer interactions such as cursor movement, clicking, air drawing, and presentation navigation.

The main goal of GESTUREX AI is to explore touch-free human-computer interaction by combining computer vision, hand tracking, and machine learning.

**Move your hand. Make a gesture. Control your computer!**

## ✨ Key Features

### 👋 1. Real-Time Hand Tracking

- Detects hands through a webcam.
- Tracks up to two hands.
- Identifies 21 hand landmarks.
- Displays hand skeleton connections.
- Shows hand tracking information.

### 🧠 2. Hand Gesture Recognition

Recognizes several basic hand gestures using landmark-based detection.

| Gesture   | Example | Recognition            |
| --------- | ------- | ---------------------- |
| Open Palm | 🖐️      | Open hand              |
| Fist      | ✊      | Closed hand            |
| Peace     | ✌️      | Two fingers            |
| Point     | ☝️      | Index finger           |
| Pinch     | 🤏      | Thumb and index finger |
| Thumbs Up | 👍      | Thumb gesture          |

### 🖱️ 3. Virtual Mouse Control

- Move the cursor using your index finger.
- Use a pinch gesture for clicking.
- Includes cursor smoothing and click cooldown.
- Provides a safety pause/resume option.

### 🎨 4. Air Drawing

Draw on a virtual canvas using hand movements.

- Create drawings using your finger.
- Clear the drawing canvas.
- Save drawings as PNG images.
- Supports an eraser gesture.
- Colour selection and separated drawing strokes can be extended through the drawing controls.

### 📊 5. Presentation Control

- Switch to presentation mode.
- Send next-slide and previous-slide keyboard commands.
- Interact with a presentation using supported hand gestures.

### 📈 6. Performance Monitoring

- Displays frames per second (FPS).
- Shows detected hand count.
- Displays recognized gesture and confidence information.
- Stores session metrics locally.

### 🤖 7. Custom Gesture Training

- Record custom hand landmark samples.
- Train a Random Forest classifier.
- Evaluate the model using a classification report and confusion matrix.
- Save the trained model for gesture prediction.

### 📉 8. Analytics Dashboard

A Streamlit dashboard reads saved session metrics and displays available performance information.

---

## 🔄 How GESTUREX AI Works

The system follows a computer vision-based processing pipeline:

\<p align="center"> \<img src="docs/images/gesturex-workflow\.png" alt="GESTUREX AI Workflow" width="90%"> \</p>

**Processing Steps:**

1. **Webcam Input:** Captures live video frames.
2. **Hand Detection:** MediaPipe identifies the hand.
3. **Landmark Extraction:** Detects 21 hand landmark points.
4. **Feature Processing:** Normalizes landmark coordinates and extracts gesture features.
5. **Gesture Recognition:** Identifies gestures using rule-based logic or an optional trained ML model.
6. **Action Execution:** Performs the corresponding virtual interaction.
7. **Performance Logging:** Records session information for analysis.

## 🖼️ Gesture Examples & Project Preview

Add your actual project screenshots in the `docs/images/` folder.

### Hand Tracking

\<p align="center">
&#x20; \<img src="docs/images/hand-tracking.png" alt="Hand Tracking and 21 Landmarks" width="80%">
\</p>

_Example: Webcam-based hand detection with 21 landmark points._

### Virtual Mouse

\<p align="center">
&#x20; \<img src="docs/images/virtual-mouse.png" alt="Virtual Mouse Control" width="80%">
\</p>

_Example: Moving the cursor using hand movements._

### Air Drawing

\<p align="center"> \<img src="docs/images/air-drawing.png" alt="Air Drawing Interface" width="80%"> \</p>

_Example: Drawing on a virtual canvas using finger movements._

### Presentation Control

\<p align="center"> \<img src="docs/images/presentation-control.png" alt="Gesture-Based Presentation Control" width="80%"> \</p>

_Example: Navigating presentation slides through gestures._

> Note: Replace these example image paths with screenshots captured from your actual running application. Do not use sample images as proof of implemented functionality.

---

## 🎮 Keyboard Controls

| Key     | Action                          |
| ------- | ------------------------------- |
| `1`     | Activate Mouse Mode             |
| `2`     | Activate Drawing Mode           |
| `3`     | Activate Presentation Mode      |
| `SPACE` | Enable / Pause Computer Actions |
| `C`     | Clear Drawing Canvas            |
| `S`     | Save Drawing                    |
| `H`     | Display Help                    |
| `Q`     | Quit Application                |

**Safety:** Computer actions start paused. Press `SPACE` to enable them.

---

## 🛠️ Technologies Used

| Technology   | Purpose                                     |
| ------------ | ------------------------------------------- |
| Python 3.11  | Core programming language                   |
| OpenCV       | Webcam and image processing                 |
| MediaPipe    | Hand detection and landmark tracking        |
| NumPy        | Numerical computations                      |
| Scikit-learn | Machine learning and gesture classification |
| Joblib       | Saving and loading trained models           |
| PyAutoGUI    | Virtual mouse and keyboard interaction      |
| Streamlit    | Analytics dashboard                         |

---

## 📂 Project Structure

```text
GESTUREX_AI/
│
├── config/
│   └── settings.json
│
├── data/
│   └── gestures.csv
│
├── models/
│   └── gesture_model.joblib
│
├── outputs/
│   └── session_metrics.jsonl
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
├── docs/
│   └── images/
│
├── dashboard.py
├── run.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 💻 Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project

```bash
cd GESTUREX_AI
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Main Application

```bash
python run.py
```

Allow webcam access when prompted.

### 6. Run the Analytics Dashboard

Open another terminal:

```bash
streamlit run dashboard.py
```

---

## ⚙️ How to Use

1. Connect a working webcam.
2. Start the application using `python run.py`.
3. Show your hand in front of the webcam.
4. Wait for the hand landmarks to appear.
5. Select a mode using the keyboard controls.
6. Press `SPACE` to enable computer actions.
7. Perform the supported gestures and observe the interaction.

**Tip:** Use proper lighting and keep your hand visible inside the camera frame for better tracking.

---

## 🚀 Future Enhancements

The project can be extended with:

- Advanced two-hand gesture interactions.
- Improved drag-and-drop functionality.
- Virtual scrolling.
- Volume and brightness control.
- Advanced colour selection and drawing controls.
- LSTM-based dynamic gesture recognition.
- 3D object rotation and manipulation.
- Enhanced real-time analytics dashboard.
- Custom gesture datasets and model improvements.

---

## 🎯 Project Objectives

- Explore real-time computer vision applications.
- Build touch-free human-computer interaction.
- Understand hand landmark detection.
- Apply machine learning to gesture classification.
- Develop practical virtual interaction tools.

---

## 👩‍💻 Author

**Garima Jangra**

GitHub: [garimajangra017](https://github.com/garimajangra017)

---

## ⭐ Support

If you find this project interesting, consider giving it a star on GitHub!

\<p align="center">
&#x20; \<strong>GESTUREX AI\</strong>\<br>
&#x20; \<em>Gesture. Interact. Innovate.\</em>
\</p>
