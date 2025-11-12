from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Student
import json

def get_students(request):
    students = list(Student.objects.values())
    return JsonResponse({'students': students}, safe=False)

@csrf_exempt
def add_student(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        student = Student.objects.create(
            name=data['name'],
            email=data['email'],
            age=data['age']
        )
        return JsonResponse({'message': 'Student added', 'id': student.id})

@csrf_exempt
def update_student(request, id):
    if request.method == 'PUT':
        data = json.loads(request.body)
        student = Student.objects.get(id=id)
        student.name = data['name']
        student.email = data['email']
        student.age = data['age']
        student.save()
        return JsonResponse({'message': 'Student updated'})

@csrf_exempt
def delete_student(request, id):
    if request.method == 'DELETE':
        Student.objects.get(id=id).delete()
        return JsonResponse({'message': 'Student deleted'})