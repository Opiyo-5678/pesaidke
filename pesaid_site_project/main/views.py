from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Story, NewsletterSubscriber, SitePopup


def news_and_stories(request):
    stories = Story.objects.all()
    return render(request, "news_and_stories.html", {"stories": stories})


def story_detail(request, pk):
    story = get_object_or_404(Story, pk=pk)
    return render(request, "story_detail.html", {"story": story})


def newsletter_subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            if not NewsletterSubscriber.objects.filter(email=email).exists():
                NewsletterSubscriber.objects.create(email=email)
                messages.success(request, 'Thank you for subscribing to our newsletter!')
            else:
                messages.info(request, 'You are already subscribed to our newsletter.')
        else:
            messages.error(request, 'Please enter a valid email address.')
        return redirect('home')
    return redirect('home')


def home(request):
    from datetime import date
    popup = SitePopup.objects.filter(
        active=True,
        start_date__lte=date.today(),
        end_date__gte=date.today()
    ).order_by('-updated_at').first()
    return render(request, "home.html", {"site_popup": popup})


def what_we_do(request):
    return render(request, "what_we_do.html")


def who_we_are(request):
    return render(request, "who_we_are.html")


def annual_reports(request):
    return render(request, "annual_reports.html")


def privacy_policy(request):
    return render(request, "privacy_policy.html")


def terms_conditions(request):
    return render(request, 'terms_conditions.html')


def impact(request):
    return render(request, "impact.html")

def contact_us(request):
    return render(request, "contact_us.html")
