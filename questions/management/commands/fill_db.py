import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from faker import Faker
from questions.models import Question, Answer, Tag, QuestionLike, AnswerLike
from core.models import Profile


class Command(BaseCommand):
    help = 'Fill database with test data. Usage: python manage.py fill_db <ratio>'

    def add_arguments(self, parser):
        parser.add_argument('ratio', type=int, help='Fill ratio')

    def handle(self, *args, **options):
        fake = Faker()
        ratio = options['ratio']

        self.stdout.write(f'Filling DB with ratio={ratio}...')

        # Tags: ratio
        self.stdout.write(f'Creating {ratio} tags...')
        tags = []
        tag_names = set()
        while len(tag_names) < ratio:
            tag_names.add(fake.word() + str(len(tag_names)))
        tag_objs = [Tag(name=name) for name in tag_names]
        Tag.objects.bulk_create(tag_objs, ignore_conflicts=True)
        tags = list(Tag.objects.all()[:ratio])

        # Users: ratio
        self.stdout.write(f'Creating {ratio} users...')
        existing = User.objects.count()
        users = []
        for i in range(ratio):
            users.append(User(
                username=f'user_{existing + i}',
                email=fake.email(),
            ))
        User.objects.bulk_create(users, ignore_conflicts=True)
        users = list(User.objects.all()[:ratio + existing])

        # Profiles
        self.stdout.write('Creating profiles...')
        existing_profiles = set(Profile.objects.values_list('user_id', flat=True))
        profiles = []
        for u in users:
            if u.id not in existing_profiles:
                profiles.append(Profile(user=u))
        if profiles:
            Profile.objects.bulk_create(profiles, ignore_conflicts=True)

        # Questions: ratio * 10
        num_q = ratio * 10
        self.stdout.write(f'Creating {num_q} questions...')
        questions = []
        for i in range(num_q):
            questions.append(Question(
                author=random.choice(users),
                title=fake.sentence(nb_words=6),
                text=fake.paragraph(nb_sentences=4),
            ))
        Question.objects.bulk_create(questions)
        question_ids = list(Question.objects.values_list('id', flat=True)[:num_q])

        # Question-Tag relations
        self.stdout.write('Assigning tags...')
        ThroughModel = Question.tags.through
        relations = []
        for qid in question_ids:
            for tag in random.sample(tags, min(3, len(tags))):
                relations.append(ThroughModel(question_id=qid, tag_id=tag.id))
        ThroughModel.objects.bulk_create(relations, ignore_conflicts=True)

        # Answers: ratio * 100
        num_a = ratio * 100
        self.stdout.write(f'Creating {num_a} answers...')
        BATCH = 10000
        for start in range(0, num_a, BATCH):
            batch = []
            for i in range(min(BATCH, num_a - start)):
                batch.append(Answer(
                    question_id=random.choice(question_ids),
                    author=random.choice(users),
                    text=fake.paragraph(nb_sentences=3),
                ))
            Answer.objects.bulk_create(batch)

        # Update answers_count
        self.stdout.write('Updating answer counts...')
        from django.db.models import Count
        for q in Question.objects.annotate(cnt=Count('answers')):
            q.answers_count = q.cnt
        Question.objects.bulk_update(
            Question.objects.annotate(cnt=Count('answers')), ['answers_count']
        ) if False else None
        # Simpler approach:
        from django.db import connection
        with connection.cursor() as c:
            c.execute('''
                UPDATE questions_question SET answers_count = (
                    SELECT COUNT(*) FROM questions_answer WHERE questions_answer.question_id = questions_question.id
                )
            ''')

        # Likes: ratio * 200
        num_likes = ratio * 200
        self.stdout.write(f'Creating {num_likes} likes...')
        answer_ids = list(Answer.objects.values_list('id', flat=True)[:num_a])

        # Half question likes, half answer likes
        q_likes = []
        seen_q = set()
        attempts = 0
        while len(q_likes) < num_likes // 2 and attempts < num_likes * 3:
            attempts += 1
            uid = random.choice(users).id
            qid = random.choice(question_ids)
            key = (uid, qid)
            if key not in seen_q:
                seen_q.add(key)
                q_likes.append(QuestionLike(user_id=uid, question_id=qid, value=random.choice([1, -1])))
        QuestionLike.objects.bulk_create(q_likes, ignore_conflicts=True)

        a_likes = []
        seen_a = set()
        attempts = 0
        while len(a_likes) < num_likes // 2 and attempts < num_likes * 3:
            attempts += 1
            uid = random.choice(users).id
            aid = random.choice(answer_ids) if answer_ids else 1
            key = (uid, aid)
            if key not in seen_a:
                seen_a.add(key)
                a_likes.append(AnswerLike(user_id=uid, answer_id=aid, value=random.choice([1, -1])))
        AnswerLike.objects.bulk_create(a_likes, ignore_conflicts=True)

        # Update likes_count
        self.stdout.write('Updating like counts...')
        with connection.cursor() as c:
            c.execute('''
                UPDATE questions_question SET likes_count = (
                    SELECT COALESCE(SUM(value), 0) FROM questions_questionlike WHERE questions_questionlike.question_id = questions_question.id
                )
            ''')
            c.execute('''
                UPDATE questions_answer SET likes_count = (
                    SELECT COALESCE(SUM(value), 0) FROM questions_answerlike WHERE questions_answerlike.answer_id = questions_answer.id
                )
            ''')

        self.stdout.write(self.style.SUCCESS('Done!'))
