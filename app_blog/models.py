from django.db import models

# Create your models here.
class post(models.Model):
    title=models.CharField(max_length=255)
    context=models.TextField()
    status=models.BooleanField(default=False)
    published_date=models.DateTimeField(null=True,blank=True)
    created_date=models.DateTimeField(auto_now_add=True)
    update_date=models.DateTimeField(auto_now=True)
    count_view=models.IntegerField(default=0)
    class Meta:  
        ordering = ['created_date']
    def __str__(self):
        return self.title
    