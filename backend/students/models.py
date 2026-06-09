from django.db import models

class Student(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Marks(models.Model):

    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks = models.IntegerField()

    def __str__(self):
        return self.subject
    


    
class Attendance(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    total_classes = models.IntegerField()

    attended_classes = models.IntegerField()


    def __str__(self):

        return self.student.name


