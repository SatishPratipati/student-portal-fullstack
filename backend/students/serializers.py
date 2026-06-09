from rest_framework import serializers
from .models import Student, Marks, Attendance


class StudentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Student

        fields = [
            'id',
            'name',
            'email',
            'course',
            'password'
        ]

        extra_kwargs = {

            'password': {
                'write_only': True
            }

        }

class MarksSerializer(serializers.ModelSerializer):

    class Meta:
        model = Marks
        fields = '__all__'

class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:

        model = Attendance

        fields = '__all__'