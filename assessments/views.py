from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from django.db import transaction

from .models import (
    Assessment,
    Question,
    Option,
    AssessmentSubmission
)

from .serializers import (
    AssessmentSerializer,
    QuestionSerializer,
    OptionSerializer,
    AssessmentSubmissionSerializer
)


# Assessment List API
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def assessment_list(request):

    if request.method == 'GET':
        assessments = Assessment.objects.all()
        serializer = AssessmentSerializer(assessments, many=True)
        return Response(serializer.data)

    serializer = AssessmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Assessment Detail API
@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def assessment_detail(request, pk):

    try:
        assessment = Assessment.objects.get(pk=pk)
    except Assessment.DoesNotExist:
        return Response(
            {"error": "Assessment not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = AssessmentSerializer(assessment)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = AssessmentSerializer(
            assessment,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    assessment.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# Question List API
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def question_list(request):

    if request.method == 'GET':
        questions = Question.objects.all()
        serializer = QuestionSerializer(questions, many=True)
        return Response(serializer.data)

    serializer = QuestionSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# Option List API
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def option_list(request):

    if request.method == 'GET':
        options = Option.objects.all()
        serializer = OptionSerializer(data=request.data) if request.method == 'POST' else OptionSerializer()

        if request.method == 'GET':
            return Response(
                OptionSerializer(options, many=True).data
            )

    serializer = OptionSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# Assessment Submission API
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def submit_assessment(request):

    serializer = AssessmentSubmissionSerializer(data=request.data)

    if serializer.is_valid():

        assessment = serializer.validated_data['assessment']
        answers = serializer.validated_data['answers']

        # Validate questions and selected options
        for answer in answers:

            question = answer['question']
            selected_option = answer.get('selected_option')

            if question.assessment_id != assessment.id:
                return Response(
                    {"error": "Question does not belong to this assessment."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if selected_option and selected_option.question_id != question.id:
                return Response(
                    {"error": "Selected option does not belong to this question."},
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Create submission and calculate score
        with transaction.atomic():

            submission = serializer.save()

            total_score = 0

            for answer in submission.answers.select_related(
                'question', 'selected_option'
            ):

                if (
                    answer.selected_option
                    and answer.selected_option.is_correct
                ):
                    total_score += answer.question.marks

            submission.score = total_score
            submission.save(update_fields=['score'])

        result_serializer = AssessmentSubmissionSerializer(submission)

        return Response(
            result_serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )