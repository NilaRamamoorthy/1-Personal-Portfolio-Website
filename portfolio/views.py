from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.urls import reverse_lazy ,reverse
from .models import Project
from .forms import ProjectForm, ContactForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import render, redirect

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully. Please login.")
            return redirect(reverse("login"))
    else:
        form = UserCreationForm()
    return render(request, "portfolio/signup.html", {"form": form})

def home(request):
    projects = Project.objects.all()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent!")
            return redirect("portfolio:home")
    else:
        form = ContactForm()
    return render(request, "portfolio/home.html", {"projects": projects, "form": form})

class ProjectListView(ListView):
    model = Project
    template_name = "portfolio/project_list.html"
    context_object_name = "projects"

class ProjectDetailView(DetailView):
    model = Project
    template_name = "portfolio/project_detail.html"

class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = "portfolio/project_form.html"
    success_url = reverse_lazy("portfolio:project_list")

class ProjectUpdateView(UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = "portfolio/project_form.html"
    success_url = reverse_lazy("portfolio:project_list")

class ProjectDeleteView(DeleteView):
    model = Project
    template_name = "portfolio/project_confirm_delete.html"
    success_url = reverse_lazy("portfolio:project_list")
