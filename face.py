import os
import cv2
import numpy as np
import face_recognition
 
# ---------- CONFIG ----------
# Use the folder where THIS SCRIPT lives, not the current working directory.
# This avoids "FileNotFoundError: known_faces" if you run the script from
# a different folder than the one it's saved in.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KNOWN_FACES_DIR = os.path.join(SCRIPT_DIR, "known_faces")
 
TOLERANCE = 0.6        # lower = stricter matching
FRAME_RESIZE = 0.25     # shrink frame for faster processing
MODEL = "hog"           # "hog" = CPU (fast), "cnn" = GPU (slower, more accurate)
 
 
def load_known_faces():
    """Load and encode all faces from the known_faces folder."""
    known_encodings = []
    known_names = []
 
    # Auto-create the folder if it doesn't exist yet, instead of crashing.
    if not os.path.isdir(KNOWN_FACES_DIR):
        os.makedirs(KNOWN_FACES_DIR)
        print(f"Created folder: {KNOWN_FACES_DIR}")
        print("Add a photo of each person there (named after them), then rerun this script.")
        return known_encodings, known_names
 
    for filename in os.listdir(KNOWN_FACES_DIR):
        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
 
        path = os.path.join(KNOWN_FACES_DIR, filename)
        image = face_recognition.load_image_file(path)
        encodings = face_recognition.face_encodings(image)
 
        if encodings:
            known_encodings.append(encodings[0])
            known_names.append(os.path.splitext(filename)[0])
            print(f"Loaded: {filename}")
        else:
            print(f"Warning: no face detected in {filename}, skipping.")
 
    return known_encodings, known_names
 
 
def main():
    known_encodings, known_names = load_known_faces()
 
    if not known_encodings:
        print("\nNo known faces loaded yet. Add photos to the known_faces folder and rerun.")
        return
 
    print(f"\nLoaded {len(known_names)} known face(s): {known_names}")
    print("Starting webcam... press 'q' to quit.\n")
 
    video_capture = cv2.VideoCapture(0)
    if not video_capture.isOpened():
        raise IOError("Cannot open webcam. Check that it's connected and not used by another app.")
 
    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to grab frame from webcam.")
            break
 
        # Shrink frame for faster face detection
        small_frame = cv2.resize(frame, (0, 0), fx=FRAME_RESIZE, fy=FRAME_RESIZE)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
 
        face_locations = face_recognition.face_locations(rgb_small_frame, model=MODEL)
        face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)
 
        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=TOLERANCE)
            name = "Unknown"
 
            face_distances = face_recognition.face_distance(known_encodings, face_encoding)
            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = known_names[best_match_index]
 
            # Scale coordinates back up to original frame size
            top = int(top / FRAME_RESIZE)
            right = int(right / FRAME_RESIZE)
            bottom = int(bottom / FRAME_RESIZE)
            left = int(left / FRAME_RESIZE)
 
            cv2.rectangle(frame, (left, top), (right, bottom),(203, 192, 255), 2)
            cv2.rectangle(frame, (left, bottom - 25), (right, bottom), (203, 192, 255), cv2.FILLED)
            cv2.putText(frame, name, (left + 6, bottom - 6),
                        cv2.FONT_HERSHEY_DUPLEX, 0.7, (255, 255, 255), 1)
 
        cv2.imshow("Face Recognition - press q to quit", frame)
 
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
 
    video_capture.release()
    cv2.destroyAllWindows()
 
 
if __name__ == "__main__":
    main()
 