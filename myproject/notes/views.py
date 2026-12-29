from django.shortcuts import render, redirect
from django.utils import timezone
from notes.models import Note
from users.models import User

def index(request):
  if (request.session.has_key("user_id")):
    current_user_id = request.session["user_id"]
    current_user = User.objects.get(pk=current_user_id)
    try:
      current_notes = Note.objects.filter(owner=current_user).order_by("-add_date")
      return render(request, "index.html", {"latest_notes": current_notes})
    except (Note.DoesNotExist):
      return render(request, "index.html")
  
  return render(request, "index.html")

def add_note(request):
  if (not request.session.has_key("user_id")):
    return redirect("/")
  
  if (request.method == "POST"):
    input_title = request.POST.get("note_title")
    input_desc = request.POST.get("note_desc")

    if (len(input_title) == 0):
      return render(request, "add_note.html", {"error_message": "Please input a title.", "written_desc": input_desc})

    current_user_id = request.session["user_id"]
    current_user = User.objects.get(pk=current_user_id)
    new_note = Note(owner=current_user, title=input_title, desc=input_desc, add_date=timezone.now())
    new_note.save()

    return redirect("/")
    
  return render(request, "add_note.html", {"written_desc": ""})

def view_note(request, note_id):
  if (not request.session.has_key("user_id")):
    return redirect("/")
  
  try:
    current_note = Note.objects.get(pk=note_id)
  except (Note.DoesNotExist):
    return redirect("/")

  # FLAW 3: Broken Access Control (A User Can See Another User's Notes)
  
  # FLAW 3 FIX
  # - - uncomment this section to fix - -
  # if (request.session["user_id"] != current_note.owner.id):
  #   return redirect("/")
  
  return render(request, "view_note.html", {
    "note_to_view": current_note, 
    "local_time": current_note.get_local_time(), 
    "is_recent": current_note.was_added_today(), 
    "has_desc": len(current_note.desc) != 0
  })

def delete_note(request, note_id):
  if (not request.session.has_key("user_id")):
    return redirect("/")

  try:
    current_note = Note.objects.get(pk=note_id)
  except (Note.DoesNotExist):
    return redirect("/")

  if (request.session["user_id"] != current_note.owner.id):
    return redirect("/")
  
  if (request.method == "POST"):
    current_note.delete()
    return redirect("/")

  return redirect(f"/notes/{note_id}")