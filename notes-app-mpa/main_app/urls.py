from django.urls import path
from . import views # Import views to connect routes to view functions

urlpatterns = [
    # Routes will be added here
    path('', views.Home.as_view(), name='home'),
    path('about/', views.about, name='about'),
    path('note/', views.notes_index, name='notes-index'),
    path('notes/<int:note_id>/', views.note_detail, name='note-detail'),
    path('notes/create/', views.NoteCreate.as_view(), name='note-create'),
    path('notes/<int:pk>/update/', views.NoteUpdate.as_view(), name='note-update'),
    path('notes/<int:pk>/delete/', views.NoteDelete.as_view(), name='note-delete'),
    path('notes/<int:note_id>/add-checklist/', views.add_checklist, name='add-checklist'),
    path('note/<int:note_id>/add-photo/', views.add_photo, name='add-photo'),
    path('accounts/signup/', views.signup, name='signup'),

]