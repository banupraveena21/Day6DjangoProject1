from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=300)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    author = models.ForeignKey(Author, related_name='books', on_delete=models.CASCADE)
    categories = models.ManyToManyField(Category, related_name='books')

    def __str__(self):
        return self.title

