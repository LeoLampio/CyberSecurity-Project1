from django.urls import path

from notes import views

urlpatterns = [
  path("", views.index, name="index"),
  path("add/", views.add_note, name="add"),
  path("notes/<int:note_id>", views.view_note, name="view_note"),
  path("notes/<int:note_id>/delete/", views.delete_note, name="delete_note"),
]