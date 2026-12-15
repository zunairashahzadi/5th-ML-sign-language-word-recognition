import cv2
import mediapipe as mp
import tkinter as tk
from PIL import Image, ImageTk
import pyttsx3
import threading
import math
import subprocess
from datetime import datetime

# ---------- SPEAK - FIXED / FULL SENTENCE / FAST / WINDOWS SAPI ----------
def _speak_powershell(text):
    try:
        # Single quote se bachne ke liye
        safe_text = text.replace("'", "")
        # Rate = 2 matlab tez bolega, 0 matlab normal
        cmd = f"Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.Rate=2; $s.Speak('{safe_text}'); $s.Dispose()"
        subprocess.run(["powershell", "-NoProfile", "-Command", cmd], creationflags=subprocess.CREATE_NO_WINDOW)
    except Exception as ex:
        print("Speak Error:", ex)

def speak(text):
    if not text or text.strip() == "" or text == "---":
        return
    print("SPEAKING:", text)
    # Alag thread me taake camera na ruke, aur turant bole
    threading.Thread(target=_speak_powershell, args=(text,), daemon=True).start()

# ---------- SIGNS LIST - 32 WORDS ----------
# [Thumb, Index, Middle, Ring, Pinky]
SIGNS = {
    (1,1,1,1,1): "HELLO",
    (1,1,1,1,0): "HOW",
    (1,1,0,1,1): "WAS",
    (1,1,0,0,1): "DAY",
    (1,0,1,1,1): "MAY",
    (1,1,1,0,1): "ARE",
    (1,0,0,0,1): "IS",
    (1,0,0,1,1): "ME",
    (1,0,1,0,0): "AM",
    (1,0,1,1,0): "SORRY",
    (0,0,1,0,0): "HELP",
    (1,1,0,0,0): "I",
    (0,0,0,1,0): "WHAT",
    (1,0,0,0,0): "NAME",
    (0,0,0,1,1): "NO",
    (0,1,0,1,0): "BE",
    (0,1,0,1,1): "YOUR",
    (0,1,1,0,1): "HAPPY",
    (0,1,1,1,0): "YES",
    (0,0,0,0,1): "OK",
    (0,1,0,0,1): "PLEASE",
    (0,0,1,1,0): "FORGIVE",
    (0,1,1,0,0): "YOU",
    (0,0,0,0,0): "STOP",
    (0,0,1,0,1): "GOOD",
    (0,0,1,1,1): "MORNING",
    (0,1,0,0,0): "TODAY",
    (0,1,1,1,1): "WANT",
    (1,0,0,1,0): "WATER",
    (1,0,1,0,1): "EAT",
    (1,1,0,1,0): "GO",
    (1,1,1,0,0): "COME",
}

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.75, min_tracking_confidence=0.75)

def get_fingers(lm, handedness):
    pts = lm.landmark
    def angle(a, b, c):
        v1 = (pts[a].x - pts[b].x, pts[a].y - pts[b].y)
        v2 = (pts[c].x - pts[b].x, pts[c].y - pts[b].y)
        dot = v1[0]*v2[0] + v1[1]*v2[1]
        m1 = math.sqrt(v1[0]**2 + v1[1]**2) + 0.00001
        m2 = math.sqrt(v2[0]**2 + v2[1]**2) + 0.00001
        cos_a = max(-1, min(1, dot/(m1*m2)))
        return math.degrees(math.acos(cos_a))
    f = []
    thumb_angle = angle(0, 2, 4)
    f.append(1 if thumb_angle > 130 else 0)
    for mcp, pip, tip in [(5,6,8),(9,10,12),(13,14,16),(17,18,20)]:
        a = angle(mcp, pip, tip)
        f.append(1 if a > 150 else 0)
    return tuple(f)

