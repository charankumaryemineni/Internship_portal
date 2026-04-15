from django.urls import path
from . import views

urlpatterns = [
    # 1️⃣ Admin Dashboard (Metric Cards & System Overview)
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    # 2️⃣ User Management (Student & Recruiter Master Lists)
    path('users/', views.manage_users, name='manage_users'),
    
    # 3️⃣ Account Controls (Approve/Suspend Logic)
    # action can be 'approve' or 'suspend'
    path('users/status/<int:user_id>/<str:action>/', views.toggle_user_status, name='toggle_user_status'),
    
    # 4️⃣ Analytical Reports (Placement Statistics & Application Trends)
    path('reports/', views.system_reports, name='admin_reports'),
    
    # 5️⃣ System Audit (Monitoring Admin Activity Logs)
    path('activity-logs/', views.view_logs, name='system_logs'),
]