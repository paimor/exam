from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404
from ..models import Question
from django.db.models import Q

def index(request):
    page = request.GET.get('page', '1')
    kw = request.GET.get('kw', '')# 페 이 지
    question_list = Question.objects.order_by('-create_date')
    if kw:
        question_list = question_list.filter(
            Q(subject__icontains=kw) |  # 제 목 검 색
            Q(content__icontains=kw) |  # 내 용 검 색
            Q(answer__content__icontains=kw) |  # 답 변 내 용 검 색
            Q(author__username__icontains=kw) |  # 질 문 글 쓴 이 검 색
            Q(answer__author__username__icontains=kw)  # 답 변 글 쓴 이 검 색
        ).distinct()
    paginator = Paginator(question_list, 10)  # 페 이 지 당 10개 씩 보 여 주 기
    page_obj = paginator.get_page(page)

    context = {'question_list': page_obj, 'page': page, 'kw': kw}
    return render(request, 'exam/question_list.html', context)



def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    context = {'question': question}
    return render(request, 'exam/question_detail.html', context)

