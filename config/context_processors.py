from django.conf import settings


def app_context(request):
    """Add app-wide context variables."""
    return {
        'app_name': settings.APP_NAME,
    }
