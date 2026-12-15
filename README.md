# 🤟 𝐒𝐈𝐆𝐍 𝐋𝐀𝐍𝐆𝐔𝐀𝐆𝐄 𝐖𝐎𝐑𝐃𝐒 𝐑𝐄𝐂𝐎𝐆𝐍𝐈𝐓𝐈𝐎𝐍 𝐒𝐘𝐒𝐓𝐄𝐌

### 𝐁𝐫𝐢𝐝𝐠𝐢𝐧𝐠 𝐭𝐡𝐞 𝐂𝐨𝐦𝐦𝐮𝐧𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐆𝐚𝐩 𝐯𝐢𝐚 𝐂𝐨𝐦𝐩𝐮𝐭𝐞𝐫 𝐕𝐢𝐬𝐢𝐨𝐧

A real-time **Sign Language Words Recognition System** developed using **Python, OpenCV, MediaPipe, and Tkinter**. This project recognizes hand gestures as words, builds sentences, and converts recognized text into speech using offline text-to-speech.

It is designed to support deaf and speech-impaired individuals by making everyday communication easier and helping bridge communication barriers in Pakistan.

---

## ✨ 𝐊𝐄𝐘 𝐅𝐄𝐀𝐓𝐔𝐑𝐄𝐒

- **Real-Time Hand Tracking:** Detects hand landmarks through a live webcam using OpenCV and MediaPipe.
- **32-Word Recognition:** Recognizes 32 different words through predefined hand gestures and finger states.
- **Sentence Builder:** Combines recognized words to create sentences.
- **Recognition History:** Maintains a history of recently recognized words.
- **Offline Text-to-Speech:** Converts recognized words and sentences into speech without requiring an internet connection.
- **Desktop GUI:** Provides an interactive graphical interface using Tkinter and Pillow.
- **Live Webcam Display:** Shows real-time camera input and hand gesture recognition.

---

## ⚙️ 𝐈𝐍𝐒𝐓𝐀𝐋𝐋𝐀𝐓𝐈𝐎𝐍 𝐆𝐔𝐈𝐃𝐄

### 𝐒𝐭𝐞𝐩 𝟏: 𝐂𝐥𝐨𝐧𝐞 𝐓𝐡𝐞 𝐑𝐞𝐩𝐨𝐬𝐢𝐭𝐨𝐫𝐲

Download the project from GitHub:

```bash
git clone https://github.com/zunairashahzadi/5th-ML-sign-language-word-recognition.git
```

Navigate to the project directory:

```bash
cd 5th-ML-sign-language-word-recognition
```

### 𝐒𝐭𝐞𝐩 𝟐: 𝐈𝐧𝐬𝐭𝐚𝐥𝐥 𝐑𝐞𝐪𝐮𝐢𝐫𝐞𝐝 𝐋𝐢𝐛𝐫𝐚𝐫𝐢𝐞𝐬

```bash
pip install opencv-python mediapipe pillow pyttsx3 numpy
```

---

## ▶️ 𝐇𝐎𝐖 𝐓𝐎 𝐑𝐔𝐍 𝐓𝐇𝐄 𝐏𝐑𝐎𝐉𝐄𝐂𝐓

### 𝐒𝐭𝐞𝐩 𝟏: 𝐎𝐩𝐞𝐧 𝐏𝐫𝐨𝐣𝐞𝐜𝐭

Open the downloaded project folder in Visual Studio Code (VS Code).

### 𝐒𝐭𝐞𝐩 𝟐: 𝐍𝐚𝐯𝐢𝐠𝐚𝐭𝐞 𝐓𝐨 𝐓𝐡𝐞 𝐀𝐩𝐩𝐥𝐢𝐜𝐚𝐭𝐢𝐨𝐧 𝐅𝐨𝐥𝐝𝐞𝐫

```bash
cd "sign lan project"
```

### 𝐒𝐭𝐞𝐩 𝟑: 𝐑𝐮𝐧 𝐓𝐡𝐞 𝐀𝐩𝐩𝐥𝐢𝐜𝐚𝐭𝐢𝐨𝐧

```bash
python live.py
```

### 𝐒𝐭𝐞𝐩 𝟒: 𝐒𝐭𝐚𝐫𝐭 𝐑𝐞𝐜𝐨𝐠𝐧𝐢𝐭𝐢𝐨𝐧

- Allow webcam access.
- Show your hand gestures in front of the camera.
- The system detects and recognizes gestures.
- Recognized words appear on the screen.
- Use the sentence builder to combine words.
- Use the speak option to hear the recognized text.

---

## 📊 𝐃𝐀𝐓𝐀𝐒𝐄𝐓 𝐂𝐑𝐄𝐀𝐓𝐈𝐎𝐍

