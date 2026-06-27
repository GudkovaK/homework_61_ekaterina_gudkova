from django.urls import path
from webapp.views import IssueDetailView, IssueUpdateView, IssueDeleteView
from webapp.views_project import ProjectListView, ProjectDetailView, ProjectCreateView, ProjectUpdateView, ProjectDeleteView, IssueCreateInProjectView, ProjectUsersView

urlpatterns = [
    path('', ProjectListView.as_view(), name='project_list'),
    path('projects/<int:pk>/', ProjectDetailView.as_view(), name='project_detail'),
    path('projects/create/', ProjectCreateView.as_view(), name='project_create'),
    path('projects/<int:pk>/edit/', ProjectUpdateView.as_view(), name='project_edit'),
    path('projects/<int:pk>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
    path('issues/<int:pk>/', IssueDetailView.as_view(), name='issue_detail'),
    path('projects/<int:pk>/issues/create/', IssueCreateInProjectView.as_view(), name='issue_create_in_project'),
    path('issues/<int:pk>/edit/', IssueUpdateView.as_view(), name='issue_edit'),
    path('issues/<int:pk>/delete/', IssueDeleteView.as_view(), name='issue_delete'),
    path('projects/<int:pk>/users/', ProjectUsersView.as_view(), name='project_users'),
]