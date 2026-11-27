# ASL Recognition and Communication

A B.Tech minor project (2023–24) at Government Engineering College Barton Hill exploring accessible video communication using American Sign Language (ASL).

## Features

- Real-time hand tracking using OpenCV and MediaPipe.
- Gesture recognition using a TensorFlow/Keras MLP with 42 landmark coordinates.
- UDP video streaming and TCP text-to-speech prototypes.

The included dataset contains 1,018 samples across three classes. The modules are separate prototypes rather than a fully integrated ASL translator.

## Getting started

Install dependencies:

```bash
pip install -r requirements.txt
```

Run gesture recognition:

```bash
python src/run_model.py
```

To retrain, run `python src/train_model.py`. For local video streaming, start `python video_stream/server.py` followed by `python video_stream/client.py`.

The scripts require updated dataset/model paths and compatible legacy MediaPipe and Keras versions.

## Documentation

[Project report](docs/Mins_Project_report.pdf) | [Presentation](docs/Minor_project_ppt.pdf)

## Contributors

Govind U, Rahul S Kumar, S. Neha and Akshay R S.

Project supervisor: Dr. Visakh R.
