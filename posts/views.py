from django.views.generic import ListView, DetailView
from django.shortcuts import redirect
from django.contrib import messages
from .models import Post
from .forms import CommentForm

class PostListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'
    paginate_by = 5

class PostDetailView(DetailView):
    model = Post
    template_name = 'posts/post_detail.html'
    context_object_name = 'post'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['comment_form'] = CommentForm()
        ctx['comments'] = self.object.comments.filter(approved=True)
        return ctx

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = self.object
            comment.save()
            messages.success(request, 'Комментарий отправлен на модерацию')
            return redirect('post-detail', pk=self.object.pk)
        return self.render_to_response(self.get_context_data(comment_form=form))
