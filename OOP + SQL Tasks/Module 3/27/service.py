from repository import Repository

repository = Repository()

class CustomerService:

    def add_customer(self, name):
        sql =("INSERT INTO customers (name) VALUES (%s)")
        val = (name,)

        repository.insert_data(sql, val)

    def display_customers(self):
        return repository.get_all("customers")

    def search_customer(self, id):
        return repository.get_by_id("customers", id)

    def update_customer(self, id, name):
        sql = ("UPDATE customers SET name = %s WHERE id = %s")
        val = (name, id)

        repository.update_record(sql, val)

    def delete_customer(self, id):
        repository.delete_record("customers", id)

class ProductService:

    def add_product(self, name, price):
        sql = ("INSERT INTO products (name, price) VALUES (%s, %s)")
        val = (name, price)

        repository.insert_data(sql, val)

    def display_products(self):
        return repository.get_all("products")

    def search_product(self, id):
        return repository.get_by_id("products", id)

    def update_product(self, id, name, price):
        sql = ("UPDATE products SET name = %s, price = %s WHERE id = %s")
        val = (name, price, id)

        repository.update_record(sql, val)

    def delete_product(self, id):
        repository.delete_record("products", id)

class OrderService:

    def add_order(self, customer_id, status, order_date):
        sql = ("INSERT INTO orders (customer_id, status, order_date) VALUES (%s, %s, %s)")
        val = (customer_id, status, order_date)

        repository.insert_data(sql, val)

    def display_order(self):
        return repository.get_all("orders")

    def search_order(self, id):
        return repository.get_by_id("orders", id)

    def update_order(self, id, customer_id, status, order_date):
        sql = ("UPDATE orders SET customer_id = %s, status = %s, order_date = %s WHERE id = %s")
        val = (customer_id, status, order_date, id)

        repository.update_record(sql, val)

    def delete_order(self, id):
        repository.delete_record("orders", id)