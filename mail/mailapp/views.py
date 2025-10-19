from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib import messages
import re

def mail(request):
    if request.method == 'POST':
        recipient_email = request.POST.get('address')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        image = request.FILES.get('image')  # Uploaded file

        #  Validate email format
        if not re.match(r"[^@]+@[^@]+\.[^@]+", recipient_email):
            messages.error(request, "Invalid email address.")
            return redirect('mail')

        try:
            #  Sender mail (with custom name if you want)
            sender_email = f"Mystic Warrior <{settings.EMAIL_HOST_USER}>"

            #  Create email
            email = EmailMessage(
                subject,
                message,
                sender_email,
                [recipient_email]
            )

    
            if image:
                email.attach(image.name, image.read(), image.content_type)

        
            res = email.send()
            if res:
                messages.success(request, "✅ Mail sent successfully.")
            else:
                messages.error(request, "❌ Mail not sent.")
        except Exception as e:
            messages.error(request, f"⚠️ An error occurred: {str(e)}")

        return redirect('mail')

    return render(request, 'mail.html', {})
