from django.urls import path
from django.contrib.auth import views as auth_views # Import built-in auth views
from . import views

urlpatterns = [
    # Existing paths...
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('verify-email/', views.verify_email, name='verify_email'),
    path('password-reset/', views.password_reset_request, name='password_reset'),
    path('logout/', views.logout_view, name='logout'),
    
    # NEW: Password Reset Confirmation Paths
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(template_name='accounts/password_reset_confirm.html'), 
         name='password_reset_confirm'),
    
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'), 
         name='password_reset_complete'),
     path('password-reset-complete/', 
          auth_views.PasswordResetCompleteView.as_view(template_name='accounts/password_reset_complete.html'), 
          name='password_reset_complete'),
     path('dashboard-redirect/', views.dashboard_redirect, name='dashboard_redirect'),
]