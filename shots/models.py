from django.db import models


class Shot(models.Model):
    title = models.CharField(max_length=200)
    designer = models.CharField(max_length=100)
    image_url = models.URLField()
    likes = models.IntegerField(default=0)

    def __str__(self):
        return self.title