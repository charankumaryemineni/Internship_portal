from django.db import models
from django.conf import settings
from django.utils import timezone

class SystemAuditLog(models.Model):
    """
    Tracks all administrative actions for accountability.
    Requirement: Monitor Activity Logs (Admin Feature 4).
    """
    ACTION_TYPES = (
        ('user_status', 'User Status Change'),
        ('opportunity_mod', 'Opportunity Modification'),
        ('system_config', 'System Configuration Update'),
        ('report_gen', 'Report Generation'),
    )
    
    admin = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='audit_logs')
    action_type = models.CharField(max_length=50, choices=ACTION_TYPES)
    target_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='affected_by_logs')
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "System Audit Logs"
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.admin.username} - {self.action_type} - {self.timestamp.date()}"

class PlacementStatistic(models.Model):
    """
    A snapshot model to store weekly/monthly placement performance.
    Requirement: View Placement Reports (Admin Feature 4).
    """
    batch_year = models.IntegerField(default=2026)
    total_eligible_students = models.IntegerField(default=0)
    total_placed_students = models.IntegerField(default=0)
    highest_package = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    average_package = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    top_recruiter = models.CharField(max_length=255, blank=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Placement Report - Batch {self.batch_year}"

class AdminNotification(models.Model):
    """
    System-wide notifications sent by the Admin.
    Requirement: Manage Notifications (Admin Feature 4).
    """
    TARGET_ROLES = (
        ('all', 'All Users'),
        ('student', 'Students Only'),
        ('recruiter', 'Recruiters Only'),
    )
    
    title = models.CharField(max_length=255)
    message = models.TextField()
    target_role = models.CharField(max_length=20, choices=TARGET_ROLES, default='all')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title