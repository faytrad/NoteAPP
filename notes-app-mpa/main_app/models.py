from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


PRIORITIES = (
    ('H', 'High'),
    ('M', 'Medium'),
    ('L', 'Low'),
)

class Checklist(models.Model):
    content = models.CharField(max_length=100)
    is_done = models.BooleanField(default=False)
    priority = models.CharField(
        max_length=1,
        choices=PRIORITIES,
        default='M'
    )
    
    note = models.ForeignKey('Note', on_delete=models.CASCADE)
    def __str__(self):
        status = "[x]" if self.is_done else "[ ]"
        return f"{status} {self.content} ({self.get_priority_display()})"


# Create your models here.
class Note(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=100)
    date_created = models.DateTimeField(auto_now_add=True)

    #user
    user = models.ForeignKey(User, on_delete=models.CASCADE)


    def __str__(self):   
        return self.title
    
    def get_absolute_url(self):
        return reverse('note-detail', kwargs={'note_id': self.id})
    



class Photo(models.Model):
    url = models.CharField(max_length=250)
    
    created_at = models.DateField(auto_now_add=True) 
    updated_at = models.DateField(auto_now=True)
    note = models.OneToOneField(Note, on_delete=models.CASCADE)

    def __str__(self):
        return f"Photo for note_id: {self.note.id} @{self.url}"