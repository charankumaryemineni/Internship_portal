from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.db.models import Count, Avg, Q
from django.contrib.auth import get_user_model
from student.models import Application, StudentProfile
from recruiter.models import Opportunity, RecruiterProfile
from .models import SystemAuditLog, PlacementStatistic, AdminNotification

User = get_user_model()

# Security Decorator: Strictly Academic & B.Tech Level
def is_admin(user):
    return user.is_authenticated and (user.is_superuser or user.role == 'admin')

@user_passes_test(is_admin)
def admin_dashboard(request):
    """
    Feature 4: Dashboard Overview Cards.
    Aggregates data across Student and Recruiter modules for a system-wide snapshot.
    """
    # Real-time Count Metrics (General Feature 5)
    total_students = User.objects.filter(role='student').count()
    total_recruiters = User.objects.filter(role='recruiter').count()
    total_jobs = Opportunity.objects.filter(is_active=True).count()
    total_apps = Application.objects.count()

    # AI Performance Insights
    avg_ai_score = Application.objects.aggregate(Avg('ai_score'))['ai_score__avg'] or 0
    
    # Selection Statistics
    selected_count = Application.objects.filter(status='selected').count()
    selection_rate = (selected_count / total_apps * 100) if total_apps > 0 else 0

    context = {
        'total_students': total_students,
        'total_recruiters': total_recruiters,
        'total_jobs': total_jobs,
        'total_apps': total_apps,
        'avg_ai_score': round(avg_ai_score, 1),
        'selection_rate': round(selection_rate, 1),
        'recent_users': User.objects.all().order_by('-date_joined')[:5],
        'pending_approvals': User.objects.filter(role='recruiter', is_active=False).count(),
    }
    return render(request, 'adminpanel/dashboard.html', context)

@user_passes_test(is_admin)
def manage_users(request):
    """
    Feature 4: Manage Students & Recruiters.
    Provides a master list with filtering capabilities.
    """
    role_filter = request.GET.get('role', 'all')
    if role_filter == 'student':
        users = User.objects.filter(role='student')
    elif role_filter == 'recruiter':
        users = User.objects.filter(role='recruiter')
    else:
        users = User.objects.exclude(role='admin')

    return render(request, 'adminpanel/manage_users.html', {
        'users': users,
        'role_filter': role_filter
    })

@user_passes_test(is_admin)
def toggle_user_status(request, user_id, action):
    """
    Feature 4: Approve / Suspend Users.
    Essential for maintaining platform quality.
    """
    target_user = get_object_or_404(User, id=user_id)
    
    if action == 'approve':
        target_user.is_active = True
        msg = f"User {target_user.email} has been approved."
    elif action == 'suspend':
        target_user.is_active = False
        msg = f"User {target_user.email} has been suspended."
    
    target_user.save()
    
    # Log the action (Audit Logs requirement)
    SystemAuditLog.objects.create(
        admin=request.user,
        action_type='user_status',
        target_user=target_user,
        description=msg,
        ip_address=request.META.get('REMOTE_ADDR')
    )
    
    messages.success(request, msg)
    return redirect('manage_users')

@user_passes_test(is_admin)
def system_reports(request):
    """
    Feature 4: View System Reports & Application Statistics.
    """
    # Breakdown of applications by status
    stats = Application.objects.values('status').annotate(total=Count('status'))
    
    # Top Recruiters by Posting Count
    top_recruiters = RecruiterProfile.objects.annotate(
        num_posts=Count('opportunities')
    ).order_by('-num_posts')[:5]

    return render(request, 'adminpanel/reports.html', {
        'status_stats': stats,
        'top_recruiters': top_recruiters
    })

@user_passes_test(is_admin)
def view_logs(request):
    """
    Feature 4: Monitor Activity Logs.
    """
    logs = SystemAuditLog.objects.all()
    return render(request, 'adminpanel/logs.html', {'logs': logs})