from django.http import JsonResponse

from .hand_detector import detect_gesture


def get_gesture(request):
    data = detect_gesture()
    return JsonResponse(data)
