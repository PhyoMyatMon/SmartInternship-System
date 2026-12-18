from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import StudentRegistrationForm, InternshipRequestForm
from .models import InternshipRequest

def is_admin(user):
    return user.is_superuser or user.groups.filter(name="Admin").exists()

def is_lecturer(user):
    return user.is_superuser or user.groups.filter(name__in=["Lecturer","Admin"]).exists()

def user_login(request):
    if request.user.is_authenticated: return redirect("dashboard")
    if request.method=="POST":
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            login(request,form.get_user())
            messages.success(request,"Welcome back!")
            return redirect("dashboard")
        messages.error(request,"Invalid username or password.")
    else: form=AuthenticationForm()
    return render(request,"accounts/login.html",{"form":form})

def register(request):
    if request.user.is_authenticated: return redirect("dashboard")
    if request.method=="POST":
        form=StudentRegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            group,_=Group.objects.get_or_create(name="Student")
            user.groups.add(group)
            messages.success(request,"Registration successful. You can now log in.")
            return redirect("login")
    else: form=StudentRegistrationForm()
    return render(request,"accounts/register.html",{"form":form})

@login_required
def user_logout(request):
    logout(request)
    messages.info(request,"You have been logged out.")
    return redirect("login")

@login_required
def dashboard(request):
    ctx={"request_count":InternshipRequest.objects.filter(student=request.user).count(),
         "pending_count":InternshipRequest.objects.filter(status="Pending").count(),
         "all_count":InternshipRequest.objects.count()}
    if is_admin(request.user): return render(request,"accounts/admin_dashboard.html",ctx)
    if request.user.groups.filter(name="Lecturer").exists(): return render(request,"accounts/lecturer_dashboard.html",ctx)
    return render(request,"accounts/student_dashboard.html",ctx)

@login_required
def profile(request):
    return render(request,"accounts/profile.html")

@login_required
def internship_requests(request):
    if is_lecturer(request.user):
        items=InternshipRequest.objects.select_related("student","reviewed_by").all()
        template="accounts/all_requests.html"
    else:
        items=InternshipRequest.objects.filter(student=request.user)
        template="accounts/my_requests.html"
    return render(request,template,{"internship_requests":items})

@login_required
def create_request(request):
    if is_lecturer(request.user) and not request.user.groups.filter(name="Student").exists():
        raise PermissionDenied
    if request.method=="POST":
        form=InternshipRequestForm(request.POST)
        if form.is_valid():
            item=form.save(commit=False)
            item.student=request.user
            item.save()
            messages.success(request,"Your internship request has been submitted.")
            return redirect("internship_requests")
    else: form=InternshipRequestForm()
    return render(request,"accounts/create_request.html",{"form":form})

@login_required
@require_POST
def review_request(request,request_id,decision):
    if not is_lecturer(request.user) or decision not in ["approve","reject"]:
        raise PermissionDenied
    item=get_object_or_404(InternshipRequest,pk=request_id)
    item.status="Approved" if decision=="approve" else "Rejected"
    item.reviewed_by=request.user
    item.save(update_fields=["status","reviewed_by"])
    messages.success(request,f"Request {item.status.lower()}.")
    return redirect("internship_requests")

@login_required
def lecturer_dashboard(request):
    if not is_lecturer(request.user): raise PermissionDenied
    return render(request,"accounts/lecturer_dashboard.html",{
        "pending_count":InternshipRequest.objects.filter(status="Pending").count(),
        "all_count":InternshipRequest.objects.count()})

@login_required
def admin_dashboard(request):
    if not is_admin(request.user): raise PermissionDenied
    return render(request,"accounts/admin_dashboard.html",{
        "pending_count":InternshipRequest.objects.filter(status="Pending").count(),
        "all_count":InternshipRequest.objects.count()})


# Django REST Framework Generic Views

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer






class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]



# Django REST Framework Generic Views

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .serializers import InternshipRequestSerializer


class InternshipRequestListCreateView(generics.ListCreateAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = InternshipRequest.objects.all()
        status = self.request.query_params.get("status")

        if status:
            queryset = queryset.filter(status__iexact=status)

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]
