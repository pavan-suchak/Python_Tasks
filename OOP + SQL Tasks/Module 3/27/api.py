from service import CustomerService, ProductService, OrderService

customer= CustomerService()
product = ProductService()
order = OrderService()

print("1. Customer CRUD Operation")

customer.add_customer("Mayank")
print(customer.display_customers())

customer.update_customer(8, "Mohit")
print(customer.display_customers())

print(customer.search_customer(8))

customer.delete_customer(8)
print(customer.display_customers())

print("2.. Product CRUD Operation")

product.add_product("SSD", 5000)
print(product.display_products())

product.update_product(7, "HDD", 6000)
print(product.display_products())

print(product.search_product(7))

product.delete_product(7)
print(product.display_products())

print("3. Order CRUD Operation")

order.add_order(1, "Pending", "2026-10-15")
print(order.display_order())

order.update_order(7, 2, "Completed", "2026-10-15")
print(order.display_order())

print(order.search_order(7))

order.delete_order(7)
print(order.display_order())