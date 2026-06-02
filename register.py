import cv2
import os

def register_new_user():
    name = input("Enter the person's name: ").strip().replace(" ", "_")
    if not name:
        print("Name cannot be empty!")
        return

    # Initialize webcam
    video_capture = cv2.VideoCapture(0)
    print("Press 's' to take a snapshot/register, or 'q' to quit.")

    while True:
        ret, frame = video_capture.read()
        if not ret:
            print("Failed to grab frame.")
            break

        # Display instructions on screen
        cv2.putText(frame, "Press 's' to Save | 'q' to Quit", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imshow("Register Face", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            # Save the image
            os.makedirs("known_faces", exist_ok=True)
            img_path = f"known_faces/{name}.jpg"
            cv2.imwrite(img_path, frame)
            print(f"Successfully registered {name}! Saved to {img_path}")
            break
        elif key == ord('q'):
            print("Registration cancelled.")
            break

    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    register_new_user()