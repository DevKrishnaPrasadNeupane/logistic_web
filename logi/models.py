from django.db import models

class Slider(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='main-slider/')
    button_text = models.CharField(max_length=50, default='LEARN MORE')
    button_link = models.URLField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0, help_text="Order of appearance in slider")

    class Meta:
        ordering = ['order']
        verbose_name = 'Main Slider'
        verbose_name_plural = 'Main Sliders'

    def __str__(self):
        return self.title



class FleetImage(models.Model):
    title = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='fleet-gallery/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"FleetImage {self.id}"
