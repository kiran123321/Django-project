from django.shortcuts import render
from .forms import UserForm


def register(request):
    message = ""

    if request.method == "POST":
        form = UserForm(request.POST)

        if form.is_valid():
            form.save()
            message = "Registration successful!"
            form = UserForm()   # empty form after save

    else:
        form = UserForm()

    return render(request, "register.html", {
        "form": form,
        "message": message
    })

