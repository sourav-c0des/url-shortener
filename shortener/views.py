import string
import random

from django.shortcuts import render, redirect, get_object_or_404
from .models import ShortURL

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choice(chars) for _ in range(length))
        if not ShortURL.objects.filter(short_code=code).exists():
            return code

def home(request):
    context = {}

    if request.method == 'POST':
        original_url = request.POST.get('original_url')

        # Basic validation
        if original_url:
            # Check if already exists
            obj, created = ShortURL.objects.get_or_create(original_url=original_url)

            if created:
                obj.short_code = generate_short_code()
                obj.save()

            context['short_url'] = request.build_absolute_uri('/' + obj.short_code + '/')
        else:
            context['error'] = "Please enter a valid URL."

    return render(request, 'shortener/home.html', context)


def redirect_to_original(request, code):
    url_obj = get_object_or_404(ShortURL, short_code=code)
    return redirect(url_obj.original_url)
