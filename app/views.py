from django.urls import reverse_lazy
from django.views.generic import TemplateView, FormView
from app.form import ContactForm


class IndexView(TemplateView):
    template_name = 'index.html'


class ContactView(FormView):
    form_class = ContactForm
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


class CourseView(TemplateView):
    template_name = 'courses.html'


class MentorsView(TemplateView):
    template_name = 'mentors.html'


class PortfolioView(TemplateView):
    template_name = 'portfolio.html'


class TeamView(TemplateView):
    template_name = 'team.html'