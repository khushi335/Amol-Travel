from django.shortcuts import render, redirect
from django.conf import settings
from .models import Booking, Package, Destination , TravelRequest,ContactMessage, Blog
from .forms import BookingForm, FlightLegFormSet ,TravelRequestForm
from django.http import JsonResponse
from django.core.mail import send_mail, BadHeaderError
from django.contrib import messages 

def index(request):
    packages = Package.objects.all()
    destinations = Destination.objects.all()
    travel_requests = TravelRequest.objects.all().order_by('-created_at')
    blogs = Blog.objects.order_by('-created_at')[:10]  # latest 10 blogs

    if request.method == "POST":
        form = TravelRequestForm(request.POST)
        if form.is_valid():
            travel = form.save()

            # Prepare email
            subject = "New Travel Request"
            message = f"""
A new travel request has been submitted:

Destination: {travel.destination.title}
Depart Date: {travel.depart_date}
Return Date: {travel.return_date}
Duration: {travel.duration}
            """
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False
                )
                messages.success(request, "✅ Your travel request has been submitted successfully and the admin has been notified!")
            except BadHeaderError:
                messages.error(request, "⚠️ Invalid header found. Email not sent.")
            except Exception as e:
                messages.warning(request, f"⚠️ Your request was saved, but email could not be sent. Error: {e}")

            return redirect('index')
    else:
        form = TravelRequestForm()

    context = {
        "packages": packages,
        "destinations": destinations,
        "form": form,
        "travel_requests": travel_requests,
        "blogs": blogs,  # pass blogs to template
    }
    return render(request, 'main/index.html', context)

def about(request):
    return render(request, 'main/about.html')

def services(request):
    packages = Package.objects.all()
    destinations = Destination.objects.all()
    context = {
        'packages': packages,
        'destinations': destinations
    }
    return render(request, 'main/service.html', context)

def packages(request):
    packages = Package.objects.all()
    destinations = Destination.objects.all()

    context = {
        "packages": packages,
        "destinations": destinations,
    }
    return render(request, "main/package.html", context)

def blog_grid(request):
    return render(request, 'main/blog.html')

def blog_detail(request):
    return render(request, 'main/single.html')

def destination(request):
    return render(request, 'main/destination.html')

def travel_guides(request):
    return render(request, 'main/guide.html')

def testimonial(request):
    return render(request, 'main/testimonial.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        project = request.POST.get("project")
        subject = request.POST.get("subject")
        message_text = request.POST.get("message")

        # Save to DB
        contact = ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            project=project,
            subject=subject,
            message=message_text
        )

        # Email body
        email_body = f"""
New contact message received:

Name: {name}
Email: {email}
Phone: {phone}
Project: {project}
Subject: {subject}

Message:
{message_text}
        """

        try:
            # Send email to admin + host email + Gmail
            send_mail(
                f"New Contact Message: {subject}",
                email_body,
                settings.DEFAULT_FROM_EMAIL,
                [settings.ADMIN_EMAIL, settings.EMAIL_HOST_USER, 'skhushi0218@gmail.com'],
                fail_silently=False,
            )
            messages.success(request, "✅ Your message has been sent successfully!")
        except Exception as e:
            messages.error(request, f"⚠️ Your request was saved, but email could not be sent. Error: {e}")

        return redirect("contact")  # redirect back to contact page

    return render(request, "main/contact.html")


def booking(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        form = BookingForm(request.POST)
        formset = FlightLegFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            booking = form.save()
            for leg in formset.save(commit=False):
                leg.booking = booking
                leg.save()
            return JsonResponse({'success': True})
        return JsonResponse({'success': False})

    else:
        form = BookingForm()
        formset = FlightLegFormSet()
    return render(request, 'main/booking.html', {
        'form': form,
        'formset': formset,
        'PAYPAL_CLIENT_ID': settings.PAYPAL_CLIENT_ID,
        'GOOGLE_API_KEY': settings.GOOGLE_PLACES_API_KEY
    })

def success(request):
    return render(request, 'main/success.html')
    
def packages_view(request):
    packages = Package.objects.all()
    destinations = Destination.objects.all()
    
    return render(request, 'main/packages.html', {
        'packages': packages,
        'destinations': destinations,
    })