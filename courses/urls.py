from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path("", views.CourseListView.as_view(), name="course_list"),
    path("<int:pk>/", views.CourseDetailView.as_view(), name="course_detail"),
    path("create/", views.CourseCreateView.as_view(), name="course_create"),
    path("<int:pk>/enroll/", views.enroll_course, name="enroll_course"),
    path("my-courses/", views.my_courses, name="my_courses"),
]
