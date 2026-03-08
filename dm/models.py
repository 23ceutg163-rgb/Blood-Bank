from django.db import models
from django.contrib.auth.models import User
from datetime import date

class Profile(models.Model):
    USER_TYPES = [
        ('donor', 'Donor'),
        ('recipient', 'Recipient'),
        ('staff', 'Staff'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=USER_TYPES)

    def __str__(self):
        return self.user.username

    class Meta:
        abstract = True  
        
class Donor(Profile):
    name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    donation_availability = models.BooleanField(default=True)
    date_of_birth = models.DateField(null=True, blank=True)
    blood_type = models.CharField(max_length=3, blank=True, help_text="Blood type (e.g., O+, A-)")
    last_donation_date = models.DateField(null=True, blank=True)
    health_conditions = models.TextField(blank=True, help_text="Any relevant health conditions")

    def calculate_age(self):
        if self.date_of_birth:
            today = date.today()
            return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return None

    def __str__(self):
        return f"Donor: {self.user.username}"

class Recipient(Profile):
    name = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    medical_condition = models.CharField(max_length=100, blank=True)
    blood_group = models.CharField(max_length=5, blank=True)

    def __str__(self):
        return f"Recipient: {self.user.username}"

class Staff(Profile):
    contact_number = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=50)
    shift = models.CharField(max_length=20, choices=[('morning', 'Morning'), ('evening', 'Evening'), ('night', 'Night')])

    def __str__(self):
        return f"Staff: {self.user.username}"

class BloodBank(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    contact_number = models.CharField(max_length=15)
    email = models.EmailField()
    blood_types_available = models.CharField(max_length=255)  
    description = models.TextField()

    def __str__(self):
        return self.name

class Appointment(models.Model):
    blood_bank = models.ForeignKey(BloodBank, on_delete=models.CASCADE)
    profile = models.ForeignKey(Donor, on_delete=models.CASCADE)
    appointment_date = models.DateTimeField()
    message = models.TextField(blank=True)

    def __str__(self):
        return f"Appointment for {self.profile.username} at {self.blood_bank.name} on {self.appointment_date}"

class Request(models.Model):
    blood_CHOICES = [
        ('A+', 'A+'),('A-', 'A-'),
        ('O+', 'O+'),('O-', 'O-'),
        ('B+', 'B+'),('B-', 'B-'),
        ('AB+', 'AB+'),('AB-', 'AB-'),     
    ] 
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    ]
    
    recipient = models.ForeignKey(Recipient, on_delete=models.CASCADE)  
    blood_type_required = models.CharField(choices=blood_CHOICES, max_length=5, blank=True) 
    quantity_needed = models.PositiveIntegerField(default=1)  
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')  
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)  
    additional_notes = models.TextField(blank=True)  

    def __str__(self):
        return f"Request from {self.recipient.user.username} - {self.blood_type_required} ({self.status})"
    
    class Meta:
        ordering = ['-created_at']  

class BloodDonation(models.Model):
    donor_name = models.CharField(max_length=100)
    donation_date = models.DateField()
    staff = models.ForeignKey(Staff, related_name='donations', on_delete=models.SET_NULL, null=True)
    blood_type = models.CharField(max_length=5)

    def __str__(self):
        return f"{self.donor_name} - {self.blood_type}"

class BloodInventory(models.Model):
    blood_type = models.CharField(max_length=5)
    quantity = models.IntegerField()
    expiry_date = models.DateField()
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.blood_type} - {self.quantity} units"