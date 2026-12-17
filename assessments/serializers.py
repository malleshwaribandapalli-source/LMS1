from rest_framework import serializers
from .models import (
    Assessment,
    Question,
    Option,
    AssessmentSubmission,
    StudentAnswer
)


class AssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assessment
        fields = '__all__'


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'


class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = '__all__'


class StudentAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAnswer
        fields = [
            'id',
            'question',
            'selected_option',
            'answer_text'
        ]


class AssessmentSubmissionSerializer(serializers.ModelSerializer):
    answers = StudentAnswerSerializer(many=True)

    class Meta:
        model = AssessmentSubmission
        fields = [
            'id',
            'student',
            'assessment',
            'score',
            'submitted_at',
            'answers'
        ]
        read_only_fields = ['score', 'submitted_at']

    def create(self, validated_data):
        answers_data = validated_data.pop('answers')

        submission = AssessmentSubmission.objects.create(
            **validated_data
        )

        for answer_data in answers_data:
            StudentAnswer.objects.create(
                submission=submission,
                **answer_data
            )

        return submission