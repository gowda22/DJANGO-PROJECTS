from functools import wraps

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def staff_required(view_function):
    """Require login and allow only staff users to change records."""
    @login_required
    @wraps(view_function)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return render(request, "403.html", status=403)
        return view_function(request, *args, **kwargs)

    return wrapper
