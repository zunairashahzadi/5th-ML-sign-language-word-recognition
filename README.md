# 🤟 Sign Language Words Recognition System

A real-time **Sign Language Words Recognition System** built with **Python**, **OpenCV**, **MediaPipe**, and **Tkinter** that recognizes hand signs into words, builds sentences, and speaks them aloud offline. Designed to support deaf and speech-impaired individuals, this project is a practical effort toward bridging communication barriers in Pakistan.

---

## ✨ 𝐊𝐞𝐲 𝐅𝐞𝐚𝐭𝐮𝐫𝐞𝐬

* **Real-Time Hand Tracking:** Detects hand landmarks live using **OpenCV** and **MediaPipe**.
* **32-Word Recognition:** Maps detected hand gestures and finger states to words.
* **Sentence Builder & History:** Combines recognized words into full sentences and keeps recent history.
* **Offline Text-to-Speech:** Speaks recognized words or full sentences aloud without needing internet.
* **Desktop GUI:** Built with **Tkinter** and **Pillow (`PIL`)** for live camera display and controls.

---

## 📊 𝐆𝐞𝐬𝐭𝐮𝐫𝐞 𝐑𝐞𝐟𝐞𝐫𝐞𝐧𝐜𝐞 𝐂𝐡𝐚𝐫𝐭𝐬

Visual gesture charts included in the `assets/` folder:

![Gesture Chart 1](assets/01.jpeg)
![Gesture Chart 2](assets/02.jpeg)
![Gesture Chart 3](assets/03.jpeg)

---

## 🛠️ 𝐓𝐞𝐜𝐡𝐧𝐨𝐥𝐨𝐠𝐢𝐞𝐬 𝐔𝐬𝐞𝐝

| Technology | Role in Project |
| :--- | :--- |
| **Python** | Core programming language |
| **OpenCV (`cv2`)** | Live webcam video capture and frame processing |
| **MediaPipe (`mediapipe`)** | Hand landmark detection and gesture tracking |
| **Tkinter & Pillow** | Graphical User Interface (GUI) and image display |
| **Speech Synthesis (`pyttsx3` / Windows Speech)** | Offline text-to-speech playback |

---

## 📁 𝐏𝐫𝐨𝐣𝐞𝐜𝐭 𝐒𝐭𝐫𝐮𝐜𝐭𝐮𝐫𝐞

```text
5th-ML-sign-language-word-recognition/
├── assets/
│   ├── 01.jpeg
│   ├── 02.jpeg
│   └── 03.jpeg
├── sign lan project/
│   ├── live.py
│   ├── train.py
│   ├── words.txt
│   ├── sign_words_model.h5
│   └── hand_landmarker.task
├── sign_lang_trans/
│   ├── realtime_sign_language.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── pridict.py
│   ├── sign_language_model.h5
│   └── label_encoder.pkl
├── .gitignore
└── README.md

## ⚙️ 𝐈𝐧𝐬𝐭𝐚𝐥𝐥𝐚𝐭𝐢𝐨𝐧

### 𝐒𝐭𝐞𝐩 𝟏: 𝐂𝐥𝐨𝐧𝐞 𝐭𝐡𝐞 𝐑𝐞𝐩𝐨𝐬𝐢𝐭𝐨𝐫𝐲
git clone [https://github.com/zunairashahzadi/5th-ML-sign-language-word-recognition.git](https://github.com/zunairashahzadi/5th-ML-sign-language-word-recognition.git)
cd 5th-ML-sign-language-word-recognition

### 𝐒𝐭𝐞𝐩 𝟐: 𝐈𝐧𝐬𝐭𝐚𝐥𝐥 𝐃𝐞𝐩𝐞𝐧𝐝𝐞𝐧𝐜𝐢𝐞𝐬
pip install opencv-python mediapipe pillow pyttsx3 numpy

---

## ▶️ 𝐇𝐨𝐰 𝐓𝐨 𝐑𝐮𝐧

* **Open Project:** Open the repository folder in **VS Code** (or your preferred code editor).
* **Activate Environment:** Activate your Python virtual environment if applicable.
* **Run Script:** Navigate to the project folder (such as `sign lan project/`) and run:
  python live.py
* **Use Application:** Allow camera access, show hand gestures in front of the webcam, form sentences, and use the speak option to hear the output.

---

## 🧠 𝐇𝐨𝐰 𝐈𝐭 𝐖𝐨𝐫𝐤𝐬

* **Video Capture:** **OpenCV** captures live frames from the webcam.
* **Landmark Detection:** **MediaPipe** extracts hand landmarks from each frame.
* **Gesture & Word Mapping:** Extracted hand/finger features are classified and mapped to target words.
* **Sentence & Voice Output:** Recognized words are assembled into sentences, logged in history, and spoken aloud via offline text-to-speech.

---

## 🎓 𝐀𝐜𝐚𝐝𝐞𝐦𝐢𝐜 𝐂𝐨𝐧𝐭𝐞𝐱𝐭

* **Project Type:** **3-Member Group Project**
* **Semester:** **5th Semester**
* **Degree Program:** BS Computer Science
* **University:** University of Narowal, Pakistan

---

## 🚀 𝐅𝐮𝐭𝐮𝐫𝐞 𝐈𝐦𝐩𝐫𝐨𝐯𝐞𝐦𝐞𝐧𝐭𝐬

* **Larger Vocabulary:** Expand beyond the current set of words and gestures.
* **Better Environment Handling:** Improve robustness across varying lighting conditions and camera angles.
* **Broader Sign Support:** Explore additional sign language gestures and deeper ML/DL improvements.

---

## 👩‍💻 𝐀𝐮𝐭𝐡𝐨𝐫 & 𝐓𝐞𝐚𝐦

* **Group Project:** **3 Members** (5th Semester BSCS)
* **Maintainer / Author:** **Zunaira Shahzadi**
* **GitHub:** [zunairashahzadi](https://github.com/zunairashahzadi)
