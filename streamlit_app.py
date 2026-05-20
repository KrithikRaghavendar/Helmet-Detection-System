import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile

model = YOLO("runs/detect/train/weights/best.pt")

st.title("🪖 Helmet Detection System")

# Upload image
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(uploaded_file.read())

    results = model(temp_file.name)

    res_plotted = results[0].plot()

    st.image(res_plotted, caption="Detection Result", use_container_width=True)

# Webcam section
st.subheader("Live Webcam Detection")

run = st.checkbox("Start Webcam")

FRAME_WINDOW = st.image([])

camera = cv2.VideoCapture(0)

while run:
    success, frame = camera.read()

    if not success:
        st.write("Camera not detected")
        break

    results = model(frame)

    annotated_frame = results[0].plot()

    FRAME_WINDOW.image(annotated_frame, channels="BGR")

camera.release()