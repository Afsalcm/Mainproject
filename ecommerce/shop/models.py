from django.db import models

# Create your models here.
class category(models.Model):
    name=models.CharField(max_length=30)
    image=models.ImageField(upload_to='category')
    description=models.TextField()

    def __str__(self):
        return self.name

class product(models.Model):
        name = models.CharField(max_length=30)
        image = models.ImageField(upload_to='category')
        description = models.TextField()
        price=models.IntegerField()
        stock=models.IntegerField()
        available=models.BooleanField(default=True)
        category=models.ForeignKey(category,on_delete=models.CASCADE,related_name='products')
        created=models.DateTimeField(auto_now_add=True)
        updated=models.DateTimeField(auto_now=True)

        def __str__(self):
            return self.name

