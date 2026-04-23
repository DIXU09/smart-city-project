from django.shortcuts import render, redirect
from .models import Complaint
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import UserUpdateForm, ProfileUpdateForm


# 🏠 DASHBOARD
@login_required
def home(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        Complaint.objects.create(
            user=request.user,
            title=title,
            description=description,
            image=image
        )

        return redirect('home')   # 🔥 duplicate problem fix

    complaints = Complaint.objects.filter(user=request.user)

    # 🔥 COUNT SYSTEM (IMPORTANT)
    total = complaints.count()
    pending = complaints.filter(status='Pending').count()
    in_progress = complaints.filter(status='In Progress').count()
    resolved = complaints.filter(status='Resolved').count()

    return render(request, 'home.html', {
        'complaints': complaints,
        'total': total,
        'pending': pending,
        'in_progress': in_progress,
        'resolved': resolved
    })


# 👤 PROFILE
@login_required
def profile(request):

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('profile')

    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    return render(request, 'profile.html', {
        'u_form': u_form,
        'p_form': p_form
    })


# 📝 REGISTER
def register(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    return render(request, 'register.html', {'form': form})