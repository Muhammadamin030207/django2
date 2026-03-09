from django.db import models
from slugify import slugify

class Blog(models.Model):
    title = models.CharField(max_length=255, verbose_name="Sarlavha", )
    content = models.TextField(verbose_name="Tavsif")

    slug = models.CharField(max_length=255, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
   

    def save(self, *args, **kwargs):
        self.slug = str(self.id) + slugify(self.title)
        super(Blog, self).save(*args, **kwargs)
    def __str__(self):
        return self.title
