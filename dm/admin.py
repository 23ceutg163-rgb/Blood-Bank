from django.contrib import admin
from .models import BloodBank, Appointment, Staff, BloodDonation, BloodInventory, Request, Donor, Recipient

admin.site.register(Donor)
admin.site.register(Recipient)
admin.site.register(BloodBank)
admin.site.register(Appointment)
admin.site.register(Staff)
admin.site.register(BloodDonation)
admin.site.register(BloodInventory)
admin.site.register(Request)