- **Custom Dataset:** The dataset was created and prepared by our team for this project.
- **32 Word Classes:** Includes hand gestures representing 32 everyday words.
- **Gesture Collection:** Hand gesture samples were collected and organized for recognition.
- **Data Preparation:** The collected data was prepared for use in the sign language word recognition system.

Creating our own dataset provided practical experience in data collection, preparation, and machine learning.

---

## 📊 𝐆𝐄𝐒𝐓𝐔𝐑𝐄 𝐑𝐄𝐅𝐄𝐑𝐄𝐍𝐂𝐄 𝐂𝐇𝐀𝐑𝐓𝐒

The project includes visual gesture reference charts in the `assets/` folder. These charts help users understand the hand gestures associated with recognized words.

**Gesture Chart 1**

![Gesture Chart 1](assets/01.jpeg)

**Gesture Chart 2**

![Gesture Chart 2](assets/02.jpeg)

**Gesture Chart 3**

![Gesture Chart 3](assets/03.jpeg)

---

## 🛠️ 𝐓𝐄𝐂𝐇𝐍𝐎𝐋𝐎𝐆𝐈𝐄𝐒 𝐔𝐒𝐄𝐃

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV (cv2) | Live webcam capture and image processing |
| MediaPipe | Hand landmark detection and tracking |
| Tkinter | Graphical User Interface (GUI) |
| Pillow (PIL) | Image processing and display |
| NumPy | Numerical operations |
| pyttsx3 | Offline text-to-speech conversion |
| TensorFlow / Keras | Model support through H5 files |

---

## 📁 𝐏𝐑𝐎𝐉𝐄𝐂𝐓 𝐒𝐓𝐑𝐔𝐂𝐓𝐔𝐑𝐄

```text
5th-ML-sign-language-word-recognition/
│
├── assets/
│   ├── 01.jpeg
│   ├── 02.jpeg
│   └── 03.jpeg
│
├── sign lan project/
│   ├── live.py
│   ├── train.py
│   ├── words.txt
│   ├── sign_words_model.h5
│   └── hand_landmarker.task
│
├── sign_lang_trans/
│   ├── realtime_sign_language.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── pridict.py
│   ├── sign_language_model.h5
│   └── label_encoder.pkl
│
├── .gitignore
└── README.md
```

---

## 🧠 𝐇𝐎𝐖 𝐓𝐇𝐄 𝐒𝐘𝐒𝐓𝐄𝐌 𝐖𝐎𝐑𝐊𝐒

The system follows these main steps:

**1. Video Capture**

OpenCV captures live video frames from the webcam.

**2. Hand Landmark Detection**

MediaPipe detects and tracks hand landmarks from the captured frames.

**3. Gesture Recognition**

The system processes hand and finger information to identify the performed gesture.

**4. Word Mapping**

Recognized hand gestures are mapped to their corresponding words.

**5. Sentence Formation**

The recognized words are combined to create sentences.

**6. Voice Output**

The pyttsx3 library converts recognized words or complete sentences into speech offline.

---

## 🎓 𝐀𝐂𝐀𝐃𝐄𝐌𝐈𝐂 𝐈𝐍𝐅𝐎𝐑𝐌𝐀𝐓𝐈𝐎𝐍

| Category | Details |
|---|---|
| Project Title | Sign Language Words Recognition System |
| Project Type | Machine Learning Group Project |
| Semester | 5th Semester |
| Degree Program | BS Computer Science |
| University | University of Narowal, Pakistan |
| Team Size | 3 Members |

---

## 🚀 𝐅𝐔𝐓𝐔𝐑𝐄 𝐈𝐌𝐏𝐑𝐎𝐕𝐄𝐌𝐄𝐍𝐓𝐒

- **Larger Vocabulary:** Expand the recognition system beyond the current set of 32 words.
- **Improved Accuracy:** Improve recognition performance under different lighting conditions and camera angles.
- **More Sign Gestures:** Add more everyday sign language gestures.
- **Advanced ML/DL Models:** Explore advanced machine learning and deep learning techniques.
- **Sentence Improvement:** Improve sentence formation for more natural communication.
- **Mobile Application:** Develop a mobile version to make the system more accessible.

---

## 👩‍💻 𝐀𝐔𝐓𝐇𝐎𝐑 & 𝐓𝐄𝐀𝐌

**Maintainer / Author:** Zunaira Shahzadi

**Project:** 5th Semester Machine Learning Group Project

**GitHub Profile:** [@zunairashahzadi](https://github.com/zunairashahzadi)

**Repository:** [5th-ML-sign-language-word-recognition](https://github.com/zunairashahzadi/5th-ML-sign-language-word-recognition)

---

## 🤝 𝐂𝐎𝐍𝐓𝐑𝐈𝐁𝐔𝐓𝐈𝐎𝐍 & 𝐒𝐔𝐏𝐏𝐎𝐑𝐓

Contributions, suggestions, and feedback are welcome. This project is an academic effort to explore computer vision and machine learning for accessible communication.
