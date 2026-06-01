from django.shortcuts import render
from django.http import JsonResponse

def home(request):
    return render(request, 'chatbot/index.html')

def chatbot_response(request):
    user_message = request.GET.get('message')

    if "hello" in user_message.lower():
        response = "Hello! How can I help you?"
    
    elif "fees" in user_message.lower():
        response = "The tuition fee is ₹50,000 per year."

    elif "exam" in user_message.lower():
        response = "Semester exams start in April."

    elif "placement" in user_message.lower():
        response = "Placement training starts in the 6th semester."

    elif "timing" in user_message.lower():
        response = "College timing is 9 AM to 4 PM."

    elif "college name" in user_message.lower():
        response = "The college name is Government Arts Collage."

    elif "hi" in user_message.lower():
        response = "Hey! its Caren how can i help you ?."


    else:
        response = "Sorry, I didn't understand your question."

    return JsonResponse({"response": response})