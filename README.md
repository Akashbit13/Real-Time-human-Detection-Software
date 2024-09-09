# Real-Time Human Detection with Webcam Integration :
This Django-based project utilizes TensorFlow's COCO-SSD model for real-time human detection via webcam input. The application automatically captures images when a new person is detected and sends these images to the administrator via email.

# Table of Contents ->

- Project Structure
- Features
- Setup and Installation
- How It Works
- Usage
- Acknowledgements
- License

# Project Structure->

REGISTRATION_SYSTEM/
│
├── registration/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── templates/
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── signup.html
│   └── db.sqlite3
│   └── manage.py
│
├── app1/
│   ├── __pycache__/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
│
├── media/
│   ├── images/
│   └── videos/
│
└── models/
    ├── face_expression_model-shard1
    ├── face_expression_model-weights_manifest.json
    ├── face_landmark_68_model-shard1
    ├── face_landmark_68_model-weights_manifest.json
    ├── face_recognition_model-shard1
    ├── face_recognition_model-weights_manifest.json
    ├── tiny_face_detector_model-shard1
    └── tiny_face_detector_model-weights_manifest.json


# Features

- Real-Time Detection: Uses TensorFlow.js and the COCO-SSD model to detect people in real-time from the webcam feed.
- Automatic Capture: Automatically captures images when a person is detected.
- Admin Review: Captured images and videos are uploaded to the server and can be reviewed by the administration.
- User Authentication: Users can sign up and log in to the system.
- Responsive Design: The user interface is designed to work on different screen sizes
- Email Notification: Automatically sends an email with the captured image to the administrator.
- Media Upload: Captured images are uploaded to the server for record-keeping.
- Web Interface: Easy-to-use web interface with webcam controls (start/stop).




# Technologies Used
- Backend: Django 5.1, SQLite (default database)
- Frontend: HTML, JavaScript, TensorFlow.js, COCO-SSD model for human detection
- Email: Integrated with Gmail's SMTP for sending email notifications
- Media Handling: Django's built-in media file handling for uploading and displaying captured images


# Setup and Installation

Clone the repository:

git clone https://github.com/Akashbit13/Real-Time-human-Detection-Software.git

cd registration


Install the required packages:

Ensure you have Python and Django installed. You can install the necessary packages using:

pip install -r requirements.txt

Configure Email: Ensure you have the correct email settings in your settings.py:

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'

EMAIL_HOST = 'smtp.gmail.com'

EMAIL_PORT = 587

EMAIL_USE_TLS = True # Ensure TLS is disabled if using SSL

EMAIL_HOST_USER = 'your_email@gmail.com'

EMAIL_HOST_PASSWORD = 'your_app_password'

-------------------------------
# Django Admin Credentials

django admin username : akash

django admin password : akash123

--------------------------------

Migrate the database:

python manage.py migrate

Run the development server:

python manage.py runserver

Access the application:

Open your web browser and go to http://127.0.0.1:8000/.


# How It Works - - - ->
1.Loading the Model:

-The COCO-SSD model is loaded asynchronously when the page is accessed.

2.Starting the Webcam:

Upon clicking "Start Webcam", the webcam feed is streamed into a <video> element, and the model begins to analyze the video frames.

3.Detection and Bounding Boxes:

When the model detects a person, it draws a bounding box around the detected person on the overlay canvas.

4.Automatic Image Capture:

If a person is consistently detected over a few frames, an image is automatically captured from the video feed and sent to the server.

5.Uploading and Reviewing Media:

Captured images and videos are uploaded to the server and displayed for review by the administration.


# Usage - - - - ->

1.User Authentication:

Users must sign up or log in to access the system.

2.Real-Time Detection:

Start the webcam to begin real-time detection. Images will be captured and uploaded automatically when a person is detected.

3.Reviewing Media:

Uploaded media can be reviewed by accessing the "Uploaded Media" section on the home page.

4.Email Notification: 
Captured images will be sent to the configured admin email.

5.Stop Webcam: 
You can stop the webcam feed by clicking the Stop Webcam button.

# Important Files

1. views.py: Contains the logic for starting/stopping the webcam and handling image upload and email sending.
2. models.py: Defines the MediaUpload model to store uploaded images.
3. urls.py: Contains URL patterns for media uploads and webcam control.
4. settings.py: Contains Django settings, including email configurations.



# Acknowledgements

-TensorFlow.js: For providing the COCO-SSD model.
-Django: For being a robust framework to manage the backend and user authentication.
-JavaScript: For handling real-time webcam streaming and image capturing.

# License
-This project is licensed under the MIT License - see the LICENSE    file for details.



