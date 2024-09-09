from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import MediaUploadForm
from .models import MediaUpload
from django.http import JsonResponse
from django.core.mail import EmailMessage
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

# View for the homepage which requires the user to be logged in to access
@login_required(login_url='login')  # This decorator ensures only logged-in users can access the homepage
def HomePage(request):
    # Check if the request is a POST request (meaning the form is being submitted)
    if request.method == 'POST':
        # Create an instance of MediaUploadForm with POST data and uploaded files
        form = MediaUploadForm(request.POST, request.FILES)
        # Validate the form data
        if form.is_valid():
            # If valid, save the form (this saves the uploaded media to the database)
            form.save()
            # Redirect the user to the 'home' view after saving
            return redirect('home')
    else:
        # If the request method is not POST, display a blank form
        form = MediaUploadForm()

    # Fetch the latest media upload based on the 'uploaded_at' timestamp
    latest_media_upload = MediaUpload.objects.order_by('-uploaded_at').first()

    # Render the 'home.html' template with the form and the latest media upload
    return render(request, 'home.html', {'form': form, 'latest_media_upload': latest_media_upload})

# View for user signup
def SignupPage(request):
    # Check if the request method is POST (form submission)
    if request.method == 'POST':
        # Get the form data from the POST request
        uname = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('password1')
        pass2 = request.POST.get('password2')

        # Check if the two passwords match
        if pass1 != pass2:
            return HttpResponse("Your password and confirm password are not the same!!")
        else:
            # Create a new user and save it to the database
            my_user = User.objects.create_user(uname, email, pass1)
            my_user.save()
            # Redirect the user to the login page after successful signup
            return redirect('login')

    # Render the signup form if the request method is not POST
    return render(request, 'signup.html')

# View for user login
def LoginPage(request):
    # Check if the request method is POST (form submission)
    if request.method == 'POST':
        # Get the login credentials from the form
        username = request.POST.get('username')
        pass1 = request.POST.get('pass')
        # Authenticate the user (check if the credentials are correct)
        user = authenticate(request, username=username, password=pass1)
        # If the user is authenticated, log them in
        if user is not None:
            login(request, user)
            # Redirect the user to the homepage after successful login
            return redirect('home')
        else:
            return HttpResponse("Username or Password is incorrect!!!")

    # Render the login form if the request method is not POST
    return render(request, 'login.html')

# View for user logout
def LogoutPage(request):
    # Log out the user
    logout(request)
    # Redirect the user to the login page
    return redirect('login')

# View to handle media uploads (images/videos)
def upload_view(request):
    # Check if the request method is POST (form submission)
    if request.method == 'POST':
        # Create a form instance with the POST data and uploaded files
        form = MediaUploadForm(request.POST, request.FILES)
        # Validate the form data
        if form.is_valid():
            # Save the form (this saves the uploaded media to the database)
            form.save()
            # Return a JSON response indicating success
            return JsonResponse({'status': 'success'})
        else:
            # Return a JSON response with form errors if validation fails
            return JsonResponse({'status': 'error', 'errors': form.errors})

    # If the request method is not POST, display an empty form
    else:
        form = MediaUploadForm()

    # Render the 'home.html' template with the form
    return render(request, 'home.html', {'form': form})

# View to display a list of uploaded media files (images/videos)
def media_list_view(request):
    # Fetch all media uploads from the database
    media_files = MediaUpload.objects.all()
    # Render the 'media_list.html' template with the media files
    return render(request, 'media_list.html', {'media_files': media_files})

# CSRF-exempt view to upload an image and send an email notification
@csrf_exempt  # This decorator allows the view to be accessed without CSRF token validation (used in APIs)
def upload_and_send_email_view(request):
    # Check if the request method is POST (form submission)
    if request.method == 'POST':
        # Get the uploaded image file from the request
        image = request.FILES.get('image')
        # If an image was uploaded
        if image:
            # Create a new MediaUpload object with the uploaded image
            media = MediaUpload.objects.create(image=image)

            # Send an email with the uploaded image attached
            email = EmailMessage(
                'New Person Detected',  # Subject of the email
                'A new person was detected and a photo was captured. See the attached image.',  # Email body
                'djangoproject124@gmail.com',  # Sender email address
                ['akashpatra788@gmail.com'],  # Recipient's email address (replace with the correct one)
            )

            # Attach the image to the email
            email.attach(image.name, image.read(), image.content_type)
            # Send the email (fail_silently=False means raise an error if the email fails)
            email.send(fail_silently=False)

            # Return a JSON response indicating success and include the ID of the newly uploaded media
            return JsonResponse({'status': 'success', 'media_id': media.id})

        # If no image was uploaded, return an error response
        return JsonResponse({'status': 'error', 'message': 'No image uploaded'})

    # If the request method is not POST, return an error response
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})
