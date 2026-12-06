# Face Recognition (Webcam)

A simple real-time face recognition script using OpenCV and the `face_recognition` library. It detects faces from your webcam and labels them if they match a known photo.

## Requirements

- Python 3.11
- A working webcam

## Installation

Open PowerShell in this project folder and run:

```
pip install opencv-python face_recognition "numpy<2.0"
```

> **Windows note:** `face_recognition` depends on `dlib`, which usually needs a precompiled wheel to install cleanly on Windows. If `pip install face_recognition` fails, install dlib first:
> ```
> pip install https://github.com/z-mahmud22/Dlib_Windows_Python3.x/raw/main/dlib-19.24.1-cp311-cp311-win_amd64.whl
> pip install face_recognition
> ```

## Folder structure

Keep everything in one project folder:

```
face_project/
├── face.py
├── README.md
└── known_faces/        <- auto-created on first run
    ├── modiji.jpg
    └── nishi.jpg
```

`known_faces` is created automatically the first time you run the script if it doesn't already exist — it sits right next to `face.py`.

## Usage

1. **First run** — creates the `known_faces` folder (if missing) and exits:
   ```
   python face.py
   ```

2. **Add photos** — put one clear, front-facing photo per person inside `known_faces`. Name each file after the person:
   ```
   known_faces/akshay.jpg   -> labeled "modiji"
   known_faces/priya.png    -> labeled "nishi"
   ```
   Supported formats: `.jpg`, `.jpeg`, `.png`. Use a photo with exactly one visible face.

3. **Run again** — this time the webcam window opens:
   ```
   python face.py
   ```
   Recognized faces are boxed in green with their name. Unrecognized faces are labeled "Unknown".

4. **Quit** — press `q` while the webcam window is focused.
