from django.contrib import admin  # Importing Django's admin module
from .models import MediaUpload  # Importing the MediaUpload model from the current app's models
from django.utils.html import format_html  # Importing format_html to safely render HTML in the admin interface

# Creating a custom admin interface for the MediaUpload model
class MediaUploadAdmin(admin.ModelAdmin):
    # Specify the fields that will be displayed in the admin list view
    list_display = ['video_preview', 'image_preview', 'uploaded_at']

    # Method to preview the video file in the admin interface
    # This will display a video tag if the MediaUpload instance has a video file
    def video_preview(self, obj):
        if obj.video:  # Check if the video field is populated
            # Use format_html to safely render a video tag for previewing the video
            return format_html(
                '<video width="100" height="auto" controls>'
                '<source src="{}" type="video/mp4">'
                'Your browser does not support the video tag.'
                '</video>', obj.video.url  # obj.video.url fetches the URL of the uploaded video
            )
        return "No Video"  # If no video is present, return a default message

    # Method to preview the image file in the admin interface
    # This will display an image tag if the MediaUpload instance has an image file
    def image_preview(self, obj):
        if obj.image:  # Check if the image field is populated
            # Use format_html to safely render an image tag for previewing the image
            return format_html('<img src="{}" width="100" height="auto" />', obj.image.url)  # Display the image with the URL
        return "No Image"  # If no image is present, return a default message

    # Setting short descriptions for the preview columns in the admin interface
    # These descriptions will appear as the column titles in the admin list view
    video_preview.short_description = 'Video Preview'
    image_preview.short_description = 'Image Preview'

# Registering the MediaUpload model with the custom MediaUploadAdmin interface
# This will enable the customized list view and preview functionality in the Django admin for MediaUpload
admin.site.register(MediaUpload, MediaUploadAdmin)
