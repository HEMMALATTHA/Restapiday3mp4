from rest_framework import serializers
from .models import LeaveRequest

class LeaveRequestSerializer(serializers.ModelSerializer):
    employee = serializers.ReadOnlyField(source="employee.username")

    class Meta:
        model = LeaveRequest
        fields = ["id", "employee", "start_date", "end_date", "reason", "status", "created_at"]
        read_only_fields = ["status", "created_at"]

    def validate(self, attrs):
        if attrs["end_date"] < attrs["start_date"]:
            raise serializers.ValidationError("end_date cannot be before start_date.")
        return attrs

    def create(self, validated_data):
        validated_data["employee"] = self.context["request"].user
        return super().create(validated_data)
