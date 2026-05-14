from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .models import Question, Tag
from .forms import AskForm, AnswerForm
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
    q = get_object_or_404(
        Question.objects.select_related('author', 'author__profile').prefetch_related('tags'),
        pk=question_id,
    )

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect(f"{reverse('login')}?next={reverse('question', kwargs={'question_id': question_id})}")
        form = AnswerForm(data=request.POST)
        if form.is_valid():
            answer = form.save(author=request.user, question=q)
            answer_ids = list(
                q.answers.order_by('-is_correct', '-likes_count').values_list('id', flat=True)
            )
            try:
                page_num = answer_ids.index(answer.pk) // 10 + 1
            except ValueError:
                page_num = 1
            url = reverse('question', kwargs={'question_id': question_id})
            return redirect(f'{url}?page={page_num}#answer-{answer.pk}')
    else:
        form = AnswerForm()

    answers = q.answers.select_related('author', 'author__profile').order_by('-is_correct', '-likes_count')
    page = paginate(answers, request, 10)
    return render(request, 'questions/question.html', {
        'question': q, 'answers': page.object_list, 'page': page,
        'form': form,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })


@login_required
def ask(request):
    if request.method == 'POST':
        form = AskForm(data=request.POST)
        if form.is_valid():
            q = form.save(author=request.user)
            return redirect('question', question_id=q.pk)
    else:
        form = AskForm()
    return render(request, 'questions/ask.html', {
        'form': form,
        'popular_tags': POPULAR_TAGS(), 'best_members': BEST_MEMBERS(),
    })
