from django.db import models
from django.utils import timezone


class Task(models.Model):

    title = models.CharField(max_length=200)

    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    @property
    def execution_time(self):

        if self.completed_at:

            diff = self.completed_at - self.created_at

            total_seconds = int(
                diff.total_seconds()
            )

            hours = total_seconds // 3600

            minutes = (
                total_seconds % 3600
            ) // 60

            seconds = total_seconds % 60

            return (
                f"{hours} ч "
                f"{minutes} мин "
                f"{seconds} сек"
            )

        return "Не выполнено"

    def complete_task(self):

        self.is_completed = True

        self.completed_at = timezone.now()

        self.save()

    def __str__(self):

        return self.title