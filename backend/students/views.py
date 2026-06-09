from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


from .models import Student, Marks, Attendance
from .serializers import (
    StudentSerializer,
    MarksSerializer,
    AttendanceSerializer
)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_students(request):

    students = Student.objects.all()

    serializer = StudentSerializer(students, many=True)

    return Response(serializer.data)


@api_view(['POST'])
def add_student(request):

    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['DELETE'])
def delete_student(request, id):

    try:
        student = Student.objects.get(id=id)

    except Student.DoesNotExist:

        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    student.delete()

    return Response(
        {"message": "Student deleted successfully"},
        status=status.HTTP_200_OK
    )

@api_view(['PUT'])
def update_student(request, id):

    try:
        student = Student.objects.get(id=id)

    except Student.DoesNotExist:

        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )


    serializer = StudentSerializer(
        student,
        data=request.data
    )

@api_view(['POST'])
def student_login(request):

    email = request.data.get('email')
    password = request.data.get('password')


    try:

        student = Student.objects.get(
            email=email,
            password=password
        )

        serializer = StudentSerializer(student)

        return Response({
            "message": "Login successful",
            "student": serializer.data
        })


    except Student.DoesNotExist:

        return Response(
            {
                "message": "Invalid email or password"
            },
            status=status.HTTP_401_UNAUTHORIZED
        )
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_marks(request,id):

    marks = Marks.objects.filter(student=id)

    serializer = MarksSerializer(
        marks,
        many=True
    )

    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_attendance(request,id):

    attendance = Attendance.objects.filter(
        student=id
    )


    serializer = AttendanceSerializer(
        attendance,
        many=True
    )


    return Response(serializer.data)


    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data)


    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )