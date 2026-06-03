from rest_framework import serializers
from .models import AuditLog


class AuditLogSerializer(
    serializers.ModelSerializer
):

    user_name = (
        serializers.SerializerMethodField()
    )

    class Meta:

        model = AuditLog

        fields = "__all__"

    def get_user_name(
        self,
        obj
    ):

        if obj.user:
            return obj.user.username

        return None
    