def predict_from_frame(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    res = hands.process(rgb)
    if not res.multi_hand_landmarks:
        return None, 0, (0,0,0,0,0)
    hand_lm = res.multi_hand_landmarks[0]
    handed = res.multi_handedness[0].classification[0].label
    f = get_fingers(hand_lm, handed)
    print("Detected Points:", f)
    if f in SIGNS:
        return SIGNS[f], 96, f
    return None, 0, f

STATE = "SHOW_SIGNS"
snapshot_word = "---"
snapshot_conf = 0
snapshot_pts = (0,0,0,0,0)
sentence_words = []
history = []
cap = cv2.VideoCapture(0)

root = tk.Tk()
root.title("SIGN LANGUAGE WORDS RECOGNITION SYSTEM - FYP 2026")
root.geometry("1250x750")
root.configure(bg="#0A1628")
root.resizable(False, False)

left_frame = tk.Frame(root, bg="#0A1628", width=620, height=700)
left_frame.place(x=10, y=10)
tk.Label(left_frame, text="LIVE CAMERA FEED", bg="#1A2A3A", fg="white", font=("Arial", 9, "bold"), padx=10, pady=5).place(x=15, y=10)
video_label = tk.Label(left_frame, bg="black", width=600, height=620)
video_label.place(x=10, y=45)
instruction_label = tk.Label(left_frame, text="✋ SHOW SIGNS", bg="#2ECC71", fg="black", font=("Arial", 16, "bold"), width=38, pady=8)
instruction_label.place(x=10, y=670)

right_frame = tk.Frame(root, bg="#0A1628", width=600, height=700)
right_frame.place(x=640, y=10)
tk.Label(right_frame, text="SIGN LANGUAGE WORDS RECOGNITION SYSTEM", bg="#0A1628", fg="#2ECC71", font=("Arial", 13, "bold")).place(x=10, y=10)
tk.Label(right_frame, text="FYP 2026 | EXHIBITION DEMO", bg="#0A1628", fg="#AAAAAA", font=("Arial", 9)).place(x=10, y=35)

pred_frame = tk.Frame(right_frame, bg="#13233A", width=580, height=170, highlightthickness=1, highlightbackground="#2A3F5A")
pred_frame.place(x=10, y=65)
tk.Label(pred_frame, text="PREDICTED WORD", bg="#13233A", fg="white", font=("Arial", 9, "bold")).place(x=15, y=10)
word_label = tk.Label(pred_frame, text="---", bg="#13233A", fg="white", font=("Arial", 42, "bold"))
word_label.place(x=15, y=35)

code_frame = tk.Frame(pred_frame, bg="#1A2E4A", width=170, height=120, highlightthickness=1, highlightbackground="#2ECC71")
code_frame.place(x=395, y=20)
tk.Label(code_frame, text="FINGER CODE", bg="#1A2E4A", fg="#AAAAAA", font=("Arial", 8, "bold")).place(x=10, y=8)
code_label = tk.Label(code_frame, text="[0,0,0,0,0]", bg="#1A2E4A", fg="#2ECC71", font=("Arial", 14, "bold"))
code_label.place(x=10, y=30)
tk.Label(code_frame, text="Thumb Index Middle", bg="#1A2E4A", fg="#AAAAAA", font=("Arial", 7)).place(x=10, y=60)
tk.Label(code_frame, text="Ring Pinky", bg="#1A2E4A", fg="#AAAAAA", font=("Arial", 7)).place(x=10, y=75)

sent_frame = tk.Frame(right_frame, bg="#13233A", width=580, height=150, highlightthickness=1, highlightbackground="#2A3F5A")
sent_frame.place(x=10, y=245)
tk.Label(sent_frame, text="SENTENCE BUILDER", bg="#13233A", fg="white", font=("Arial", 9, "bold")).place(x=15, y=10)
words_display = tk.Label(sent_frame, text="Show a sign to start...", bg="#1A2E4A", fg="white", font=("Arial", 10), wraplength=540, justify="left", padx=10, pady=10, width=55, height=2, anchor="w")
words_display.place(x=15, y=35)
sent_label = tk.Label(sent_frame, text='Current Sentence: ""', bg="#13233A", fg="#AAAAAA", font=("Arial", 9), wraplength=540, justify="left")
sent_label.place(x=15, y=110)

hist_frame = tk.Frame(right_frame, bg="#13233A", width=580, height=90, highlightthickness=1, highlightbackground="#2A3F5A")
hist_frame.place(x=10, y=405)
tk.Label(hist_frame, text="RECENT HISTORY", bg="#13233A", fg="white", font=("Arial", 9, "bold")).place(x=15, y=10)
hist_text = tk.Text(hist_frame, bg="#13233A", fg="#AAAAAA", font=("Arial", 9), width=62, height=2, wrap="word", relief="flat", highlightthickness=0)
hist_text.place(x=15, y=35)
hist_scroll = tk.Scrollbar(hist_frame, orient="vertical", command=hist_text.yview)
hist_scroll.place(x=560, y=35, height=45)
hist_text.config(yscrollcommand=hist_scroll.set)
hist_text.insert("1.0", "No history yet")
hist_text.config(state="disabled")

status_label = tk.Label(right_frame, text="Status: Ready - Show Signs", bg="#0A1628", fg="#2ECC71", font=("Arial", 9, "bold"))
status_label.place(x=10, y=500)

ctrl_frame = tk.Frame(right_frame, bg="#13233A", width=580, height=140, highlightthickness=1, highlightbackground="#2A3F5A")
ctrl_frame.place(x=10, y=525)
tk.Label(ctrl_frame, text="CONTROLS & KEYBOARD SHORTCUTS", bg="#13233A", fg="white", font=("Arial", 9, "bold")).place(x=15, y=10)

def update_ui():
    words_display.config(text="  ".join(sentence_words) if sentence_words else "Show a sign to start...")
    sent_label.config(text=f'Current Sentence: "{" ".join(sentence_words)}"')
    hist_text.config(state="normal")
    hist_text.delete("1.0", "end")
    if history:
        for h in history:
            hist_text.insert("end", h + "\n")
        hist_text.see("end")
    else:
        hist_text.insert("1.0", "No history yet")
    hist_text.config(state="disabled")
    code_label.config(text=f"[{','.join(map(str, snapshot_pts))}]")

def set_state(s):
    global STATE
    STATE = s
    if STATE == "SHOW_SIGNS":
        instruction_label.config(text="✋ SHOW SIGNS", bg="#2ECC71", fg="black")
        status_label.config(text="Status: Show Signs - Then press SNAPSHOT", fg="#2ECC71")
    elif STATE == "REMOVE_HAND":
        instruction_label.config(text="👋 REMOVE HAND - Lower Your Hand", bg="#FFAA00", fg="black")
        status_label.config(text="Status: Remove Hand...", fg="#FFAA00")
    elif STATE == "RESULT":
        instruction_label.config(text="✅ WORD FOUND!", bg="#2ECC71", fg="black")
        status_label.config(text="Status: Word Predicted!", fg="#2ECC71")

def do_snapshot():
    global snapshot_word, snapshot_conf, snapshot_pts
    ret, frame = cap.read()
    if not ret: return
    frame = cv2.flip(frame, 1)
    path = f"snapshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    cv2.imwrite(path, frame)
    status_label.config(text=f"Snapshot Saved: {path}", fg="white")
    word, conf, pts = predict_from_frame(frame)
    snapshot_pts = pts
    update_ui()
    if word is None:
        word_label.config(text="---")
        set_state("SHOW_SIGNS")
        status_label.config(text=f"Status: No Match - Points: {pts} - Try Again", fg="#FF4444")
        root.focus_set()
        return
    snapshot_word = word
    snapshot_conf = conf
    set_state("REMOVE_HAND")
    root.after(1500, check_hand_removed)
    root.focus_set()

def check_hand_removed():
    ret, frame = cap.read()
    if not ret: return
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    res = hands.process(rgb)
    if res.multi_hand_landmarks:
        status_label.config(text="Status: Hand Still There - Please Lower It...", fg="#FFAA00")
        root.after(1000, check_hand_removed)
        return
    word_label.config(text=snapshot_word)
    update_ui()
    set_state("RESULT")
    root.after(3000, lambda: set_state("SHOW_SIGNS"))

def do_add():
    if snapshot_word != "---" and snapshot_word != "":
        sentence_words.append(snapshot_word)
        update_ui()
        status_label.config(text=f"Added: {snapshot_word}", fg="#2ECC71")
    root.focus_set()

def do_speak():
    txt = " ".join(sentence_words)
    if txt.strip() == "":
        txt = snapshot_word if snapshot_word != "---" else "Please show a sign"
    status_label.config(text=f"Speaking: {txt}", fg="#2ECC71")
    print("SPEAKING:", txt)
    speak(txt)
    root.focus_set()

def do_clear_predicted_only():
    global snapshot_word, snapshot_conf
    snapshot_word = "---"
    snapshot_conf = 0
    word_label.config(text="---")
    status_label.config(text="Predicted Word Cleared! Sentence is same", fg="white")
    root.focus_set()

def do_clear():
    global snapshot_word, snapshot_conf
    if sentence_words:
        full_sentence = " ".join(sentence_words)
        history.append(f"{full_sentence} ({datetime.now().strftime('%H:%M:%S')})")
    elif snapshot_word != "---" and snapshot_word != "":
        history.append(f"{snapshot_word} ({datetime.now().strftime('%H:%M:%S')})")
    sentence_words.clear()
    snapshot_word = "---"
    snapshot_conf = 0
    word_label.config(text="---")
    update_ui()
    status_label.config(text="Cleared! Sentence moved to History", fg="white")
    root.focus_set()

def do_quit():
    cap.release()
    root.destroy()

def scroll_history_up(e=None):
    hist_text.yview_scroll(-1, "units")
    return "break"

def scroll_history_down(e=None):
    hist_text.yview_scroll(1, "units")
    return "break"

btn_style = {"font": ("Arial", 9, "bold"), "fg": "white", "padx": 8, "pady": 6, "cursor": "hand2", "relief": "flat"}
# --- SIRF YEHI CHANGE HAI - A = ADD, S = SPEAK ---
tk.Button(ctrl_frame, text="📸  P : SNAPSHOT", bg="#2A3F5A", command=do_snapshot, **btn_style).place(x=15, y=40, width=170)
tk.Button(ctrl_frame, text="+  A : ADD WORD", bg="#2A3F5A", command=do_add, **btn_style).place(x=200, y=40, width=170)
tk.Button(ctrl_frame, text="🔊  S : SPEAK", bg="#2A3F5A", command=do_speak, **btn_style).place(x=385, y=40, width=170)
tk.Button(ctrl_frame, text="🗑  C : CLEAR", bg="#2A3F5A", command=do_clear, **btn_style).place(x=15, y=85, width=170)
tk.Button(ctrl_frame, text="✖  X : CLEAR PRED.", bg="#2A3F5A", command=do_clear_predicted_only, **btn_style).place(x=200, y=85, width=170)
tk.Button(ctrl_frame, text="🚪  Q : QUIT", bg="#E74C3C", command=do_quit, **btn_style).place(x=385, y=85, width=170)

def on_key(e):
    k = e.char.lower() if e.char else ""
    if k == 'p': do_snapshot()
    elif k == 'a': do_add()
    elif k == 's': do_speak()
    elif k == 'c': do_clear()
    elif k == 'x': do_clear_predicted_only()
    elif k == 'q': do_quit()
root.bind_all("<Key>", on_key)
root.bind_all("<Up>", scroll_history_up)
root.bind_all("<Down>", scroll_history_down)
root.bind_all("<MouseWheel>", lambda e: hist_text.yview_scroll(-1 if e.delta > 0 else 1, "units"))

def update_frame():
    ret, frame = cap.read()
    if not ret:
        root.after(10, update_frame)
        return
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    res = hands.process(rgb)
    if res.multi_hand_landmarks:
        for hand_lm in res.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_lm, mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(color=(0,255,150), thickness=2, circle_radius=3),
                mp_draw.DrawingSpec(color=(0,255,255), thickness=2))
    if STATE == "SHOW_SIGNS":
        cv2.rectangle(frame, (int(w*0.25), int(h*0.15)), (int(w*0.75), int(h*0.85)), (0,255,100), 4)
        cv2.putText(frame, "SHOW SIGNS HERE", (int(w*0.32), int(h*0.12)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,100), 2)
    elif STATE == "REMOVE_HAND":
        cv2.putText(frame, "REMOVE HAND", (int(w*0.32), int(h*0.5)), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,165,255), 3)
    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    img = img.resize((600, 620))
    imgtk = ImageTk.PhotoImage(image=img)
    video_label.imgtk = imgtk
    video_label.configure(image=imgtk)
    root.after(10, update_frame)

set_state("SHOW_SIGNS")
update_frame()
root.mainloop()
cap.release()
cv2.destroyAllWindows()