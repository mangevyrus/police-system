from .models import AuditLog


def create_audit_log(
    user,
    action,
    module,
    details=""
):

    AuditLog.objects.create(
        user=user,
        action=action,
        module=module,
        details=details
    )