
from rest_framework import serializers
from .models import InternshipRequest


class StudentSerializer(serializers.Serializer):
    username = serializers.CharField(read_only=True)
    email = serializers.EmailField(read_only=True)
    role = serializers.SerializerMethodField()

    def get_role(self, obj):
        if obj.is_superuser or obj.groups.filter(name="Admin").exists():
            return "ADMIN"
        elif obj.groups.filter(name="Lecturer").exists():
            return "LECTURER"
        return "STUDENT"


class InternshipRequestSerializer(serializers.ModelSerializer):

    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest

        fields = [
            "id",
            "student",
            "company_name",
            "position",
            "start_date",
            "end_date",
            "status",
            "submitted_at",
        ]

        read_only_fields = [
            "id",
            "student",
            "status",
            "submitted_at",
        ]

    def validate(self, attrs):
        start_date = attrs.get(
            "start_date",
            getattr(self.instance, "start_date", None)
        )

        end_date = attrs.get(
            "end_date",
            getattr(self.instance, "end_date", None)
        )

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError({
                "end_date": "End date must be later than start date."
            })

        return attrs
