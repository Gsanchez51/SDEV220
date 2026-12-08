
"""
Files: views.py
Purpose: Processes student form submissions
check the required info and send valid
student information to the summary page.
"""

from django.shortcuts import render


def student_form(request):

    #provide the graduation years 
    years = range(2026, 2031)

    if request.method == "POST":

        student_name = request.POST.get(
            "student_name", ""
        ).strip()

        student_id = request.POST.get(
            "student_id", ""
        ).strip()

        major = request.POST.get(
            "major", ""
        )

        graduation_year = request.POST.get(
            "graduation_year", ""
        )

        name_error = ""
        id_error = ""
        major_error = ""
        graduation_error = ""

        # Validate Student Information
        if not student_name:
            name_error = "Please enter your Student Name."

        if not student_id:
            id_error = "Please enter your Student ID."

        if not major:
            major_error = "Please select your Major."

        if not graduation_year:
            graduation_error = "Please select your Expected Graduation Year."

        # Display errors if failed
        if name_error or id_error or major_error or graduation_error:
            return render(request, "students/student_form.html", {
                "name_error": name_error,
                "id_error": id_error,
                "major_error": major_error,
                "graduation_error": graduation_error,
                "student_name": student_name,
                "student_id": student_id,
                "major": major,
                "years": years,
            })

        # Collect remaining information
        class_standing = request.POST.get("class_standing")
        languages = request.POST.getlist("languages")
        comments = request.POST.get("comments")

        context = {
            "student_name": student_name,
            "student_id": student_id,
            "major": major,
            "class_standing": class_standing,
            "languages": languages,
            "graduation_year": graduation_year,
            "comments": comments,
        }
        
        #display summary if successful
        return render(request, "students/results.html", context)

    return render(request, "students/student_form.html", {
        "years": years
    })
