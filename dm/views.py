from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from .forms import CustomUserCreationForm, LoginForm, RequestForm
from .models import Donor, Recipient, Staff,Profile,Appointment, BloodBank, Request
from .forms import DonorProfileForm, RecipientProfileForm, StaffProfileForm, AppointmentForm
from .models import BloodDonation, BloodInventory, Staff
from .forms import BloodDonationForm, BloodInventoryForm
from .forms import RequestStatusUpdateForm

def home(request):
    return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            
            user_type = form.cleaned_data['user_type']
            
            if user_type == 'donor':
                Donor.objects.create(user=user, user_type=user_type)
            elif user_type == 'recipient':
                Recipient.objects.create(user=user, user_type=user_type)
            elif user_type == 'staff':
                Staff.objects.create(user=user, user_type=user_type)

            messages.success(request, "Registration successful. Please log in.")
            login(request, user)
            
            if user_type == 'donor':
                return redirect('donor_dashboard')
            elif user_type == 'recipient':
                return redirect('recipient_dashboard')
            elif user_type == 'staff':
                return redirect('staff_dashboard')
    else:
        form = CustomUserCreationForm()

    return render(request, 'register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                
                user_profile = getattr(user, 'donor', None) or getattr(user, 'recipient', None) or getattr(user, 'staff', None)

                if user_profile:
                    user_type = user_profile.user_type
                    if user_type == 'donor' or user_type == 'Donor':
                        return redirect('donor_dashboard')
                    elif user_type == 'recipient':
                        return redirect('recipient_dashboard')
                    elif user_type == 'staff':
                        return redirect('staff_dashboard')
                else:
                    return render(request, 'login.html', {'error': 'Profile not found for the user'})
            else:
                return render(request, 'login.html', {'error': 'Invalid username or password'})
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect('home')


@login_required
def donor_dashboard(request):
    donor = Donor.objects.get(user = request.user)
    return render(request, 'donor_dashboard.html', {'donor': donor})

@login_required
def recipient_dashboard(request):
    recipient = Recipient.objects.get(user = request.user)
    return render(request, 'recipient_dashboard.html', {'recipient': recipient})

@login_required
def staff_dashboard(request):
    staff = Staff.objects.get(user = request.user)
    return render(request, 'staff_dashboard.html', {'staff': staff})


@login_required
def profile_view(request):
    try:
        if request.user.donor:
            donor = request.user.donor
            return render(request, 'profile_view.html', {'donor': donor})
    except Donor.DoesNotExist:
        pass
    
    try:
        if request.user.recipient:
            recipient = request.user.recipient
            return render(request, 'profile_view.html', {'recipient': recipient})
    except Recipient.DoesNotExist:
        pass
    
    try:
        if request.user.staff:
            staff = request.user.staff
            return render(request, 'profile_view.html', {'staff': staff})
    except Staff.DoesNotExist:
        pass
    
    return render(request, 'profile_view.html', {'error': 'Profile not found for this user'})

@login_required
def profile_update(request):
    form = None  # Initialize form to avoid UnboundLocalError

    try:
        if request.user.donor:
            donor = request.user.donor
            form = DonorProfileForm(request.POST or None, instance=donor)
    except Donor.DoesNotExist:
        donor = None

    try:
        if request.user.recipient:
            recipient = request.user.recipient
            form = RecipientProfileForm(request.POST or None, instance=recipient)
    except Recipient.DoesNotExist:
        recipient = None

    try:
        if request.user.staff:
            staff = request.user.staff
            form = StaffProfileForm(request.POST or None, instance=staff)
    except Staff.DoesNotExist:
        staff = None

    if form:  
        if form.is_valid():
            form.save()
            return redirect('profile_view')  
        return render(request, 'profile_update.html', {'form': form})

    return render(request, 'profile_update.html', {'error': 'No profile found to update.'})

@login_required
def search_blood_banks(request):
    query = request.GET.get('q', '')
    blood_banks = BloodBank.objects.all()

    if query:
        blood_banks = blood_banks.filter(name__icontains=query)

    return render(request, 'search_blood_banks.html', {'blood_banks': blood_banks, 'query': query})

@login_required
def book_appointment(request, blood_bank_id):
    blood_bank = get_object_or_404(BloodBank, id=blood_bank_id)
    profile = Donor.objects.get(user = request.user)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.blood_bank = blood_bank
            appointment.profile = profile
            appointment.save()
            return redirect('search_blood_banks') 
    else:
        form = AppointmentForm()

    return render(request, 'book_appointment.html', {'form': form, 'blood_bank': blood_bank, 'profile' : profile})


@login_required
def appointment_success(request):
    app = Appointment.objects.all()
    return render(request, 'appointment_success.html', {'app' : app})

@login_required
def create_request(request):
    if request.method == 'POST':
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            recipients = Recipient.objects.get(user=request.user)
            req.recipient = recipients 
            req.save()
            return redirect('request_list')  
    else:
        form = RequestForm()

    return render(request, 'create_request.html', {'form': form})

@login_required
def request_list(request):
    recipients = Recipient.objects.get(user=request.user)
    requests = Request.objects.filter(recipient=recipients)
    return render(request, 'request_list.html', {'requests': requests})

@login_required
def all_request_list(request):
    requests = Request.objects.all()
    return render(request, 'all_request.html', {'requests': requests})


@login_required
def blood_donations_list(request):
    donations = BloodDonation.objects.all()
    return render(request, 'blood_donations_list.html', {'donations': donations})

@login_required
def add_blood_donation(request):
    if request.method == 'POST':
        form = BloodDonationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blood_donations_list')
    else:
        form = BloodDonationForm()
    return render(request, 'add_blood_donation.html', {'form': form})

@login_required
def blood_inventory_list(request):
    inventory = BloodInventory.objects.all()
    return render(request, 'blood_inventory_list.html', {'inventory': inventory})

@login_required
def add_blood_inventory(request):
    if request.method == 'POST':
        form = BloodInventoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blood_inventory_list')
    else:
        form = BloodInventoryForm()
    return render(request, 'add_blood_inventory.html', {'form': form})

@login_required
def update_blood_inventory(request, pk):
    inventory = get_object_or_404(BloodInventory, pk=pk)
    if request.method == 'POST':
        form = BloodInventoryForm(request.POST, instance=inventory)
        if form.is_valid():
            form.save()
            return redirect('blood_inventory_list')
    else:
        form = BloodInventoryForm(instance=inventory)
    return render(request, 'add_blood_inventory.html', {'form': form})

@login_required
def available_blood_donations(request):
    blood_inventory = BloodInventory.objects.all()
    return render(request, 'blood_inventory.html', {'blood_inventory': blood_inventory})


@login_required
def update_request_status(request, request_id):
    blood_request = get_object_or_404(Request, id=request_id)
    if request.method == 'POST':
        form = RequestStatusUpdateForm(request.POST, instance=blood_request)
        if form.is_valid():
            form.save()
            return redirect('all_request_list')  # Redirect to the list of all requests
    else:
        form = RequestStatusUpdateForm(instance=blood_request)
    return render(request, 'update_request_status.html', {'form': form, 'blood_request': blood_request})