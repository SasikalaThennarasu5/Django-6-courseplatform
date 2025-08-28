from django.contrib import admin
from .models import Course, Teacher, Lesson

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "description")
    search_fields = ("title",)


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("name",)
    filter_horizontal = ("courses",)  # better UI for ManyToMany


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course")
    search_fields = ("title",)
    list_filter = ("course",)
