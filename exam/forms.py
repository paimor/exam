from django import forms
from exam.models import Answer,Question
class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question # 사 용 할 모 델
        fields = ['subject', 'content']

        labels = {
            'subject': '제 목',
            'content': '내 용',
        }
class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = ['content']
        labels = {
            'content': '답 변 내 용',
        }