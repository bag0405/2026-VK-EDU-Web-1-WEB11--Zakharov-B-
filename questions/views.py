from django.shortcuts import render
from .utils import paginate

QUESTIONS = []
for i in range(1, 31):
    QUESTIONS.append({
        'id': i,
        'title': f'Question title #{i}',
        'text': f'This is the text of question #{i}. It contains some details about the problem.',
        'answers_count': i % 7,
        'likes': i * 2 - 5,
        'tags': [{'name': 'python'}, {'name': 'django'}] if i % 2 == 0 else [{'name': 'mysql'}, {'name': 'perl'}],
        'author': f'User{i % 5}',
        'created': f'{i} hours ago',
    })

ANSWERS = []
for i in range(1, 21):
    ANSWERS.append({
        'id': i,
        'text': f'This is answer #{i}. It provides a solution to the question.',
        'author': f'User{i % 4}',
        'likes': i * 3 - 2,
        'is_correct': i == 1,
        'created': f'{i * 10} min ago',
    })

POPULAR_TAGS = ['python', 'django', 'mysql', 'perl', 'TechnoPark', 'Mail.Ru', 'Firefox', 'black-jack']
BEST_MEMBERS = ['Mr. Freeman', 'Dr. House', 'Bender', 'Queen Victoria', 'V Pupkin']


def index(request):
    page = paginate(QUESTIONS, request, 5)
    return render(request, 'questions/index.html', {
        'questions': page.object_list,
        'page': page,
        'popular_tags': POPULAR_TAGS,
        'best_members': BEST_MEMBERS,
    })


def hot(request):
    hot_questions = sorted(QUESTIONS, key=lambda q: q['likes'], reverse=True)
    page = paginate(hot_questions, request, 5)
    return render(request, 'questions/hot.html', {
        'questions': page.object_list,
        'page': page,
        'popular_tags': POPULAR_TAGS,
        'best_members': BEST_MEMBERS,
    })


def tag(request, tag_name):
    tagged = [q for q in QUESTIONS if any(t['name'] == tag_name for t in q['tags'])]
    page = paginate(tagged, request, 5)
    return render(request, 'questions/tag.html', {
        'questions': page.object_list,
        'page': page,
        'tag_name': tag_name,
        'popular_tags': POPULAR_TAGS,
        'best_members': BEST_MEMBERS,
    })


def question(request, question_id):
    q = None
    for item in QUESTIONS:
        if item['id'] == question_id:
            q = item
            break
    if q is None:
        q = QUESTIONS[0]

    page = paginate(ANSWERS, request, 5)
    return render(request, 'questions/question.html', {
        'question': q,
        'answers': page.object_list,
        'page': page,
        'popular_tags': POPULAR_TAGS,
        'best_members': BEST_MEMBERS,
    })


def ask(request):
    return render(request, 'questions/ask.html', {
        'popular_tags': POPULAR_TAGS,
        'best_members': BEST_MEMBERS,
    })
