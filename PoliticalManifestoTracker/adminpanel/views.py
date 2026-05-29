from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required, user_passes_test
from home.models import Representative,Manifesto
from .forms import RepresentativeForm, ManifestoForm

# ----------------- HELPER -----------------
def admin_required(user):
    """Allow only superusers to access admin panel"""
    return user.is_superuser

# ----------------- LOGIN -----------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('adminpanel:dashboard')

    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)

        if user and user.is_superuser:
            auth_login(request, user)
            return redirect('adminpanel:dashboard')
        else:
            error = "Invalid credentials or not an admin."

    return render(request, 'adminpanel/login.html', {'error': error})

# ----------------- LOGOUT -----------------
@login_required(login_url='adminpanel:login')
def logout_view(request):
    auth_logout(request)
    return redirect('adminpanel:login')

# ----------------- DASHBOARD -----------------
@login_required(login_url='adminpanel:login')
@user_passes_test(admin_required, login_url='adminpanel:login')
def dashboard(request):
    search = request.GET.get('search')

    if search:
        representatives = Representative.objects.filter(name__icontains=search)
    else:
        representatives = Representative.objects.all()

    return render(request, 'adminpanel/dashboard.html', {
        'representatives': representatives
    })


# ADD REPRESENTATIVE
@login_required
def add_representative(request):
    form = RepresentativeForm(request.POST or None, request.FILES or None)

    if form.is_valid():
        form.save()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/add_representative.html', {'form': form})


# EDIT REPRESENTATIVE
@login_required
def edit_representative(request, pk):
    rep = get_object_or_404(Representative, pk=pk)
    form = RepresentativeForm(request.POST or None, request.FILES or None, instance=rep)

    if form.is_valid():
        form.save()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/add_representative.html', {'form': form})


# DELETE REPRESENTATIVE
@login_required
def delete_representative(request, pk):
    rep = get_object_or_404(Representative, pk=pk)

    if request.method == "POST":
        rep.delete()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/delete.html', {'object': rep})


# ADD MANIFESTO
@login_required
def add_manifesto(request, rep_id):
    rep = get_object_or_404(Representative, id=rep_id)

    form = ManifestoForm(request.POST or None)

    if form.is_valid():
        manifesto = form.save(commit=False)
        manifesto.representative = rep
        manifesto.save()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/add_manifesto.html', {'form': form, 'rep': rep})


# EDIT MANIFESTO
@login_required
def edit_manifesto(request, pk):
    manifesto = get_object_or_404(Manifesto, pk=pk)

    form = ManifestoForm(request.POST or None, instance=manifesto)

    if form.is_valid():
        form.save()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/add_manifesto.html', {'form': form})


# DELETE MANIFESTO
@login_required
def delete_manifesto(request, pk):
    manifesto = get_object_or_404(Manifesto, pk=pk)

    if request.method == "POST":
        manifesto.delete()
        return redirect('adminpanel:dashboard')

    return render(request, 'adminpanel/delete.html', {'object': manifesto})