'''
from ultralytics import YOLO
import cv2
import smtplib
from mail import mail_send

# Load the custom YOLOv8 model
model_path = "./best.pt"  # Replace with the path to your trained YOLOv8 model
model = YOLO(model_path)

# Initialize video capture (camera or video file)
#cap = cv2.VideoCapture(0)  # Replace 0 with "path_to_video.mp4" for a video file
text=None
cap = cv2.VideoCapture('./video.mp4')
# Check if video capture is successful 

if not cap.isOpened():
    print("Error: Could not open video source.")
    exit()

#img=cv2.imread('./2.jpg')
while True:
    # Read a frame from the video
    
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break
    
    #frame =img

    # Run the YOLOv8 model on the frame
    results = model(frame)

    # Loop through detections and draw bounding boxes
    for r in results:
        for box in r.boxes:
            # Extract box coordinates, confidence, and class
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # Bounding box coordinates
            conf = box.conf[0]  # Confidence score
            cls = int(box.cls[0])  # Class ID
            label = model.names[cls]  # Class name
            print(label)
            if label =='':
                pass
            else:
                # Draw bounding box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                

                # Add label and confidence
                text = f"{label} {conf:.2f}"
                cv2.putText(frame, text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                #Image saving 
                cv2.imwrite('./Output.jpg', frame)
                #mail_send(text)
    # Display the frame with detections
    cv2.imshow("YOLOv8 Object Detection", frame)
    #mail(text)
    # Exit the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release video capture and close windows
cap.release()
cv2.destroyAllWindows()
'''


from ultralytics import YOLO
import cv2
from beeply.notes import *
#import smtplib
#from mail import mail_send

import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


def mail():
    # Email sender and receiver details
    sender_email = "rohithteju9@gmail.com"
    receiver_email = "prajwalhpcse2022@gmail.com"
    password = "fcvu aahr sfct uiec"  # Use App Passwords for security

    # Create the email message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = "Attached Image"

    # Email body
    body = "Please find the attached image."
    msg.attach(MIMEText(body, 'plain'))

    # Attach the image
    image_path = "./Output.jpg"  # Replace with your image path
    if os.path.exists(image_path):
        with open(image_path, "rb") as attachment:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(attachment.read())
        
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(image_path)}")
        msg.attach(part)

    # Sending the email using Gmail SMTP
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

# Load YOLOv8 models
railway_model = YOLO("./best.pt")  # Model for railway track detection
object_model = YOLO("./animal_person_model.pt")  # Model for detecting animals/people
a = beeps()
# Initialize video capture (camera or video file)
cap = cv2.VideoCapture("C:\\Users\\rohit\\OneDrive\\Desktop\\railway\\WhatsApp Video 2025-03-13 at 12.54.22 PM.mp4")

# Check if video capture is successful
if not cap.isOpened():
    print("Error: Could not open video source.")
    exit()

while True:
    # Read a frame from the video
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Run railway track detection first
    railway_results = railway_model(frame)

    # Get railway track bounding boxes
    railway_boxes = []
    for r in railway_results:
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])  # Railway track coordinates
            railway_boxes.append((x1, y1, x2, y2))
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)  # Blue for railway track

    # Run object detection (animals/people)
    object_results = object_model(frame)

    for r in object_results:
        for box in r.boxes:
            # Extract object coordinates
            obj_x1, obj_y1, obj_x2, obj_y2 = map(int, box.xyxy[0])
            conf = box.conf[0]  # Confidence score
            cls = int(box.cls[0])  # Class ID
            label = object_model.names[cls]  # Class name

            # Check if object is inside any railway track box
            for rx1, ry1, rx2, ry2 in railway_boxes:
                if obj_x1 >= rx1 and obj_y1 >= ry1 and obj_x2 <= rx2 and obj_y2 <= ry2:
                    # Draw bounding box in red
                    cv2.rectangle(frame, (obj_x1, obj_y1), (obj_x2, obj_y2), (0, 0, 255), 2)

                    # Add label and confidence
                    text = f"{label} {conf:.2f}"
                    cv2.putText(frame, text, (obj_x1, obj_y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                    #cv2.imwritwe('./output.jpg',frame)
                    # Save image if an object is detected on the track
                    cv2.imwrite('./Output.jpg', frame)
                    mail()
                    if label == 'person' :
                        a.hear('A_')
                        print('Beep done')
                        a.hear('A')
                    else:
                        pass
                        #mail()


                    # Send an alert email
                    #mail_send(text)
    
    # Display the frame with detections
    cv2.imshow("YOLOv8 Railway Track & Object Detection", frame)

    # Exit the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release video capture and close windows
cap.release()
cv2.destroyAllWindows()
