from django import forms
from .models import Question, Answer, Tag


class AskForm(forms.ModelForm):
    tags = forms.CharField(
        label='Теги',
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Через запятую, до 5 тегов'}),
        help_text='Через запятую, до 5 тегов.',
    )

    class Meta:
        model = Question
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 6}),
        }

    def clean_tags(self):
        raw = self.cleaned_data.get('tags', '')
        names = [t.strip() for t in raw.split(',') if t.strip()]
        if len(names) > 5:
            raise forms.ValidationError('Можно указать не более 5 тегов.')
        for name in names:
            if len(name) > 64:
                raise forms.ValidationError(f'Тег слишком длинный (макс. 64 символа).')
        return names

    def save(self, author, commit=True):
        question = super().save(commit=False)
        question.author = author
        if commit:
            question.save()
            for name in self.cleaned_data.get('tags', []):
                tag, _ = Tag.objects.get_or_create(name=name)
                question.tags.add(tag)
        return question


class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Напишите ваш ответ...',
            }),
        }

    def save(self, author, question, commit=True):
        answer = super().save(commit=False)
        answer.author = author
        answer.question = question
        if commit:
            answer.save()
            question.answers_count = question.answers.count()
            question.save(update_fields=['answers_count'])
        return answer
