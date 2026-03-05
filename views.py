from django.shortcuts import render, redirect
from .firebase import db

def add_students(request):
#        students = [
#        {"name": "Ana", "score": 85},
#        {"name": "Ben", "score": 90},
#        {"name": "Cara", "score": 78},
#    ]

    for student in students:
        db.collection("students").add(student)

    return render(request, "success.html")


def student_data(request):
    docs = db.collection("students").stream()

    names = []
    scores = []
    students = []

    for doc in docs:
        data = doc.to_dict()
        names.append(data["name"])
        scores.append(data["score"])
        students.append(data)

    context = {
        "names": names,
        "scores": scores,
        "students": students
    }

    return render(request, "dashboard.html", context)

def add_student_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        score = int(request.POST.get("score"))
        subject = request.POST.get("subject")
        exam_date = request.POST.get("exam_date")

        db.collection("students").add({
            "name": name,
            "score": score,
            "subject": subject,
            "exam_date": exam_date
        })

        return redirect("/dashboard/")

    return render(request, "form.html")