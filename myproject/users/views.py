from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import render, redirect
from django.db import connection
from users.models import User

def register(request):
  if (request.session.has_key("user_id")):
    return redirect("/")
  
  if (request.method == "POST"):
    input_username = request.POST.get("username")
    input_password1 = request.POST.get("password")
    input_password2 = request.POST.get("confirm_password")

    if (len(input_username) == 0):
      return render(request, "register.html", {"error_message": ["Please input your chosen username."]})

    # FLAW 1: Injection (SQL Injection)
    # - - comment this section to fix - -
    cursor = connection.cursor()
    try:
      cursor.execute(f"SELECT * FROM users_user WHERE username = '{input_username}'")
      found_user = cursor.fetchone()
      if (found_user):
        return render(request, "register.html", {"error_message": ["Username is taken."]})
    except:
      return render(request, "register.html", {"error_message": ["Something went wrong."]})
    
    # FLAW 1 FIX
    # - - uncomment this section to fix - -
    # try:
    #   found_user = User.objects.get(username=input_username)
    #   return render(request, "register.html", {"error_message": ["Username is taken."]})
    # except (User.DoesNotExist):
    #   pass

    if (input_password1 != input_password2):
      return render(request, "register.html", {"error_message": ["Passwords do not match."], "written_username": input_username})

    # FLAW 5: Identification and Authentication Failures (Weak Passwords)
    
    # FLAW 5 FIX
    # - - uncomment this section to fix - -
    # try:
    #   validate_password(input_password1, User(username=input_username))
    # except ValidationError as error:
    #   return render(request, "register.html", {"error_message": error.messages, "written_username": input_username})
    
    new_user = User(username=input_username, password=input_password1)
    new_user.save()

    request.session["user_id"] = new_user.id
    request.session["username"] = new_user.username
    return redirect("/")
  
  return render(request, "register.html")

def login(request):
  if (request.session.has_key("user_id")):
    return redirect("/")
  
  if (request.method == "POST"):
    input_username = request.POST.get("username")
    input_password = request.POST.get("password")
    
    try:
      found_user = User.objects.get(username=input_username)
    except (User.DoesNotExist):
      return render(request, "login.html", {"error_message": "Incorrect username."})

    if (not found_user.is_password_correct(input_password)):
      return render(request, "login.html", {"error_message": "Incorrect password.", "written_username": input_username})

    request.session["user_id"] = found_user.id
    request.session["username"] = found_user.username
    return redirect("/")
  
  return render(request, "login.html")

def logout(request):
  if (not request.session.has_key("user_id")):
    return redirect("/")
  
  request.session.flush()
  return redirect("/")

def delete_account(request):
  if (not request.session.has_key("user_id")):
    return redirect("/")

  if (request.method == "POST"):
    input_password = request.POST.get("password_confirm")
    current_id = request.session["user_id"]
    current_user = User.objects.get(pk=current_id)

    if (not current_user.is_password_correct(input_password)):
      return render(request, "delete_account.html", {"error_message": "Incorrect password."})
    
    current_user.delete()

    request.session.flush()
    return redirect("/")

  return render(request, "delete_account.html")