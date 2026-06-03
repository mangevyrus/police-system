from rest_framework import serializers

from .models import CustodyLog


class CustodyLogSerializer(
    serializers.ModelSerializer
):

    performed_by_name = (
        serializers.SerializerMethodField()
    )

    received_by_name = (
        serializers.SerializerMethodField()
    )

    evidence_number = (
        serializers.SerializerMethodField()
    )

    class Meta:

        model = CustodyLog

        fields = "__all__"

    def get_performed_by_name(
        self,
        obj
    ):

        if obj.performed_by:
            return obj.performed_by.username

        return None

    def get_received_by_name(
        self,
        obj
    ):

        if obj.received_by:
            return obj.received_by.username

        return None

    def get_evidence_number(
        self,
        obj
    ):

        if obj.evidence:
            return obj.evidence.evidence_number

        return None