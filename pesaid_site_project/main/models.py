
# Site-wide popup for announcements/events
from django.db import models

# Site-wide popup for announcements/events
class SitePopup(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    image = models.ImageField(upload_to='popups/', blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField()
    active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
from django.db import models

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email


class Story(models.Model):
    def image1_preview(self):
        if self.image1:
            return f'<img src="{self.image1.url}" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />'
        return "No Image"
    image1_preview.allow_tags = True
    image1_preview.short_description = "Image 1 Preview"

    def image2_preview(self):
        if self.image2:
            return f'<img src="{self.image2.url}" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />'
        return "No Image"
    image2_preview.allow_tags = True
    image2_preview.short_description = "Image 2 Preview"

    def image3_preview(self):
        if self.image3:
            return f'<img src="{self.image3.url}" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />'
        return "No Image"
    image3_preview.allow_tags = True
    image3_preview.short_description = "Image 3 Preview"

    def image4_preview(self):
        if self.image4:
            return f'<img src="{self.image4.url}" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />'
        return "No Image"
    image4_preview.allow_tags = True
    image4_preview.short_description = "Image 4 Preview"

    def image5_preview(self):
        if self.image5:
            return f'<img src="{self.image5.url}" style="max-height:350px; max-width:100%; object-fit:contain; display:block; margin:10px 0; border-radius:10px; box-shadow:0 2px 8px rgba(0,0,0,0.15);" />'
        return "No Image"
    image5_preview.allow_tags = True
    image5_preview.short_description = "Image 5 Preview"
    title = models.CharField(max_length=255)
    date = models.DateField()
    content = models.TextField()
    image1 = models.ImageField(upload_to='stories/', blank=True, null=True)
    image2 = models.ImageField(upload_to='stories/', blank=True, null=True)
    image3 = models.ImageField(upload_to='stories/', blank=True, null=True)
    image4 = models.ImageField(upload_to='stories/', blank=True, null=True)
    image5 = models.ImageField(upload_to='stories/', blank=True, null=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title

    def get_images(self):
        """Return only uploaded images as a list for slider use."""
        return [
            img for img in [
                self.image1,
                self.image2,
                self.image3,
                self.image4,
                self.image5
            ] if img
        ]
