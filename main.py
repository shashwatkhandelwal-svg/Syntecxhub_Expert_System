import cv2
import numpy as np
import os

def load_known_faces():
    known_faces = {}
    known_faces_dir = "known_faces"

    if not os.path.exists(known_faces_dir):
        print(f"Error: '{known_faces_dir}' directory not found. Register faces first.")
        return known_faces

    print("Loading registered faces...")
    for filename in os.listdir(known_faces_dir):
        if filename.endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(known_faces_dir, filename)
            # Load image in grayscale
            img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if img is not None:
                # Resize to a standard template size for matching
                img = cv2.resize(img, (100, 100))
                name = os.path.splitext(filename)[0]
                known_faces[name] = img
                print(f"Loaded: {name}")
                
    return known_faces

def run_recognition():
    known_faces = load_known_faces()
    
    # Load OpenCV's built-in face detector
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    video_capture = cv2.VideoCapture(0)
    print("Starting face recognition... Press 'q' to exit.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            break

        # Convert live frame to grayscale for detection
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect multiple faces
        faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        for (x, y, w, h) in faces:
            # Crop the detected face and resize it to match our templates
            face_roi = gray_frame[y:y+h, x:x+w]
            face_roi_resized = cv2.resize(face_roi, (100, 100))

            name = "Unknown"
            best_score = float('inf')

            # Compare against registered templates using Template Matching MSE
            for known_name, known_img in known_faces.items():
                score = np.sum((known_img.astype("float") - face_roi_resized.astype("float")) ** 2)
                score /= float(known_img.shape[0] * known_img.shape[1]) # Normalize
                
                # Lower score means closer match
                if score < best_score and score < 4000: # 4000 is the confidence threshold
                    best_score = score
                    name = known_name

            # Draw bounding boxes and labels
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.rectangle(frame, (x, y - 35), (x + w, y), color, cv2.FILLED)
            cv2.putText(frame, name, (x + 6, y - 10), cv2.FONT_HERSHEY_DUPLEX, 0.6, (255, 255, 255), 1)

        cv2.imshow('Face Recognition System', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run_recognition()