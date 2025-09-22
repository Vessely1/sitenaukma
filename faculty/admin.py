from django.contrib import admin
from .models import Department, Teacher, Program, HomePageContent

admin.site.register(Department)
admin.site.register(Teacher)


class ProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "department")
    list_filter = ("department",)
    search_fields = ("name", "code")


admin.site.register(Program, ProgramAdmin)


class HomePageContentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)


admin.site.register(HomePageContent, HomePageContentAdmin)
