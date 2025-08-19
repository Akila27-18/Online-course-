from rest_framework import viewsets
from .models import Course, Module, Lesson, Instructor
from .serializers import CourseSerializer, ModuleSerializer, LessonSerializer, InstructorSerializer

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all().prefetch_related("instructors", "modules__lessons")
    serializer_class = CourseSerializer


class ModuleViewSet(viewsets.ModelViewSet):
    queryset = Module.objects.all().select_related("course").prefetch_related("lessons")
    serializer_class = ModuleSerializer


class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all().select_related("module__course")  # ✅ optimization
    serializer_class = LessonSerializer


class InstructorViewSet(viewsets.ModelViewSet):
    queryset = Instructor.objects.all().prefetch_related("courses")
    serializer_class = InstructorSerializer
