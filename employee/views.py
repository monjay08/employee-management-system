from django.shortcuts import render,redirect

# Create your views here.
from .models import Employe
from .forms import EmployeeForm
from django.shortcuts import get_object_or_404

def employee_list(request):
    employees = Employe.objects.all()

    return render(request,'list.html',{'employees':employees})
def add_employee(request):

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = EmployeeForm()

    return render(request, 'add_employee.html', {
        'form': form
    })
def delete_employee(request, id):
    employee = get_object_or_404(Employe, id=id)
    employee.delete()
    return redirect('/')