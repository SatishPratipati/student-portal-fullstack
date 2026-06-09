from django.urls import path
from .views import (
    get_students,
    add_student,
    delete_student,
    update_student,
    student_login,
    get_marks,
    get_attendance
)

urlpatterns = [
    path('students/', get_students),
    path('add-student/', add_student),
    path('delete-student/<int:id>/', delete_student),
    path('update-student/<int:id>/', update_student),
    path('login/',student_login),
    path(
        'marks/<int:id>/',
        get_marks
    ),
    path(
        'attendance/<int:id>/',
        get_attendance
    ),

]