from django.urls import path
from . import views

urlpatterns = [
    path('items/mine/', views.my_items_view, name='my_items'),
    path('items/new/', views.item_create_view, name='item_create'),
    path('items/<int:pk>/', views.item_detail_view, name='item_detail'),
    path('items/<int:pk>/edit/', views.item_edit_view, name='item_edit'),
    path('items/<int:pk>/toggle/', views.item_toggle_view, name='item_toggle'),
    path('items/<int:pk>/delete/', views.item_delete_view, name='item_delete'),
    path('items/browse/', views.browse_items_view, name='browse_items'),
    path('items/admin/', views.admin_items_view, name='admin_items'),
    path('items/admin/<int:pk>/delete/', views.admin_item_delete_view, name='admin_item_delete'),
    path('items/<int:pk>/request/', views.request_create_view, name='request_create'),
    path('requests/mine/', views.my_requests_view, name='my_requests'),
    path('requests/incoming/', views.incoming_requests_view, name='incoming_requests'),
    path('requests/updates/', views.request_updates_view, name='request_updates'),
    path('requests/<int:pk>/respond/', views.request_respond_view, name='request_respond'),
    path('requests/<int:pk>/cancel/', views.request_cancel_view, name='request_cancel'),
    path(
        'requests/<int:pk>/handoff/<str:handoff_type>/',
        views.handoff_confirm_view,
        name='handoff_confirm',
    ),
    path('requests/<int:pk>/rating/', views.rating_create_view, name='rating_create'),
    path('notifications/', views.notifications_view, name='notifications'),
    path(
        'notifications/<int:pk>/read/',
        views.notification_mark_read_view,
        name='notification_mark_read',
    ),
    path(
        'notifications/read-all/',
        views.notifications_mark_all_read_view,
        name='notifications_mark_all_read',
    ),
    path('wishlists/', views.wishlists_view, name='wishlists'),
    path(
        'wishlists/<int:pk>/toggle/',
        views.wishlist_toggle_view,
        name='wishlist_toggle',
    ),
    path(
        'wishlists/<int:pk>/delete/',
        views.wishlist_delete_view,
        name='wishlist_delete',
    ),
    path('requests/admin/', views.admin_requests_view, name='admin_requests'),
]