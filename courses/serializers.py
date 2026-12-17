
from rest_framework import serializers
from .models import Course, Student, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student
        fields = '__all__'
        extra_kwargs = {
            'email': {'validators': []},
            'roll_number': {'validators': []}
        }

    def validate_email(self, value):
        student_id = self.instance.id if self.instance else None

        if Student.objects.filter(email=value).exclude(id=student_id).exists():
            raise serializers.ValidationError(
                "This email already belongs to another student."
            )

        return value

    def validate_roll_number(self, value):
        student_id = self.instance.id if self.instance else None

        if Student.objects.filter(roll_number=value).exclude(id=student_id).exists():
            raise serializers.ValidationError(
                "This roll number already belongs to another student."
            )

        return value


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'
