from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import DirectMessage, MessageThread
from .forms import DirectMessageForm
from apps.core.models import User


@login_required
def message_list(request):
    """List all message threads for the current user."""
    threads = MessageThread.objects.filter(
        Q(user1=request.user) | Q(user2=request.user)
    ).order_by('-last_message_at')
    
    context = {
        'threads': threads,
    }
    
    return render(request, 'messages/list.html', context)


@login_required
def message_thread(request, user_id):
    """View message thread with a specific user."""
    other_user = get_object_or_404(User, id=user_id)
    
    if other_user == request.user:
        return redirect('messaging:list')
    
    # Get or create thread
    thread, _ = MessageThread.objects.get_or_create(
        user1=min(request.user, other_user, key=lambda x: x.id),
        user2=max(request.user, other_user, key=lambda x: x.id),
    )
    
    # Mark received messages as read
    DirectMessage.objects.filter(
        recipient=request.user,
        sender=other_user,
        is_read=False
    ).update(is_read=True)
    
    # Get messages
    messages_in_thread = thread.get_messages()
    
    if request.method == 'POST':
        form = DirectMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user
            message.recipient = other_user
            message.save()
            
            thread.save()  # Update last_message_at
            
            return redirect('messaging:thread', user_id=user_id)
    else:
        form = DirectMessageForm()
    
    context = {
        'other_user': other_user,
        'messages': messages_in_thread,
        'form': form,
    }
    
    return render(request, 'messages/thread.html', context)


@login_required
def send_message(request):
    """API endpoint to send a message."""
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Method not allowed'}, status=405)
    
    try:
        import json
        data = json.loads(request.body)
        recipient_id = data.get('recipient_id')
        content = data.get('content', '').strip()
        subject = data.get('subject', '').strip()
        
        if not recipient_id or not content:
            return JsonResponse({'success': False, 'error': 'Missing required fields'}, status=400)
        
        recipient = get_object_or_404(User, id=recipient_id)
        
        if recipient == request.user:
            return JsonResponse({'success': False, 'error': 'Cannot send message to yourself'}, status=400)
        
        message = DirectMessage.objects.create(
            sender=request.user,
            recipient=recipient,
            subject=subject,
            content=content,
        )
        
        # Update or create thread
        thread, _ = MessageThread.objects.get_or_create(
            user1=min(request.user, recipient, key=lambda x: x.id),
            user2=max(request.user, recipient, key=lambda x: x.id),
        )
        thread.save()  # Update last_message_at
        
        return JsonResponse({
            'success': True,
            'message_id': message.id,
            'created_at': message.created_at.isoformat(),
        })
    
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)
