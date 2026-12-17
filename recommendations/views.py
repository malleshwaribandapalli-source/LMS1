from .services import get_recommended_courses
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Recommendation
from .serializers import RecommendationSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def recommendation_list(request):

    if request.method == 'GET':
        recommendations = Recommendation.objects.all()
        serializer = RecommendationSerializer(recommendations, many=True)
        return Response(serializer.data)

    serializer = RecommendationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'DELETE'])
@permission_classes([IsAuthenticated])
def recommendation_detail(request, pk):

    try:
        recommendation = Recommendation.objects.get(pk=pk)
    except Recommendation.DoesNotExist:
        return Response(
            {"error": "Recommendation not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':
        serializer = RecommendationSerializer(recommendation)
        return Response(serializer.data)

    recommendation.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def personalized_recommendations(request, student_id):

    recommendations = get_recommended_courses(student_id)

    if recommendations is None:
        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    return Response({
        "student_id": student_id,
        "recommendations": recommendations
    }, status=status.HTTP_200_OK)