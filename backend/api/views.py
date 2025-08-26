from rest_framework import generics
from .models import Transaction
from .serializers import TransactionSerializers

# Liste et création
class TransactionListCreateView(generics.ListCreateAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializers

# Détail (GET, PUT, DELETE)
class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializers
    lookup_field = 'id'  # correspond à <uuid:id> dans l'URL
