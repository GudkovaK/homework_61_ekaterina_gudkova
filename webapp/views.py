from django.views.generic import DetailView, UpdateView, DeleteView
from webapp.models import Issue
from webapp.forms import IssueForm
from django.urls import reverse_lazy, reverse
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404

def can_edit_issue(user, issue):
    if not issue.project:
        return False
    return issue.project.users.filter(pk=user.pk).exists()

class IssueDetailView(DetailView):
    model = Issue
    template_name = 'webapp/issue_detail.html'
    context_object_name = 'issue'

class IssueUpdateView(LoginRequiredMixin,UpdateView):
    model = Issue
    form_class = IssueForm
    template_name = 'webapp/issue_edit.html'

    def get_success_url(self):
        return reverse('issue_detail', kwargs={'pk': self.object.pk})

    def test_func(self):
        issue = get_object_or_404(Issue, pk=self.kwargs['pk'])
        return can_edit_issue(self.request.user, issue)

class IssueDeleteView(LoginRequiredMixin,DeleteView):
    model = Issue
    template_name = 'webapp/issue_delete.html'
    
    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.object.project.pk})

    def test_func(self):
        issue = get_object_or_404(Issue, pk=self.kwargs['pk'])
        from webapp.views_project import can_manage_issues
        return can_manage_issues(self.request.user, issue.project)

# Create your views here.
