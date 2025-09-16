from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login
from django.db.models import Q
from django.shortcuts import redirect, render

from .models import Contact
from .forms import ContactForm, SignUpForm


class ContactListView(LoginRequiredMixin, ListView):
    model = Contact
    template_name = "contacts/contact_list.html"
    context_object_name = "contacts"
    paginate_by = 10

    def get_queryset(self):
        qs = Contact.objects.filter(owner=self.request.user).order_by("-created_at")
        q = self.request.GET.get("q")
        if q:
            qs = qs.filter(
                Q(name__icontains=q) | Q(phone__icontains=q) | Q(email__icontains=q)
            )
        return qs


class ContactCreateView(LoginRequiredMixin, CreateView):
    model = Contact
    form_class = ContactForm
    template_name = "contacts/contact_form.html"
    success_url = reverse_lazy("contacts:contact_list")

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ContactUpdateView(LoginRequiredMixin, UpdateView):
    model = Contact
    form_class = ContactForm
    template_name = "contacts/contact_form.html"
    success_url = reverse_lazy("contacts:contact_list")

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


class ContactDeleteView(LoginRequiredMixin, DeleteView):
    model = Contact
    template_name = "contacts/contact_confirm_delete.html"
    success_url = reverse_lazy("contacts:contact_list")

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


class ContactDetailView(LoginRequiredMixin, DetailView):
    model = Contact
    template_name = "contacts/contact_detail.html"

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


# ---------- SIGN UP ----------

class SignUpView(CreateView):
    """Class-based signup that logs the user in immediately."""
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("contacts:contact_list")

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)


# (Optional) If you prefer a simple function-based signup instead of the class:
def signup(request):
    """Function-based signup that redirects to login page after registration."""
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = SignUpForm()
    return render(request, "registration/signup.html", {"form": form})
