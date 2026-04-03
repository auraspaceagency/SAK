from django.db import models

class Event(models.Model):
    title = models.CharField("कार्यक्रम नाव", max_length=200)
    description = models.TextField("वर्णन", blank=True)

    event_date = models.DateField("दिनांक")
    event_time = models.TimeField("वेळ", null=True, blank=True)
    is_upcoming = models.BooleanField(default=True)  # Add this to your Event model
    venue = models.CharField("ठिकाण", max_length=255)

    banner = models.ImageField(
        upload_to="events/",
        null=True,
        blank=True
    )

    is_active = models.BooleanField("प्रकाशित आहे का?", default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-event_date"]
        verbose_name = "कार्यक्रम"
        verbose_name_plural = "कार्यक्रम"

    def __str__(self):
        return f"{self.title} ({self.event_date})"
