from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, InternshipRequest

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets=UserAdmin.fieldsets+(("Student information",{"fields":("student_id","faculty")}),)
    add_fieldsets=UserAdmin.add_fieldsets+(("Student information",{"fields":("student_id","faculty")}),)
    list_display=("username","email","student_id","faculty","is_staff")

@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display=("company_name","position","student","status","submitted_at")
    list_filter=("status",)
    search_fields=("company_name","position","student__username")
