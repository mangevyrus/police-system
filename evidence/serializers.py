from rest_framework import serializers
from .models import Evidence


class EvidenceSerializer(serializers.ModelSerializer):

    custody_history = serializers.SerializerMethodField()

    class Meta:
        model = Evidence
        fields = '__all__'

    def get_custody_history(self, obj):

        return [
            {
                "action": log.action,
                "performed_by": (
                    log.performed_by.username
                    if log.performed_by else None
                ),
                "date": log.action_date
            }
            for log in obj.custody_logs.all()
        ]