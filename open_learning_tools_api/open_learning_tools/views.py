from django.http import JsonResponse


def healthz(_request):
    return JsonResponse({"status": "ok"})


def auth_status(request):
    user = request.user
    if not user.is_authenticated:
        return JsonResponse({"is_authenticated": False, "user": None})

    return JsonResponse(
        {
            "is_authenticated": True,
            "user": {
                "display": user.get_full_name() or user.get_username(),
                "email": user.email,
                "username": user.get_username(),
            },
        }
    )
