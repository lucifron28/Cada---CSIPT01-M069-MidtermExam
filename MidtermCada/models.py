from django.db import models

# Create your models here.
class Professor(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Course(models.Model):
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    course_code = models.CharField(max_length=10)
    course_name = models.CharField(max_length=100)
    credits = models.IntegerField() 
    amount_per_credits = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.course_name
    

class Assignment(models.Model):
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    description = models.TextField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title