import math
import random
from django.http import HttpResponse
from django.shortcuts import render
from .forms import PuzzleForm

def to_binary_8bit(s: str) -> str:
    return ' '.join(format(ord(c), '08b') for c in s)

def vowel_count(s: str) -> int:
    vowels = set('aeiouAEIOU')
    return sum(1 for ch in s if ch in vowels)

def health(request):
    return HttpResponse("OK")  # ALB health check endpoint

def index(request):
    context = {'form': PuzzleForm()}
    if request.method == 'POST':
        form = PuzzleForm(request.POST)
        if form.is_valid():
            number = form.cleaned_data['number']
            text = form.cleaned_data['text']

            # Number puzzle
            is_even = (number % 2 == 0)
            number_result = {
                'parity': 'even' if is_even else 'odd',
                'value': math.isqrt(number) if is_even and number >= 0 else (number ** 3),
                'operation': 'square root' if is_even else 'cube',
            }

            # Text puzzle
            binary_text = to_binary_8bit(text)
            vowels = vowel_count(text)

            # Treasure Hunt (1..100) using binary-search strategy
            secret = random.randint(1, 100)
            low, high = 1, 100
            attempts, steps = 0, []
            while True:
                guess = (low + high) // 2
                attempts += 1
                if guess < secret:
                    steps.append(f"Attempt {attempts}: {guess} (Too low!)")
                    low = guess + 1
                elif guess > secret:
                    steps.append(f"Attempt {attempts}: {guess} (Too high!)")
                    high = guess - 1
                else:
                    steps.append(f"Attempt {attempts}: {guess} (Correct!)")
                    break
            win = attempts <= 5

            context.update({
                'form': form,
                'submitted': True,
                'number': number,
                'text': text,
                'number_result': number_result,
                'binary_text': binary_text,
                'vowel_count': vowels,
                'secret': secret,
                'steps': steps,
                'attempts': attempts,
                'win': win,
            })
    return render(request, 'puzzle/form.html', context)
