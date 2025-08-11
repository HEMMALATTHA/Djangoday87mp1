from django.db import models

# Create your models here.
# contacts/models.py
from django.db import models
from django.core.mail import send_mail
from django.conf import settings

class Contact(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # Send email to admin on contact creation
        if not self.pk:  # only send on new contact
            send_mail(
                subject="New Contact Added",
                message=f"A new contact has been added:\n\nName: {self.name}\nEmail: {self.email}\nPhone: {self.phone}",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=True,
            )
        super().save(*args, **kwargs)
