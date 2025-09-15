import cv2
from deepface import DeepFace
import time
import webbrowser
import random

# ---------------------------
# Map emotions to your YouTube songs
# ---------------------------
playlist_map = {
    "happy": [
        "https://www.youtube.com/watch?v=9LtJYw1eY30",  # Kammariya
        "https://www.youtube.com/watch?v=fXRvluHnjxE",  # mast magan
        "https://www.youtube.com/watch?v=BcSejVIxB0E",  # Ishq Hai
        "https://www.youtube.com/watch?v=QU9c0053UAU",  # Seven
        "https://www.youtube.com/watch?v=ffblEHYnH54",  # Thanuvu Mosina Pranamaa
        "https://www.youtube.com/watch?v=5idNBcKDtvA",  # O Rangrez
        "https://www.youtube.com/watch?v=pOmPTwA3fsU",  # entha chithram
        "https://www.youtube.com/watch?v=EvMS73TWIQA",  # urugi urugi
        "https://www.youtube.com/watch?v=D1G_jrSSEe4",  # mahiye jinna
        "https://www.youtube.com/watch?v=tf1HWVQqCtM&list=PLXoJPOTZFJcYUQEel7NU-Xkz5NlNTEZP0",   # Ee Veduka
        "https://www.youtube.com/watch?v=SK7yB7EtMkk",  # avunanavaa
    ],
    "sad": [
        "https://www.youtube.com/watch?v=AB-I3vsUk6g",  # Abhi Na Jao Chhod Kar
        "https://www.youtube.com/watch?v=9JDSGhhiOwI",  # Tere Bina
        "https://www.youtube.com/watch?v=lBvbNxiVmZA",  # Raanjhan
        "https://www.youtube.com/watch?v=Ye-2nI3ZnVc",  # Dharkast 
        "https://www.youtube.com/watch?v=EZP9T__5vHQ",  # oh pilla
        "https://www.youtube.com/watch?v=0IIJxkDtkHY&list=RDGMEM916WJxafRUGgOvd6dVJkeQ&start_radio=1&rv=3pGAEyVtlwM",  # husn
        "https://www.youtube.com/watch?v=wmUJwQNGK3k&list=RDGMEM916WJxafRUGgOvd6dVJkeQ&index=3",  # jo tum mere ho
        "https://www.youtube.com/watch?v=HPR-VwzbDRg",  # in the stars
        "https://www.youtube.com/watch?v=jHNNMj5bNQw",  # kabira
        "https://www.youtube.com/watch?v=sK7riqg2mr4",  # agar tum sath ho
        "https://www.youtube.com/watch?v=3lDJZr6kbsg",  # apna banale piya
        "https://www.youtube.com/watch?v=EatzcaVJRMs",  # tera yaroo mai
 
    ],
    "neutral": [
        "https://www.youtube.com/watch?v=ZlOZktsODpA",  # Like My Father
        "https://www.youtube.com/watch?v=5idNBcKDtvA",  # O Rangrez
        "https://www.youtube.com/watch?v=QU9c0053UAU",  # Seven
        "https://www.youtube.com/watch?v=C7BWyO5PdLk",  # Naino Ne Baandhi
        "https://www.youtube.com/watch?v=e-ORhEE9VVg",  # blankspace
        "https://www.youtube.com/watch?v=-BjZmE2gtdo",  # lover
        "https://www.youtube.com/watch?v=JLJcHbYSlB8",  # cruel summer
        "https://www.youtube.com/watch?v=nn_0zPAfyo8",  # august
        "https://www.youtube.com/watch?v=GCWl50HQZIM",  # like my father
        "https://www.youtube.com/watch?v=Etkd-07gnxM",  # oh mahi
    ],
    "surprise": [
        "https://www.youtube.com/watch?v=Q8l9hAsMHAo",  # vaara re
        "https://www.youtube.com/watch?v=QU9c0053UAU",  # Seven
        "https://www.youtube.com/watch?v=BcSejVIxB0E",  # Ishq Hai
        "https://www.youtube.com/watch?v=fSS_R91Nimw",  # Iktara
        "https://www.youtube.com/watch?v=nJZcbidTutE",  # Sooraj Dooba Hain
        "https://www.youtube.com/watch?v=yr7JFNsz5dU",  # choogada tara
        "https://www.youtube.com/watch?v=8xg3vE8Ie_E",  # love story
        "https://www.youtube.com/watch?v=QPxvSJimDjw",  # nene kani nenai undaga
        "https://www.youtube.com/watch?v=m-RiOAOfCGs",  # madhuvarame
        "https://www.youtube.com/shorts/w2TqeWkf_z4",   # jhumka bareli wala

    ],
    "angry": [
        "https://www.youtube.com/watch?v=QU9c0053UAU",  # Seven
        "https://www.youtube.com/watch?v=NXzJxY3m684",  # million to one
        "https://www.youtube.com/watch?v=jvU4xWsN7-A",  # labour
        "https://www.youtube.com/watch?v=qSBXNJmdif8",  # unknown language song 
        "https://www.youtube.com/watch?v=B3eXuaEJty8",  # idhera idhera
        "https://www.youtube.com/watch?v=kTlv5_Bs8aw",  # bts mic drop
        "https://www.youtube.com/watch?v=gwMa6gpoE9I",  # bts on
        "https://www.youtube.com/watch?v=aqW4xXUgmno",  # bts run
        "https://www.youtube.com/watch?v=zlTIextYnyQ",  # kai rover
        "https://www.youtube.com/watch?v=XD00TJ-6WSw",  # like jennie
    ]
}

# ---------------------------
# Play YouTube video based on emotion
# ---------------------------
def play_songs_for_emotion(emotion):
    if emotion not in playlist_map:
        emotion = "neutral"
    video_url = random.choice(playlist_map[emotion])
    webbrowser.open(video_url)
    print(f"Playing {emotion} video: {video_url}")

# ---------------------------
# Main loop
# ---------------------------
print("Starting smart emotion-based YouTube player...")
last_emotion = None
cap = cv2.VideoCapture(0)

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame from webcam.")
            continue

        try:
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            current_emotion = result[0]['dominant_emotion']
        except Exception as e:
            print("Error detecting emotion:", e)
            continue

        if current_emotion and current_emotion != last_emotion:
            play_songs_for_emotion(current_emotion)
            last_emotion = current_emotion

        time.sleep(240)  # check every 4 minutes

finally:
    cap.release()
