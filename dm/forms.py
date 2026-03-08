from django import forms
from django.contrib.auth.models import User
from .models import Profile
from .models import Donor, Recipient, Staff, Appointment, Request
from .models import BloodDonation, BloodInventory


class CustomUserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)
    user_type = forms.ChoiceField(choices=Profile.USER_TYPES, label="User Type")

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'user_type']

    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match")
        return password2

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)


class DonorProfileForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ['name', 'contact_number', 'address', 'age', 'date_of_birth','blood_type', 'last_donation_date', 'health_conditions', 'donation_availability']
    
    date_of_birth = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}), required=False)

class RecipientProfileForm(forms.ModelForm):
    class Meta:
        model = Recipient
        fields = ['name', 'medical_condition', 'blood_group', 'contact_number', 'address', 'age', 'date_of_birth']
    
class StaffProfileForm(forms.ModelForm):
    class Meta:
        model = Staff
        fields = ['name', 'role', 'shift', 'age', 'contact_number', 'address']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['user_type']  

    user_type = forms.ChoiceField(choices=Profile.USER_TYPES, label="User Type")


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'message']
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }



class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['blood_type_required', 'quantity_needed', 'additional_notes']
        widgets = {
            'additional_notes': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['blood_type_required'].required = True
        self.fields['quantity_needed'].required = True
        self.fields['additional_notes'].required = False


class BloodDonationForm(forms.ModelForm):
    class Meta:
        model = BloodDonation
        fields = ['donor_name', 'donation_date', 'staff', 'blood_type']

class BloodInventoryForm(forms.ModelForm):
    class Meta:
        model = BloodInventory
        fields = ['blood_type', 'quantity', 'expiry_date']

class RequestStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['status']