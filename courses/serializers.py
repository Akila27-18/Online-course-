from rest_framework import serializers
from .models import Course, Module, Lesson, Instructor

class LessonSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Lesson
        fields = ['url', 'id', 'title', 'content', 'module']


class ModuleSerializer(serializers.ModelSerializer):
    lessons = serializers.HyperlinkedRelatedField(
        many=True,
        read_only=True,
        view_name='lesson-detail'
    )

    class Meta:
        model = Module
        fields = ['id', 'title', 'lessons']


class CourseSerializer(serializers.ModelSerializer):
    modules = ModuleSerializer(many=True, read_only=True)
    instructors = serializers.StringRelatedField(many=True)

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'instructors', 'modules']


class InstructorSerializer(serializers.ModelSerializer):
    courses = serializers.StringRelatedField(many=True)

    class Meta:
        model = Instructor
        fields = ['id', 'name', 'bio', 'courses']
