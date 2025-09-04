from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("what-we-do/", views.what_we_do, name="what_we_do"),
    path("who-we-are/", views.who_we_are, name="who_we_are"),
    path("impact/", views.impact, name="impact"),
    path("annual-reports/", views.annual_reports, name="annual_reports"),
    path("privacy-policy/", views.privacy_policy, name="privacy_policy"),
    path("terms-conditions/", views.terms_conditions, name="terms_conditions"),

    # ✅ News and stories
    path("news-and-stories/", views.news_and_stories, name="news_and_stories"),
    path("story/<int:pk>/", views.story_detail, name="story_detail"),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
    path("contact/", views.contact_us, name="contact_us"),
]
