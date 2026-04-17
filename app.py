import streamlit as st
import cv2
import numpy as np
from detect import detect_objects

st.set_page_config(layout="wide")
st.title("🚀 YOLO Object Detection System")

option=st.radio("Select Mode",["Image","Webcam"])

# ---------- IMAGE ----------
if option=="Image":
    uploaded_file=st.file_uploader("Upload Image",type=["jpg","png","jpeg"])

    if uploaded_file is not None:
        file_bytes=np.asarray(bytearray(uploaded_file.read()),dtype=np.uint8)
        image=cv2.imdecode(file_bytes,1)

        result=detect_objects(image)

        st.image(result,channels="BGR")

# ---------- WEBCAM ----------
elif option=="Webcam":
    run=st.button("Start Webcam")
    stop=st.button("Stop Webcam")

    stframe=st.empty()

    if run:
        cap=cv2.VideoCapture(0)

        while cap.isOpened():
            ret,frame=cap.read()
            if not ret:
                break

            # 🔥 SPEED OPTIMIZATION
            frame=cv2.resize(frame,(640,480))

            result=detect_objects(frame)

            stframe.image(result,channels="BGR")

            if stop:
                break

        cap.release()