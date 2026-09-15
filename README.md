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

## Configuration

These are set near the top of `face.py`:

| Setting        | Default | Meaning                                                        |
|----------------|---------|------------------------------------------------------------------|
| `TOLERANCE`    | `0.6`   | Match strictness. Lower = stricter (fewer false matches).       |
| `FRAME_RESIZE` | `0.25`  | Shrinks each frame before processing, for speed.                 |
| `MODEL`        | `"hog"` | Face detection model. `"hog"` = CPU (fast), `"cnn"` = GPU (accurate, slower). |

## Troubleshooting

- **`ModuleNotFoundError: No module named 'face_recognition'`** — the package isn't installed in the Python environment you're running. Re-run the install command above, and confirm with `python -c "import face_recognition; print('OK')"`.
- **`AttributeError: module 'numpy' has no attribute 'math'`** — caused by NumPy 1.25+. Fix with `pip install "numpy<2.0"`.
- **`FileNotFoundError: known_faces`** — happens if you run the script from a different folder than where it's saved. This script locates `known_faces` relative to its own file path, so this shouldn't happen — make sure you're running the exact `face.py` from this project.
- **Webcam won't open** — check no other app (Zoom, Teams, etc.) is using the camera, and that camera permissions are enabled for Python/terminal in Windows Settings.
- **No face detected in a photo** — use a clearer, front-facing, well-lit photo with only one face in frame.
