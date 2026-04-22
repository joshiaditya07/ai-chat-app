import json
import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

API_KEY = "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"

def index(request):
    return render(request, 'chat/index.html')

@csrf_exempt
def chat(request): 
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')

            response = requests.post(
                'https://openrouter.ai/api/v1/chat/completions',
                headers={
                    'Authorization': f'Bearer {API_KEY}',
                    'Content-Type': 'application/json',
                },
                json={
                    'model': 'openai/gpt-oss-120b:free',
                    'messages': [
                        {'role': 'user', 'content': user_message}
                    ]
                }
            )

            result = response.json()

            # Handle rate limit errors gracefully
            if 'error' in result:
                return JsonResponse({'reply': '⚠️ Too many messages! Please wait a few seconds and try again.'})

            reply = result['choices'][0]['message']['content']
            return JsonResponse({'reply': reply})

        except Exception as e:
            print("ERROR:", str(e))
            return JsonResponse({'reply': 'Something went wrong. Please try again!'})