from rest_framework import serializers
from .models import Case


class CaseSerializer(serializers.ModelSerializer):

    investigator_name = serializers.SerializerMethodField()

    class Meta:
        model = Case

        fields = '__all__'

    def get_investigator_name(self, obj):

        if obj.investigator:
            return obj.investigator.username

        return None