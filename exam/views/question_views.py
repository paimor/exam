from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from ..forms import QuestionForm
from ..models import Question



@login_required(login_url='common:login')
def question_create(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.author = request.user
            question.create_date = timezone.now()
            question.save()
            return redirect('exam:index')
    else:
        form = QuestionForm()
    context = {'form': form}
    return render(request, 'exam/question_form.html', context)




@login_required(login_url='common:login')
def question_modify(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    if request.user != question.author:
        messages.error(request, '수 정 권 한 이 없 습 니 다')
        return redirect('exam:detail', question_id=question.id)
    if request.method == "POST":
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            question = form.save(commit=False)
            question.modify_date = timezone.now()  # 수 정 일 시 저 장
            question.save()
            return redirect('exam:detail', question_id=question.id)
    else:
        form = QuestionForm(instance=question)
    context = {'form': form}
    return render(request, 'exam/question_form.html', context)



@login_required(login_url='common:login')
def question_delete(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    if request.user != question.author:
        messages.error(request, '삭 제 권 한 이 없 습 니 다')
        return redirect('exam:detail', question_id=question.id)
    question.delete()
    return redirect('exam:index')


@login_required(login_url='common:login')
def question_vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    if request.user == question.author:
        messages.error(request, '본 인 이 작 성 한 글 은 추 천 할 수 없 습 니 다')
    else:
        question.voter.add(request.user)
    return redirect('exam:detail', question_id=question.id)


