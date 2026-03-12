from django.urls import path
from app.product.views import (
    CategoryAPI, TypesAPI, ProductAPI
    # ProductCreateAPIView, ProductRetrieveAPIView, 
    # ProductUpdateAPIView, ProductDeleteAPIView,
    # CategoryCreateAPIView, CategoryRetrieveAPIView, 
    # CategoryUpdateAPIView, CategoryDeleteAPIView,
    # TypesCreateAPIView, TypesRetrieveAPIView, 
    # TypesUpdateAPIView, TypesDeleteAPIView,
)
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("product", ProductAPI, basename ='products'),
router.register("category", CategoryAPI, basename ='category')
router.register("types", TypesAPI, basename ='types')

urlpatterns = [
#     path("category-list", CategoryAPI.as_view(), name='category-list'),
#     path("type-list", TypesAPI.as_view(), name='type-list'),
    # path("product-list", ProductAPIView.as_view(), name='product-list'),

    # path('product-create', ProductCreateAPIView.as_view(), name='create'),
    # path('product-detail/<uuid:uuid>', ProductRetrieveAPIView.as_view(), name='detail'),
    # path('product-update/<uuid:uuid>/update', ProductUpdateAPIView.as_view(), name='update'),
    # path('product-delete/<uuid:uuid>/delete', ProductDeleteAPIView.as_view(), name='delete'),

    # path('category-create', CategoryCreateAPIView.as_view(), name='create'),
    # path('category-detail/<uuid:uuid>', CategoryRetrieveAPIView.as_view(), name='detail'),
    # path('category/update/<uuid:uuid>/', CategoryUpdateAPIView.as_view(), name = 'update'),
    # path('category-delete/<uuid:uuid>/delete', CategoryDeleteAPIView.as_view(), name='delete'),

    # path('types-create', TypesCreateAPIView.as_view(), name='create'),
    # path('types-detail/<uuid:uuid>', TypesRetrieveAPIView.as_view(), name='detail'),
    # path('types-update/<uuid:uuid>/update', TypesUpdateAPIView.as_view(), name='update'),
    # path('types-delete/<uuid:uuid>/delete', TypesDeleteAPIView.as_view(), name='delete'),
]
urlpatterns += router.urls