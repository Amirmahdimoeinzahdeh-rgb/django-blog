from django.shortcuts import render,get_object_or_404
from app_blog.models import post
from django.utils import timezone
# Create your views here.
def post_list(request):
    now=timezone.now()
    posts=post.objects.filter(published_date__lte=now,status=True)
    context={'posts':posts}
    return render(request,'blog-home.html',context)

def post_detail(request,pk):
   posts = get_object_or_404(post,id=pk)
   posts.count_view +=1
   posts.save(update_fields=['count_view'])
   context={'post':posts}
   return render(request,'blog-single.html',context)

