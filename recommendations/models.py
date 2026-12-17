from django.db import models


class Recommendation(models.Model):
    student = models.ForeignKey(
        'courses.Student',
        on_delete=models.CASCADE,
        related_name='recommendations'
    )

    course = models.ForeignKey(
        'courses.Course',
        on_delete=models.CASCADE,
        related_name='recommendations'
    )

    reason = models.TextField(blank=True)

    score = models.FloatField(default=0.0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.name} - {self.course.title}"