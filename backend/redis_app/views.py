from django.shortcuts import render, redirect
from .redis_client import create_or_update_user, get_user, delete_user, list_users

def index(request):
    users = list_users()

    if request.method == "POST":
        action = request.POST.get("action")
        user_id = request.POST.get("user_id")
        name = request.POST.get("name", "")

        if action == "create" or action == "update":
            create_or_update_user(user_id, name)
        elif action == "delete":
            delete_user(user_id)

        return redirect("redis_index")

    return render(request, "redis_app/index.html", {"users": users})
