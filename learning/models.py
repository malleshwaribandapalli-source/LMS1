from django.db import models
from courses.models import Course


class LearningContent(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='learning_contents'
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    content_type = models.CharField(max_length=50)
    content_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title