from django.shortcuts import render,redirect
from django.http import JsonResponse
from .models import Teacher
from .forms import TeacherForm

# Create your views here.

def teacher(request):
    Teachers = Teacher.objects.all()

    form = TeacherForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('/')

    return render(request, 'index.html' , {'teacher' : Teachers,'form' : form})
def edit_teacher(request, id):

    Teacher = Teacher.objects.get(id=id)

    form = TeacherForm(request.POST or None, instance = teacher)

    if form.is_valid():
        form.save()
        return redirect()

    return render(request, 'index.html',{'form' : form})
def delete_teacher(request, id):
    Teacher = Teacher.objects.get(id=id)
    teacher.delete()
    return redirect('/')
def search_teacher(request):
    query = request.GET.get('q')
    if query:
        teacher = Teacher.objects.filter(name__icontains=query)
    else:
        teacher = Teacher.objects.all()
    return render(request,'index.html', {'teacher' : teacher})
