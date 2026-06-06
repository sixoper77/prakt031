from django.views.generic import ListView, DetailView
from django.db.models import Count, Avg
from .models import MenuItem

class MenuItemListView(ListView):
    model = MenuItem
    template_name = 'pizzeria/menuitem_list.html'
    context_object_name = 'menu_items'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset().select_related('category')
        search_query = self.request.GET.get('search')
        if search_query:
            queryset = queryset.filter(name__icontains=search_query)
        
        queryset = queryset.annotate(order_count=Count('orders')).order_by('category__name', 'name')
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        context['avg_price'] = MenuItem.objects.aggregate(Avg('price'))['price__avg']
        return context

class MenuItemDetailView(DetailView):
    model = MenuItem
    template_name = 'pizzeria/menuitem_detail.html'
    context_object_name = 'item'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['recent_orders'] = self.object.orders.all().order_by('-date')[:5]
        return context
