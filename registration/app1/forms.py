# Import the 'forms' module from Django to create forms
from django import forms

# Import the 'MediaUpload' model from the 'models.py' file in the same app
from .models import MediaUpload


# Define a form class 'MediaUploadForm' that inherits from Django's ModelForm
class MediaUploadForm(forms.ModelForm):
    """
    This class represents a form for uploading media (videos or images).
    It is based on the 'MediaUpload' model and will allow users to
    upload files through the form interface.
    """

    # Define the Meta class to provide model-related configurations
    class Meta:
        """
        The Meta class is used to specify the model that the form is associated with
        and to define which fields of the model should be included in the form.
        """
        
        # Specify that the form is associated with the 'MediaUpload' model
        model = MediaUpload
        """
        'model' specifies the Django model that this form will be based on. 
        In this case, the form is tied to the 'MediaUpload' model, which likely
        contains fields for uploading media files (such as videos and images).
        """

        # Define the fields to include in the form
        fields = ['video', 'image']
        """
        'fields' is a list that specifies which fields of the 'MediaUpload' model should 
        be included in the form for user input. In this case, the form will have two 
        fields: 'video' and 'image', allowing users to upload both video and image files.
        Only these fields will appear in the form.
        """
