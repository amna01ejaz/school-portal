from django.db import models

class Student(models.Model):
    reg_no = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100)
    cgpa = models.DecimalField(max_digits=3, decimal_places=2)