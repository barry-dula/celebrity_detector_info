import cv2
import numpy as np

def process_image(image_bytes):
    # Accept bytes directly (works with both Flask and FastAPI)
    
    # Convert the bytes to a numpy array with unsigned 8-bit integers
    nparr = np.frombuffer(image_bytes, np.uint8)

    # Decode the numpy array into an OpenCV image object (BGR color format)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Convert the image from BGR to grayscale (face detection works better on grayscale)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Load the pre-trained Haar Cascade classifier for frontal face detection
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    # Detect faces in the grayscale image
    # Parameters: scaleFactor=1.1 (image pyramid scale), minNeighbors=5 (detection quality)
    # Returns a list of rectangles where faces were found (x, y, width, height)
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)

    # If no faces were detected, return the original image bytes with None
    if len(faces) == 0:
        return image_bytes, None

    # Find the largest face by comparing the area (width * height) of each detected face
    largest_face = max(faces, key=lambda r: r[2] * r[3])

    # Unpack the coordinates and dimensions of the largest face
    (x, y, w, h) = largest_face

    # Draw a green rectangle around the largest face on the original color image
    # (0, 255, 0) = green color in BGR format, 3 = line thickness
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)

    # Encode the modified image back to JPEG format
    # Returns: success boolean and the encoded buffer
    is_success, buffer = cv2.imencode(".jpg", img)

    # Return the modified image as bytes and the coordinates of the largest face
    return buffer.tobytes(), largest_face