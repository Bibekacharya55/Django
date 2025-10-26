def employee_detail(request, pk):
    from django.shortcuts import get_object_or_404, render
    from .models import Employee
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employee_detail.html', {'employee': employee})