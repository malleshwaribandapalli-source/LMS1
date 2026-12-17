from django.test import TestCase
from courses.models import Course
from .models import Assessment, Question, Option


class AssessmentModelTest(TestCase):

    def setUp(self):
        self.course = Course.objects.create(
            title="Python Programming",
            description="Learn Python",
            instructor="LMS Admin",
            duration=8
        )

    def test_assessment_creation(self):
        assessment = Assessment.objects.create(
            course=self.course,
            title="Python Test",
            description="Basic Python assessment",
            total_marks=100,
            passing_marks=40
        )

        self.assertEqual(assessment.title, "Python Test")

    def test_question_creation(self):
        assessment = Assessment.objects.create(
            course=self.course,
            title="Python Test"
        )

        question = Question.objects.create(
            assessment=assessment,
            question_text="What is Python?",
            question_type="MCQ",
            marks=5
        )

        self.assertEqual(question.marks, 5)

    def test_option_creation(self):
        assessment = Assessment.objects.create(
            course=self.course,
            title="Python Test"
        )

        question = Question.objects.create(
            assessment=assessment,
            question_text="What is Python?"
        )

        option = Option.objects.create(
            question=question,
            option_text="Programming Language",
            is_correct=True
        )

        self.assertTrue(option.is_correct)