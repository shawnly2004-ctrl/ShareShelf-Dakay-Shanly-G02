from .models import Notification


def unread_notification_count(request):
    user = getattr(request, 'user', None)
    if user is None or not user.is_authenticated or user.role != 'member':
        return {'unread_notification_count': 0}

    return {
        'unread_notification_count': Notification.objects.filter(
            user=user,
            is_read=False,
        ).count(),
    }
