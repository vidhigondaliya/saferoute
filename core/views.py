from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Contact
from .forms import ContactForm


# 🔧 COMMON FUNCTION (VERY IMPORTANT)
def get_contacts(user):
    return Contact.objects.filter(user=user)


# 🔐 REGISTER
def register(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )
        return redirect("login")
    return render(request, "register.html")


# 🔐 LOGIN
def login_user(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect("contacts")
    return render(request, "login.html")


# 🚪 LOGOUT
def logout_user(request):
    logout(request)
    return redirect("login")


# 📇 CONTACT LIST
@login_required
def contacts(request):
    data = get_contacts(request.user)

    return render(request, "contacts.html", {
        "contacts": data
    })


# ➕ ADD CONTACT
@login_required
def add_contact(request):
    contacts = get_contacts(request.user)

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect("contacts")
    else:
        form = ContactForm()

    return render(request, "add_contact.html", {
        "form": form,
        "contacts": contacts   # ✅ FIXED
    })


# ❌ DELETE CONTACT
@login_required
def delete_contact(request, id):
    Contact.objects.filter(id=id, user=request.user).delete()
    return redirect("contacts")