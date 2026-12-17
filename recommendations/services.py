from courses.models import Course, Enrollment, Student


def get_recommended_courses(student_id):

    try:
        student = Student.objects.get(id=student_id)
    except Student.DoesNotExist:
        return None

    # Get the student's completed courses
    completed_enrollments = Enrollment.objects.filter(
        student=student,
        is_completed=True
    ).select_related('course')

    # Identify preferred categories
    preferred_categories = [
        enrollment.course.category
        for enrollment in completed_enrollments
    ]

    # If no completed courses, use enrolled courses
    if not preferred_categories:
        enrolled_courses = Enrollment.objects.filter(
            student=student
        ).select_related('course')

        preferred_categories = [
            enrollment.course.category
            for enrollment in enrolled_courses
        ]

    # Exclude courses already enrolled in
    enrolled_ids = Enrollment.objects.filter(
        student=student
    ).values_list('course_id', flat=True)

    available_courses = Course.objects.exclude(
        id__in=enrolled_ids
    )

    recommendations = []

    for course in available_courses:

        if course.category in preferred_categories:
            score = 90
            reason = (
                f"Recommended because you have studied "
                f"{course.category} courses."
            )
        else:
            score = 50
            reason = "Recommended as a new learning opportunity."

        recommendations.append({
            "course_id": course.id,
            "title": course.title,
            "category": course.category,
            "score": score,
            "reason": reason
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations