from django.urls import path
from . import views
from .views import donor_dashboard,recipient_dashboard,staff_dashboard, search_blood_banks, book_appointment, appointment_success
from .views import home, register, user_login, user_logout, profile_view, profile_update, create_request, request_list, all_request_list

urlpatterns = [
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('donor-dashboard/',donor_dashboard, name='donor_dashboard'),
    path('staff-dashboard/',staff_dashboard, name='staff_dashboard'),
    path('recipient_dashboard/',recipient_dashboard, name='recipient_dashboard'),
    path('view/', profile_view, name='profile_view'),
    path('update/', profile_update, name='profile_update'),
    path('search/', search_blood_banks, name='search_blood_banks'),
    path('book_appointment/<int:blood_bank_id>/', book_appointment, name='book_appointment'),
    path('appointment_success/', appointment_success, name='appointment_success'),
    path('create_request/', create_request, name='create_request'),
    path('my_requests/', request_list, name='request_list'),
    path('all_my_requests/', all_request_list, name='all_request_list'),
    path('request/<int:request_id>/update/', views.update_request_status, name='update_request_status'),
    path('d_list', views.blood_donations_list, name='blood_donations_list'),
    path('add_donation/', views.add_blood_donation, name='add_blood_donation'),
    path('inventory/', views.blood_inventory_list, name='blood_inventory_list'),
    path('add_inventory/', views.add_blood_inventory, name='add_blood_inventory'),
    path('update_inventory/<int:pk>/', views.update_blood_inventory, name='update_blood_inventory'),
    path('blood_donation/', views.available_blood_donations, name='available_blood_donations'),
]
