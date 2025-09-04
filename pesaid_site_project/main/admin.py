from django.contrib import admin
from .models import Story, NewsletterSubscriber, SitePopup
# Register SitePopup for admin management
@admin.register(SitePopup)
class SitePopupAdmin(admin.ModelAdmin):
    list_display = ('title', 'active', 'start_date', 'end_date', 'updated_at')
    list_filter = ('active', 'start_date', 'end_date')
    search_fields = ('title', 'message')

# Register NewsletterSubscriber for admin management
@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'subscribed_at')
    search_fields = ('email',)

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    # Remove image previews from list_display - they don't work well there
    list_display = ('title', 'date', 'has_images')
    
    # Keep image previews in readonly_fields for the detail form
    readonly_fields = ('image1_preview', 'image2_preview', 'image3_preview', 'image4_preview', 'image5_preview')
    
    # Organize the form layout to show images with their previews
    fieldsets = (
        ('Story Information', {
            'fields': ('title', 'date', 'content')
        }),
        ('Images', {
            'fields': (
                ('image1', 'image1_preview'),
                ('image2', 'image2_preview'),
                ('image3', 'image3_preview'),
                ('image4', 'image4_preview'),
                ('image5', 'image5_preview'),
            )
        }),
    )
    
    ordering = ('-date',)

    def has_images(self, obj):
        """Show a simple indicator of how many images are uploaded"""
        count = len(obj.get_images())
        return f"{count} image{'s' if count != 1 else ''}"
    has_images.short_description = "Images"

    class Media:
        js = ('admin/story_image_preview.js',)

    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super().formfield_for_dbfield(db_field, **kwargs)
        # Add a data-preview-target attribute to each image field for robust JS targeting
        if db_field.name in [f'image{i}' for i in range(1, 6)]:
            formfield.widget.attrs['data-preview-target'] = (
                db_field.name + '_preview'
            )
        return formfield
