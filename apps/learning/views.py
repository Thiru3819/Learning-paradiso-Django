from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import (
    Unit, Topic, TextContent, MCQQuestion, MCQAttempt,
    StudentNote, Bookmark, Department, Subject, NotesImage
)
from .forms import TextContentForm, MCQQuestionForm, StudentNoteForm
import json


def is_staff(user):
    """Check if user is staff."""
    return user.is_authenticated and user.role == 'staff'


def is_admin(user):
    """Check if user is admin."""
    return user.is_authenticated and user.role == 'admin'


def is_student(user):
    """Check if user is student."""
    return user.is_authenticated and user.role == 'student'


@login_required
def home(request):
    """Home page with units and topics."""
    units = Unit.objects.prefetch_related('topics').all()
    topics = Topic.objects.all()
    
    topic_access = {}
    if is_student(request.user):
        topic_access = get_topic_access_map(request.user)
    
    context = {
        'units': units,
        'topics': topics,
        'topic_access': topic_access,
    }
    
    return render(request, 'home.html', context)


@login_required
def topic_page(request, topic_slug):
    """Display topic with content, notes, and MCQs."""
    topic = get_object_or_404(Topic, slug=topic_slug)
    
    # Check access for students
    if is_student(request.user):
        topic_access = get_topic_access_map(request.user)
        if not topic_access.get(topic_slug, False):
            messages.warning(request, "This topic is locked. Score above 80% in the previous topic MCQ to unlock it.")
            return redirect('learning:home')
    
    text_content = getattr(topic, 'text_content', None)
    mcq_questions = MCQQuestion.objects.filter(topic=topic).order_by('order')
    notes_images = NotesImage.objects.filter(topic=topic).order_by('order')
    
    mcq_result = {}
    if is_student(request.user):
        try:
            latest_attempt = MCQAttempt.objects.filter(
                student=request.user,
                topic=topic
            ).latest('attempted_at')
            mcq_result = {
                'score': latest_attempt.score,
                'percentage': latest_attempt.percentage,
                'passed': latest_attempt.passed,
                'responses': latest_attempt.responses,
            }
        except MCQAttempt.DoesNotExist:
            pass
    
    context = {
        'topic': topic,
        'text_content': text_content,
        'mcq_questions': mcq_questions,
        'mcq_result': mcq_result,
        'notes_images': notes_images,
        'units': Unit.objects.all(),
    }
    
    return render(request, 'topic.html', context)


@login_required
def get_topic_access_map(user):
    """Get topic access for a student based on MCQ scores."""
    access_map = {}
    topics = Topic.objects.all().order_by('unit', 'order')
    
    for idx, topic in enumerate(topics):
        if idx == 0:
            # First topic is always accessible
            access_map[topic.slug] = True
        else:
            # Check if previous topic MCQ score >= 80%
            previous_topic = topics[idx - 1]
            try:
                attempt = MCQAttempt.objects.filter(
                    student=user,
                    topic=previous_topic
                ).latest('attempted_at')
                access_map[topic.slug] = attempt.percentage >= 80
            except MCQAttempt.DoesNotExist:
                access_map[topic.slug] = False
    
    return access_map


@login_required
@require_http_methods(["GET"])
def staff_page(request):
    """Staff dashboard."""
    if not is_staff(request.user):
        messages.error(request, "Access denied.")
        return redirect('learning:home')
    
    context = {}
    return render(request, 'staff.html', context)


@login_required
@require_http_methods(["GET"])
def admin_page(request):
    """Admin dashboard."""
    if not is_admin(request.user):
        messages.error(request, "Access denied.")
        return redirect('learning:home')
    
    total_users = User.objects.count()
    total_students = User.objects.filter(role='student').count()
    total_staff = User.objects.filter(role='staff').count()
    total_topics = Topic.objects.count()
    
    context = {
        'total_users': total_users,
        'total_students': total_students,
        'total_staff': total_staff,
        'total_topics': total_topics,
    }
    
    return render(request, 'admin.html', context)


@login_required
@require_http_methods(["POST"])
def save_mcq_attempt(request):
    """Save MCQ attempt and calculate score."""
    if not is_student(request.user):
        return JsonResponse({'success': False, 'error': 'Access denied'}, status=403)
    
    try:
        data = json.loads(request.body)
        topic_slug = data.get('topic_slug')
        responses = data.get('responses', {})
        
        topic = get_object_or_404(Topic, slug=topic_slug)
        mcq_questions = MCQQuestion.objects.filter(topic=topic)
        
        score = 0
        total = mcq_questions.count()
        
        for question in mcq_questions:
            selected_option = responses.get(str(question.id))
            if selected_option == question.correct_option:
                score += 1
        
        percentage = (score / total * 100) if total > 0 else 0
        passed = percentage >= 80
        
        attempt = MCQAttempt.objects.create(
            student=request.user,
            topic=topic,
            responses=responses,
            score=score,
            percentage=percentage,
            passed=passed,
        )
        
        return JsonResponse({
            'success': True,
            'score': score,
            'total': total,
            'percentage': percentage,
            'passed': passed,
        })
    
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=500)


# Import at the end to avoid circular imports
from apps.core.models import User
