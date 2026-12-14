# Real-Time Steel Surface Defect Detection

Real-time steel surface defect detection for AI quality inspection. A YOLOv8 model trained on the NEU-DET steel dataset checks each camera frame and shows **PASS** or **FAIL - defect found** live.

![Live demo](assets/demo.gif)

## What it does

- Trains a YOLOv8 model on 6 types of steel surface defects
- Runs live inspection with a laptop webcam or a phone camera (DroidCam)
- Draws a box around each defect with its class and confidence
- Shows a clear PASS / FAIL result on screen

## Defect classes

crazing, inclusion, patches, pitted surface, rolled-in scale, scratches

## Project files

| File | What it does |
| --- | --- |
| `convert.py` | Converts the NEU-DET XML labels into YOLO format and writes `data.yaml` |
| `train.py` | Trains YOLOv8n for 50 epochs and prints the mAP50 score |
| `demo.py` | Runs live PASS / FAIL inspection with a camera |

## Setup

```bash
pip install ultralytics opencv-python
```

## Dataset

Download the NEU-DET steel surface defect dataset and put the `NEU-DET` folder inside this project folder.

## How to run

1. Convert the labels:
   ```bash
   python convert.py
   ```
2. Train the model:
   ```bash
   python train.py
   ```
   The trained model is saved at `runs/detect/train/weights/best.pt`.
3. Start the live demo:
   ```bash
   python demo.py
   ```
   Press **q** to close the window.

## Using a phone camera (DroidCam)

1. Install DroidCam on your phone and the DroidCam client on your laptop.
2. Connect them and keep the client open.
3. In `demo.py`, change the camera line to:
   ```python
   cap = cv2.VideoCapture(1, cv2.CAP_MSMF)
   ```
   If you see your laptop webcam instead, try another number (0, 1, 2).

## Tech stack

Python, YOLOv8 (Ultralytics), OpenCV, NEU-DET dataset
