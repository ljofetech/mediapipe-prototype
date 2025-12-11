from django.urls import re_path

from .consumers import GestureConsumer

# This code snippet is defining a URL pattern for WebSocket connections in a Django application.
websocket_urlpatterns = [
    re_path(r"ws/gesture/$", GestureConsumer.as_asgi()),
]
