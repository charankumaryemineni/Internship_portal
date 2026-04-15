import random
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm

from .models import User
from recruiter.models import RecruiterProfile
from student.models import StudentProfile


def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        role = request.POST.get('role')
        password = request.POST.get('password')
        otp = str(random.randint(100000, 999999))

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('signup')

        # Check if first user (auto admin)
        is_first_user = User.objects.count() == 0

        user = User.objects.create_user(
            username=email.split('@')[0],
            email=email,
            password=password,
            role='admin' if is_first_user else role,
            otp=None if is_first_user else otp,
            is_email_verified=True if is_first_user else False
        )

        # ---------- ADMIN HANDLING ----------
        if is_first_user:
            user.is_staff = True
            user.is_superuser = True
            user.save()
            messages.success(request, "Admin account created successfully. Please login.")
            return redirect('login')

        # ---------- CREATE ROLE PROFILE (FIXES YOUR 404) ----------
        if user.role == 'recruiter':
            RecruiterProfile.objects.get_or_create(user=user)
        elif user.role == 'student':
            StudentProfile.objects.get_or_create(user=user)

        # ---------- SEND OTP ----------
        send_mail(
            'Verify Your Account',
            f'Your verification code is {otp}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )

        request.session['unverified_user_email'] = email
        messages.info(request, "Please check your email for the OTP.")
        return redirect('verify_email')

    return render(request, 'accounts/signup.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Using username=email (your current auth setup)
        user = authenticate(request, username=email, password=password)

        if user is not None:
            if user.is_email_verified:
                login(request, user)
                messages.success(request, "Welcome back!")
                return redirect('dashboard_redirect')
            else:
                request.session['unverified_user_email'] = user.email
                messages.warning(request, "Please verify your email first.")
                return redirect('verify_email')
        else:
            messages.error(request, "Invalid credentials.")

    return render(request, 'accounts/login.html')


def verify_email(request):
    email = request.session.get('unverified_user_email')
    if not email:
        return redirect('signup')

    if request.method == 'POST':
        otp_entered = request.POST.get('otp')
        try:
            user = User.objects.get(email=email)
            if user.otp == otp_entered:
                user.is_email_verified = True
                user.otp = None
                user.save()
                messages.success(request, "Account verified! Please login.")
                return redirect('login')
            else:
                messages.error(request, "Invalid OTP.")
        except User.DoesNotExist:
            return redirect('signup')

    return render(request, 'accounts/verify_email.html')


def dashboard_redirect(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.user.is_superuser or request.user.is_staff or request.user.role == 'admin':
        return redirect('admin_dashboard')

    elif request.user.role == 'recruiter':
        return redirect('recruiter_dashboard')

    elif request.user.role == 'student':
        return redirect('student_dashboard')

    return redirect('login')


def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


def password_reset_request(request):
    if request.method == "POST":
        password_reset_form = PasswordResetForm(request.POST)
        if password_reset_form.is_valid():
            password_reset_form.save(
                request=request,
                use_https=request.is_secure(),
                email_template_name='accounts/password_reset_email.html'
            )
            messages.success(request, "Password reset instructions sent to your email.")
            return redirect('login')
    else:
        password_reset_form = PasswordResetForm()

    return render(request, "accounts/password_reset.html", {"form": password_reset_form})


def password_update(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = SetPasswordForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password updated successfully!')
            return redirect('dashboard_redirect')
    else:
        form = SetPasswordForm(request.user)

    return render(request, 'accounts/password_update.html', {'form': form})


class CustomPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update({
            'class': 'w-full p-4 bg-slate-50 border border-gray-200 rounded-xl focus:ring-2 focus:ring-blue-900 outline-none',
            'placeholder': 'Enter your registered email'
        })