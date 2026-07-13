import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from navigator.matcher import match_query

def chat_home(request):
    return render(request, 'navigator/chat.html')

@require_POST
def chat_message(request):
    try:
        data = json.loads(request.body)
        query = data.get('query', '').strip()
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
        
    if not query:
        return JsonResponse({'error': 'Query cannot be empty'}, status=400)
        
    matched_service = match_query(query)
    
    if matched_service:
        return JsonResponse({
            'status': 'success',
            'matched': True,
            'service': {
                'agency': matched_service.agency,
                'service_name': matched_service.service_name,
                'requirements': matched_service.requirements,
                'fees': matched_service.fees,
                'processing_time': matched_service.processing_time,
                'office_location': matched_service.office_location,
                'source_url': matched_service.source_url,
                'last_verified': matched_service.last_verified.strftime('%Y-%m-%d'),
            }
        })
    else:
        return JsonResponse({
            'status': 'success',
            'matched': False,
            'message': "I don't have verified info on that yet. Try asking about other services like NBI clearance, passport, SSS, PhilHealth, Pag-IBIG, TIN, or National ID."
        })
