from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from webapp.models import Project, Issue
from webapp.forms import ProjectForm, IssueForm, ProjectUserForm

def is_manager(user):
    return user.groups.filter(name='Project Manager').exists()

def is_lead(user):
    return user.groups.filter(name='Team Lead').exists()

def is_dev(user):
    return user.groups.filter(name='Developer').exists()

def can_manage_project(user, project):
    return is_manager(user) and project.users.filter(pk=user.pk).exists()

def can_manage_issues(user, project):
    return (is_manager(user) or is_lead(user)) and project.users.filter(pk=user.pk).exists()

def can_create_issue(user, project):
    return project.users.filter(pk=user.pk).exists()

class ProjectListView(ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    paginate_by = 5

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                name__icontains=search
            ) | queryset.filter(
                description__icontains=search
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search', '')
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/project_detail.html'
    context_object_name = 'project'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['issues'] = self.object.issue_set.all()
        return context


class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_create.html'
    success_url = reverse_lazy('project_list')

    def test_func(self):
        return is_manager(self.request.user)

    def form_valid(self, form):
        response = super().form_valid(form)
        self.object.users.add(self.request.user)
        return response


class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_edit.html'

    def test_func(self):
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        return can_manage_project(self.request.user, project)

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.object.pk})


class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'projects/project_delete.html'
    success_url = reverse_lazy('project_list')

    def test_func(self):
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        return can_manage_project(self.request.user, project)


class IssueCreateInProjectView(LoginRequiredMixin, CreateView):
    model = Issue
    form_class = IssueForm
    template_name = 'projects/issue_create.html'

    def test_func(self):
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        return can_create_issue(self.request.user, project)

    def form_valid(self, form):
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        self.issue = form.save(commit=False)
        self.issue.project = project
        self.issue.save()
        form.save_m2m()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('project_detail', kwargs={'pk': self.kwargs['pk']})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['project'] = get_object_or_404(Project, pk=self.kwargs['pk'])
        return context

class ProjectUsersView(LoginRequiredMixin, UserPassesTestMixin, View):
    def test_func(self):
        project = get_object_or_404(Project, pk=self.kwargs['pk'])
        return can_manage_project(self.request.user, project) or (is_lead(self.request.user) and project.users.filter(pk=self.request.user.pk).exists())

    def get(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        form = ProjectUserForm(initial={'users': project.users.all()})
        return render(request, 'projects/project_users.html', {'project': project, 'form': form})

    def post(self, request, pk):
        project = get_object_or_404(Project, pk=pk)
        form = ProjectUserForm(request.POST)
        if form.is_valid():
            project.users.set(form.cleaned_data['users'])
            return redirect('project_detail', pk=project.pk)
        return render(request, 'projects/project_users.html', {'project': project, 'form': form})