from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Task
from .forms import TaskForm

# Create your views here.


def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, 'Account created successfully')

        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    
    if request.user.is_authenticated:
        return redirect('dashboard')


    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid credentials')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):

    tasks = Task.objects.filter(user=request.user)

    total_tasks = tasks.count()

    completed_tasks = tasks.filter(
        status='Completed'
    ).count()

    pending_tasks = tasks.filter(
        status='Pending'
    ).count()

    recent_tasks = tasks.order_by('-created_at')[:5]

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'recent_tasks': recent_tasks,
    }

    return render(request, 'dashboard.html', context)


@login_required
def create_task(request):

    form = TaskForm(request.POST or None)

    if form.is_valid():

        task = form.save(commit=False)

        task.user = request.user

        task.save()

        return redirect('task_list')

    return render(
        request,
        'create_task.html',
        {'form': form}
    )


@login_required
def task_list(request):

    tasks = Task.objects.filter(
        user=request.user
    )

    return render(
        request,
        'task_list.html',
        {'tasks': tasks}
    )


@login_required
def edit_task(request, id):

    task = get_object_or_404(
        Task,
        id=id,
        user=request.user
    )

    form = TaskForm(
        request.POST or None,
        instance=task
    )

    if form.is_valid():
        form.save()
        return redirect('task_list')

    return render(
        request,
        'edit_task.html',
        {'form': form}
    )


@login_required
def delete_task(request, id):

    task = get_object_or_404(
        Task,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(
        request,
        'delete_task.html',
        {'task': task}
    )


def home(request):
    return render(request, 'home.html')