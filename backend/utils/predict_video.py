import cv2
import numpy as np
from mtcnn import MTCNN

detector = MTCNN()

def predict_video_mtcnn(model, video_path):
    print("Starting video analysis:", video_path)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Could not open video")
        return {"error": "Could not open video file"}

    predictions = []
    frame_count = 0
    processed_frames = 0
    max_processed = 10   # keep small for speed

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Finished reading video")
            break

        if frame_count % 15 == 0:   # sample fewer frames
            print(f"Processing frame {frame_count}")

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            faces = detector.detect_faces(rgb)

            print(f"Faces found: {len(faces)}")

            if len(faces) > 0:
                x, y, w, h = faces[0]["box"]
                x, y = max(0, x), max(0, y)

                face = frame[y:y+h, x:x+w]

                if face is not None and face.size != 0:
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)
                    face = cv2.resize(face, (224, 224))
                    face = face.astype("float32") / 255.0
                    face = np.expand_dims(face, axis=0)

                    pred = float(model.predict(face, verbose=0)[0][0])
                    predictions.append(pred)
                    processed_frames += 1

                    print(f"Prediction for frame {frame_count}: {pred}")

                    if processed_frames >= max_processed:
                        print("Reached max processed frames")
                        break

        frame_count += 1

    cap.release()

    if len(predictions) == 0:
        print("No faces detected in any processed frame")
        return {"error": "No faces detected"}

    avg_pred = sum(predictions) / len(predictions)
    print("Average prediction:", avg_pred)

    if avg_pred < 0.6:
        return {
            "result": "FAKE",
            "confidence": round((1 - avg_pred) * 100, 2)
        }
    else:
        return {
            "result": "REAL",
            "confidence": round(avg_pred * 100, 2)
        }