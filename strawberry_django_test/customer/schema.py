from typing import List

import strawberry
import strawberry_django
from strawberry import auto

from .models import Customer

@strawberry_django.type(Customer)
class CustomerType:
    id: auto
    username: auto
    name: auto
    signup_date: auto
    total_purchases: auto

@strawberry.type
class Query:
    customers: List[CustomerType] = strawberry_django.field()

@strawberry_django.input(Customer)
class CustomerInput:
    username: auto
    name: auto
    signup_date: auto
    total_purchases: auto

@strawberry_django.input(Customer)
class CustomerUpdateInput:
    username: str | None = None
    name: str | None = None
    signup_date: str | None = None
    total_purchases: str | None = None

@strawberry.type
class Mutation:
    create_customer: CustomerType = strawberry_django.mutations.create(CustomerInput)
    
    # Custom update mutation
    @strawberry.mutation
    def update_customer(self, customer_id: int, data: CustomerUpdateInput) -> CustomerType:
        from dataclasses import asdict
        try:
            customer = Customer.objects.get(id=customer_id)
            for key, value in asdict(data).items():
                if value is not None:
                    setattr(customer, key, value)

            customer.save()

            return customer
        except Customer.DoesNotExist:
            raise Exception("Not Found")

    # Custom delete mutation
    @strawberry.mutation
    def delete_customer(self, customer_id: int) -> bool:
        try:
            customer = Customer.objects.get(pk=customer_id)
            customer.delete()

            return True
        except Customer.DoesNotExist:
            raise Exception("Not Found")

schema = strawberry.Schema(query=Query, mutation=Mutation)