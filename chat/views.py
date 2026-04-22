import json
import os
import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY", "")
MODELS = [
    'openai/gpt-oss-120b:free',
    'google/gemma-3-4b-it:free',
    'deepseek/deepseek-r1-0528-qwen3-8b:free',
    'meta-llama/llama-3.2-3b-instruct:free',
]

def index(request):
    return render(request, 'chat/index.html')

@csrf_exempt
def chat(request):
    if request.method == 'POST':
        try:
            if not API_KEY:
                return JsonResponse({'reply': 'Server is missing OPENROUTER_API_KEY. Set it in your environment and restart.'}, status=500)

            data = json.loads(request.body)
            user_message = data.get('message', '')

            # Try each model until one works
            for model in MODELS:
                response = requests.post(
                    'https://openrouter.ai/api/v1/chat/completions',
                    headers={
                        'Authorization': f'Bearer {API_KEY}',
                        'Content-Type': 'application/json',
                    },
                    json={
                        'model': model,
                        'messages': [
                            {'role': 'system', 'content': 'You are a helpful assistant.'},
                            {'role': 'user', 'content': user_message}
                        ]
                    }
                )

                result = response.json()
                print(f"Model: {model} → {result.get('error', {}).get('message', 'OK')}")

                # If no error use this model's response
                if 'error' not in result:
                    reply = result['choices'][0]['message']['content']
                    return JsonResponse({'reply': reply})

            # If all models failed
            return JsonResponse({'reply': '⚠️ All models are busy right now. Please wait a few seconds and try again!'})

        except Exception as e:
            print("ERROR:", str(e))
            return JsonResponse({'reply': 'Something went wrong. Please try again!'})