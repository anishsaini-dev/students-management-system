from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer
from django.shortcuts import get_object_or_404

@api_view(['GET', 'POST'])
def employee_list(request):

    # GET API
    if request.method == 'GET':

        employees = Employee.objects.all()

        serializer = EmployeeSerializer(employees, many=True)

        return Response(serializer.data)


    # POST API
    elif request.method == 'POST':

        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


@api_view(['PUT', 'DELETE'])
def employee_detail(request, pk):

    employee = get_object_or_404(Employee, pk=pk)

    # PUT API
    if request.method == 'PUT':

        serializer = EmployeeSerializer(
            employee,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    # DELETE API
    elif request.method == 'DELETE':

        employee.delete()

        return Response(status=204)