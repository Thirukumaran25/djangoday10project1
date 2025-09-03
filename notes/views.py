from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView,CreateView,DeleteView,DetailView,UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from .models import Note


# Create your views here.

class NoteListView(LoginRequiredMixin, ListView):
    model = Note
    template_name = 'note_list.html'
    context_object_name = 'notes'

    def get_queryset(self):
        if self.request.user.is_superuser:
            return Note.objects.all().order_by('-id')
        else:
            return Note.objects.filter(owner=self.request.user).order_by('-id')
    

class NoteDetailView(LoginRequiredMixin,UserPassesTestMixin, DetailView):
    model=Note
    template_name='note_detail.html'

    def test_func(self):
        note = self.get_object()
        return note.owner == self.request.user or self.request.user.is_superuser
    

class NoteCreateView(LoginRequiredMixin,CreateView):
    model = Note
    template_name='note_form.html'
    fields=['title','content']
    success_url = reverse_lazy('note-list')
    
    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
    

class NoteUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Note
    template_name = 'note_form.html'
    fields = ['title', 'content']
    success_url = reverse_lazy('note-list')

    def test_func(self):
        note = self.get_object()
        return note.owner == self.request.user

class NoteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Note
    template_name = 'myapp/note_confirm_delete.html'
    success_url = reverse_lazy('note-list')

    def test_func(self):
        note = self.get_object()
        return note.owner == self.request.user