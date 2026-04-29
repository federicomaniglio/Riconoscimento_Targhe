import simplelpr
import cv2

# Initialize the engine
setup_params = simplelpr.EngineSetupParms()
engine = simplelpr.SimpleLPR(setup_params)

# Configure for your country (e.g., IT = 45)
engine.set_countryWeight(45, 1.0)
engine.realizeCountryWeights()

# Create a processor
processor = engine.createProcessor()

# Webcam capture
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

print("Press 'S' to take a photo and analyze it, or 'Q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture image.")
        break

    cv2.imshow('Webcam - Press S to Capture', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s') or key == ord('S'):
        cv2.imwrite("car_image.jpg", frame)
        print("Image saved as car_image.jpg")
        break
    elif key == ord('q') or key == ord('Q'):
        cap.release()
        cv2.destroyAllWindows()
        exit()

# Release resources
cap.release()
cv2.destroyAllWindows()

# Analyze the captured image
candidates = processor.analyze("car_image.jpg")

# Print results
for candidate in candidates:
    for match in candidate.matches:
        print(f"Plate: {match.text}")
        print(f"Confidence: {match.confidence:.3f}")
