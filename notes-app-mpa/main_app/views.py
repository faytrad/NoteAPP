from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse
from .models import Note
from .forms import ChecklistForm, PhotoForm, Photo
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
class Home(LoginView):
    template_name = 'home.html'

def signup(request):
    error_message = ''
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('notes-index')
        else:
            error_message = 'Invalid sign up - try again'
    form = UserCreationForm()
    context = {'form': form, 'error_message': error_message}
    return render(request, 'signup.html', context)


def about(request):
    return render(request, 'about.html')

@login_required
def notes_index(request):
    notes = Note.objects.filter(user=request.user)
    #notes = Note.objects.all()


    allPhotos = True
    return render(request, 'notes/index.html', {'notes': notes})

@login_required
def note_detail(request, note_id):
    note = Note.objects.get(id=note_id)
    checklist_form = ChecklistForm()
    photo_form = PhotoForm()

    return render(request, 'notes/detail.html', {
        'note': note, 'checklist_form': checklist_form, 'photo_form': photo_form
    })


class NoteCreate(LoginRequiredMixin, CreateView):
    model = Note
    fields = ['title', 'content', 'category']

    def get_success_url(self):
        return reverse('note-detail', kwargs={'note_id': self.object.id})
    
    def form_valid(self, form):
        form.instance.user = self.request.user 
        return super().form_valid(form)


class NoteUpdate(LoginRequiredMixin, UpdateView):
    model = Note
    fields = ['title', 'content', 'category']


class NoteDelete(LoginRequiredMixin, DeleteView):
    model = Note
    success_url = '/notes/'

@login_required
def add_checklist(request, note_id):
    form = ChecklistForm(request.POST)
    if form.is_valid():
        new_checklist = form.save(commit=False)
        new_checklist.note_id = note_id
        new_checklist.save()
    return redirect('note-detail', note_id=note_id)

@login_required
def add_photo(request, note_id):
    form = PhotoForm(request.POST)
    if form.is_valid():
        new_photo = form.save(commit=False)
        new_photo.note_id = note_id
        note_photo = Photo.objects.filter(note_id=note_id)
        if note_photo.first():
            note_photo.first().delete()
        new_photo.save()
    return redirect('note-detail', note_id=note_id)
