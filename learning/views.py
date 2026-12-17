from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import LearningContent
from .serializers import LearningContentSerializer

from courses.models import Enrollment, Student
from courses.permissions import IsAdminOrTeacherOrReadOnly


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def learning_home(request):
    return Response({
        "message": "Learning Module API is working successfully!"
    })


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsAdminOrTeacherOrReadOnly])
def learning_content_list(request):

    if request.method == 'GET':
        contents = LearningContent.objects.all()
        serializer = LearningContentSerializer(contents, many=True)
        return Response(serializer.data)

    serializer = LearningContentSerializer(data=request.data)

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


@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def learning_progress(request, pk):

    try:
        enrollment = Enrollment.objects.get(pk=pk)
    except Enrollment.DoesNotExist:
        return Response(
            {"error": "Enrollment not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        return Response({
            "enrollment_id": enrollment.id,
            "student": enrollment.student_id,
            "course": enrollment.course_id,
            "progress": enrollment.progress,
            "is_completed": enrollment.is_completed
        })

    progress = request.data.get('progress')

    if progress is None:
        return Response(
            {"error": "Progress is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        progress = int(progress)
    except (ValueError, TypeError):
        return Response(
            {"error": "Progress must be a number"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if progress < 0 or progress > 100:
        return Response(
            {"error": "Progress must be between 0 and 100"},
            status=status.HTTP_400_BAD_REQUEST
        )

    enrollment.progress = progress
    enrollment.is_completed = (progress == 100)
    enrollment.save()

    return Response({
        "message": "Learning progress updated successfully!",
        "enrollment_id": enrollment.id,
        "progress": enrollment.progress,
        "is_completed": enrollment.is_completed
    })


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def learning_dashboard(request):

    student_id = request.query_params.get('student_id')

    if not student_id:
        return Response(
            {"error": "student_id is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        student_id = int(student_id)
    except ValueError:
        return Response(
            {"error": "student_id must be a number"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not Student.objects.filter(id=student_id).exists():
        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    enrollments = Enrollment.objects.filter(
        student_id=student_id
    ).select_related('course')

    total_courses = enrollments.count()

    completed_courses = enrollments.filter(
        is_completed=True
    ).count()

    in_progress_courses = enrollments.filter(
        is_completed=False
    ).count()

    if total_courses > 0:
        overall_progress = round(
            sum(item.progress for item in enrollments) / total_courses,
            2
        )
    else:
        overall_progress = 0

    course_details = []

    for item in enrollments:
        course_details.append({
            "enrollment_id": item.id,
            "course_id": item.course.id,
            "course_title": item.course.title,
            "progress": item.progress,
            "is_completed": item.is_completed
        })

    return Response({
        "student_id": student_id,
        "total_enrolled_courses": total_courses,
        "completed_courses": completed_courses,
        "in_progress_courses": in_progress_courses,
        "overall_progress": overall_progress,
        "courses": course_details
    })