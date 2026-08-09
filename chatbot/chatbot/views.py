from django.shortcuts import render
import requests

def chatbot(request):

    answer = ""

    if request.method == "POST":

        api_key = "AIzaSyBhX2qBR4v_QDprjWXnIU3V8bMa0qpl8jE"

        URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash:generateContent?key={api_key}"

        user_input = request.POST.get("question")

        payload = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {
                            "text": user_input
                        }
                    ]
                }
            ]
        }

        response = requests.post(URL, json=payload)

        if response.status_code == 200:
            data = response.json()
            answer = data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            answer = "Something went wrong."

    return render(request, "chat.html", {"answer": answer})