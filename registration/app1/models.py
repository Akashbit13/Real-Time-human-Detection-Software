from django.db import models

# Create your models here.
class MediaUpload(models.Model):
    """
    This model is designed to handle file uploads, specifically for videos and images.
    It stores information about both video and image files uploaded by users.
    """

    # Field to store a video file
    # FileField is used for files such as videos, documents, etc.
    # 'upload_to' defines the directory where the uploaded videos will be stored
    # 'null=True' allows this field to be empty at the database level (i.e., no file uploaded)
    # 'blank=True' allows this field to be empty at the form level (i.e., users are not required to upload a video)
    video = models.FileField(upload_to='videos/', null=True, blank=True)

    # Field to store an image file
    # ImageField is a specialized type of FileField for handling image files (e.g., JPG, PNG)
    # 'upload_to' defines the directory where the uploaded images will be stored
    # 'null=True' allows this field to be empty in the database
    # 'blank=True' allows this field to be optional in forms
    image = models.ImageField(upload_to='images/', null=True, blank=True)

    # Field to store the date and time when the media file (video or image) is uploaded
    # DateTimeField is used to store date and time information
    # 'auto_now_add=True' ensures that this field is automatically set to the current date and time when a new record is created
    uploaded_at = models.DateTimeField(auto_now_add=True)

    # Method to define how the model will be represented as a string
    # This is helpful for displaying the object in the Django admin interface or when printed
    # It returns the file name of the image if the image is uploaded, otherwise it returns the file name of the video
    def __str__(self):
        # Check if there is an image uploaded, if so, return the image file name
        if self.image:
            return self.image.name
        # If no image is uploaded, return the video file name
        elif self.video:
            return self.video.name
        # If neither image nor video is uploaded, return a default string
        return "No media uploaded"
