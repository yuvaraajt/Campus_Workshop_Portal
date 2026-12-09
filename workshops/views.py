from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import get_object_or_404, redirect, render
from .forms import SignupForm, ProfileForm, WorkshopForm, ProposalForm
from .models import Workshop, WorkshopProposal


def workshop_list(request):
    items = Workshop.objects.all()
    paginator = Paginator(items, 5)
    page_number = request.GET.get("page")
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages) if paginator.num_pages else paginator.page(1)
    return render(request, "workshops/workshop_list.html", {"page_obj": page_obj})


def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    return render(request, "workshops/workshop_detail.html", {"workshop": workshop})


@login_required
def workshop_create(request):
    form = WorkshopForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.created_by = request.user
        obj.save()
        messages.success(request, "Workshop created successfully.")
        return redirect("workshop_detail", pk=obj.pk)
    return render(request, "workshops/workshop_form.html", {"form": form, "heading": "Create workshop"})


@login_required
def workshop_update(request, pk):
    obj = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or obj.created_by_id == request.user.id):
        messages.error(request, "You do not have permission to edit this workshop.")
        return redirect("workshop_detail", pk=pk)
    form = WorkshopForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Workshop updated.")
        return redirect("workshop_detail", pk=obj.pk)
    return render(request, "workshops/workshop_form.html", {"form": form, "heading": "Update workshop"})


@login_required
def workshop_delete(request, pk):
    obj = get_object_or_404(Workshop, pk=pk)
    if not (request.user.is_staff or obj.created_by_id == request.user.id):
        messages.error(request, "You do not have permission to delete this workshop.")
        return redirect("workshop_detail", pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Workshop deleted.")
        return redirect("workshop_list")
    return render(request, "workshops/workshop_confirm_delete.html", {"workshop": obj})


def signup(request):
    form = SignupForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created successfully.")
        return redirect("workshop_list")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def profile(request):
    from .models import Profile

    profile_obj, _ = Profile.objects.get_or_create(
        user=request.user
    )

    form = ProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=profile_obj
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile photo updated.")
        return redirect("profile")

    return render(
        request,
        "registration/profile.html",
        {
            "form": form,
            "profile_obj": profile_obj
        }
    )

@login_required
def proposal_create(request):
    form = ProposalForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        proposal = form.save(commit=False)
        proposal.submitted_by = request.user
        proposal.save()
        messages.success(request, "Your workshop proposal has been submitted.")
        return redirect("my_proposals")
    return render(request, "workshops/proposal_form.html", {"form": form})


@login_required
def my_proposals(request):
    proposals = WorkshopProposal.objects.filter(submitted_by=request.user)
    return render(request, "workshops/my_proposals.html", {"proposals": proposals})
