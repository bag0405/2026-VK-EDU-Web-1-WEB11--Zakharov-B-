from django.shortcuts import render, get_object_or_404
from .models import Question, Tag
from .utils import paginate

POPULAR_TAGS = lambda: Tag.objects.all()[:10]
BEST_MEMBERS = lambda: ['Mr. Freeman', 'Dr. House', 'Bender', 'Queen Victoria', 'V Pupkin']


def index(request):
    questions = Question.objects.new()
    page = paginate(questions, request, 10)
    return render(request, 'questions/index.html', {
        'questions': page.object_list, 'page': page,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })


def hot(request):
    questions = Question.objects.hot()
    page = paginate(questions, request, 10)
    return render(request, 'questions/hot.html', {
        'questions': page.object_list, 'page': page,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })


def tag(request, tag_name):
    get_object_or_404(Tag, name=tag_name)
    questions = Question.objects.by_tag(tag_name)
    page = paginate(questions, request, 10)
    return render(request, 'questions/tag.html', {
        'questions': page.object_list, 'page': page, 'tag_name': tag_name,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })


def question(request, question_id):
    q = get_object_or_404(Question.objects.select_related('author', 'author__profile').prefetch_related('tags'), pk=question_id)
    answers = q.answers.select_related('author', 'author__profile').order_by('-is_correct', '-likes_count')
    page = paginate(answers, request, 10)
    return render(request, 'questions/question.html', {
        'question': q, 'answers': page.object_list, 'page': page,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })


def ask(request):
    return render(request, 'questions/ask.html', {
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })
