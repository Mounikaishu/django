from django.shortcuts import render
from .forms import StudentForm

def register(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'student/success.html')
    else:
        form = StudentForm()

    return render(request, 'student/register.html', {'form': form})