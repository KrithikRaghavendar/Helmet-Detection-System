# 🪖 AI Helmet Detection System

Real-time helmet detection system using YOLOv8, OpenCV, and Streamlit.

## Features
- Detects helmet and no-helmet riders
- Real-time webcam detection
- Custom trained YOLOv8 model
- Streamlit web app interface

## Tech Stack
- Python
- YOLOv8
- OpenCV
- Streamlit
- Ultralytics

## Installation

```bash
pip install -r requirements.txt
```

## Run the App

```bash
python -m streamlit run streamlit_app.py
```

## Model Training

```bash
python -m ultralytics.cfg.__init__ detect train data=dataset.yaml model=yolov8n.pt epochs=25 imgsz=320
```

## Results
- mAP50: 99.5%
- Real-time webcam detection working successfully

## Author
Krithik Raghavendar M