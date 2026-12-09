
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Assignment
from .forms import AssignmentForm


@login_required
def assignment_list(request):
    assignments = Assignment.objects.filter(
        user=request.user
    ).order_by("deadline")

    return render(
        request,
        "assignments/assignment_list.html",
        {"assignments": assignments}
    )


@login_required
def assignment_create(request):
    if request.method == "POST":
        form = AssignmentForm(request.POST)

        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.user = request.user
            assignment.save()

            return redirect("assignment_list")
    else:
        form = AssignmentForm()

    return render(
        request,
        "assignments/assignment_form.html",
        {"form": form}
    )


@login_required
def assignment_update(request, pk):
    assignment = Assignment.objects.get(
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        form = AssignmentForm(
            request.POST,
            instance=assignment
        )

        if form.is_valid():
            form.save()
            return redirect("assignment_list")
    else:
        form = AssignmentForm(instance=assignment)

    return render(
        request,
        "assignments/assignment_form.html",
        {"form": form}
    )

@login_required
def assignment_delete(request, pk):
    assignment = Assignment.objects.get(
        pk=pk,
        user=request.user
    )

    if request.method == "POST":
        assignment.delete()
        return redirect("assignment_list")

    return render(
        request,
        "assignments/assignment_confirm_delete.html",
        {"assignment": assignment}
    )