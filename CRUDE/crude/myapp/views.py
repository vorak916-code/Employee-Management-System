from django.shortcuts import render, get_object_or_404, redirect
from .models import Employee
from .form import EmployeeForm

# View 
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'list.html', {'employees': employees})

# Add 
def employee_create(request):
    form = EmployeeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'form.html', {'form': form})

# Update 
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    form = EmployeeForm(request.POST or None, instance=employee)
    if form.is_valid():
        form.save()
        return redirect('employee_list')
    return render(request, 'form.html', {'form': form})

# Delete 
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'delete.html', {'employee': employee})





