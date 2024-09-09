from django.apps import AppConfig  # Import the base AppConfig class from Django's apps module


# Define a new class for the app configuration, inheriting from AppConfig
class App1Config(AppConfig):
    """
    This class represents the configuration for the 'app1' application.
    It inherits from Django's built-in AppConfig class, which provides
    default behaviors for configuring apps within the Django project.
    """
    
    # Specify the type of auto-incrementing primary key field to be used for models in this app
    default_auto_field = 'django.db.models.BigAutoField'
    """
    'default_auto_field' is an attribute that defines the type of field
    that will be automatically added as the primary key for models that
    do not explicitly define a primary key.
    
    'BigAutoField' is a type of field in Django that creates an auto-incrementing
    64-bit integer (bigger than a regular 'AutoField'). This is useful for large databases
    with many records, ensuring that the primary key won't run out of available values.
    """

    # Define the name of the app. This corresponds to the name of the app in the project directory.
    name = 'app1'
    """
    'name' is an attribute that specifies the name of the app within the Django project.
    This should match the directory name where the app's files are located (in this case, 'app1').
    
    Django uses this name to refer to the app in the project configuration, and it is included
    in the project's settings.py file under the 'INSTALLED_APPS' list.
    """
