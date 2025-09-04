from django.db import migrations
import datetime

def create_initial_stories(apps, schema_editor):
    Story = apps.get_model('main', 'Story')
    
    stories_data = [
        {
            "title": "PESAID Champions Disability Inclusion in Kilifi",
            "date": datetime.date(2024, 5, 10),
            "content": """PESAID held a county-wide awareness campaign in Kilifi to promote disability inclusion...
            (full text from your Word document goes here)."""
        },
        {
            "title": "Climate Action Project Launched in Coastal Kenya",
            "date": datetime.date(2024, 7, 2),
            "content": """A mangrove restoration initiative was launched to strengthen climate resilience in coastal communities...
            (full text here)."""
        },
        {
            "title": "Elderly Care & Empowerment Program Expands",
            "date": datetime.date(2024, 8, 15),
            "content": """The program now supports 300 elderly persons with food relief, medical care, and advocacy..."""
        },
        {
            "title": "Youth Engagement on Gender Equality",
            "date": datetime.date(2024, 10, 5),
            "content": """Young people from across Kilifi County gathered for a forum on gender equality and SRHR..."""
        },
        {
            "title": "PESAID Annual Community Forum",
            "date": datetime.date(2025, 1, 20),
            "content": """Community members, local leaders, and development partners reviewed progress and set future priorities..."""
        },
    ]
    
    for story in stories_data:
        Story.objects.create(**story)

def remove_initial_stories(apps, schema_editor):
    Story = apps.get_model('main', 'Story')
    Story.objects.all().delete()

class Migration(migrations.Migration):

    dependencies = [
        ('main', '0001_initial'),  # adjust if your Story model migration has a different number
    ]

    operations = [
        migrations.RunPython(create_initial_stories, remove_initial_stories),
    ]
