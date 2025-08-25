from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from .models import Course, Enrollment
from .forms import CourseForm, CourseSearchForm

# Course List with Search + Pagination
class CourseListView(ListView):
    model = Course
    template_name = "courses/course_list.html"
    context_object_name = "courses"
    paginate_by = 5

    def get_queryset(self):
        queryset = Course.objects.all()
        query = self.request.GET.get("query")
        if query:
            queryset = queryset.filter(title__icontains=query)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CourseSearchForm(self.request.GET)
        return context

class CourseDetailView(DetailView):
    model = Course
    template_name = "courses/course_detail.html"
    context_object_name = "course"

class CourseCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = "courses/course_form.html"
    success_url = reverse_lazy("course_list")

    def test_func(self):
        return self.request.user.groups.filter(name="Instructors").exists()

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)

# Enroll student
def enroll_course(request, pk):
    course = get_object_or_404(Course, pk=pk)
    Enrollment.objects.get_or_create(student=request.user, course=course)
    return redirect("my_courses")

# List student's enrolled courses
def my_courses(request):
    enrollments = Enrollment.objects.filter(student=request.user)
    return render(request, "courses/my_courses.html", {"enrollments": enrollments})

