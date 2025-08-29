from django.db import connection
from contextlib import closing



def dictfetchall(cursor):
    columns=[col[0] for col in cursor.description]
    return[
        dict(zip(columns,row)) for row in cursor.fetchall()
    ]


def dictfetchone(cursor):
    row=cursor.fetchone()
    if row is None:
        return False
    columns=[col[0] for col in cursor.description]
    return dict(zip(columns,row))



def get_categories():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * from app_for_users_category""")
        categories=dictfetchall(cursor)
        return categories


def get_users():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT * from app_for_users_user""")
        users=dictfetchall(cursor)
        return users

def get_products():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT app_for_users_product.id, app_for_users_product.title, app_for_users_product.description, 
       app_for_users_product.cost, app_for_users_product.price, 
        app_for_users_category.name as category_name, app_for_users_product.image as image FROM app_for_users_product
        left join app_for_users_category on app_for_users_product.category_id = app_for_users_category.id""")
        product = dictfetchall(cursor)
        return product


def get_order():
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT app_for_users_order.id, app_for_users_order.costumer_id, app_for_users_order.address, 
       app_for_users_order.status, app_for_users_order.payment_type, app_for_users_order.created_at,
        app_for_users_user.first_name as user_name FROM app_for_users_order
        left join app_for_users_user on app_for_users_order.costumer_id = app_for_users_user.id""")
        order = dictfetchall(cursor)
        return order


def get_order_by_user(id):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""SELECT app_for_users_order.id,app_for_users_costumer.first_name, app_for_users_costumer.last_name, app_for_users_order.address, 
        app_for_users_order.status, app_for_users_order.payment_type,app_for_users_order.created_at,
        INNER JOIN app_for_users_costumer ON app_for_users_costumer_id=app_for_users_order.costumer_id
        where app_for_users_order.costumer_id=%s""", [id])
        order=dictfetchall(cursor)
        return order

def get_order_product(id):
    with closing(connection.cursor()) as cursor:
        cursor.execute("""
        SELECT app_for_users_order_item.count, app_for_users_order_item.price,
        app_for_users_order_item.created_at, app_for_users_product.title from app_for_users_order_item
         INNER JOIN app_for_users_product on app_for_users_order_item.product_id=app_for_users_product.id where order_id=%s""",[id])
        order_item=dictfetchall(cursor)
        return order_item


def get_table():
    with closing(connection.cursor())  as cursor:
        cursor.execute("""
        SELECT app_for_users_order_item.product_id,
        COUNT(app_for_users_order_item.product_id),app_for_users_product.title
        FROM app_for_users_order_item INNER JOIN app_for_users_product ON app_for_users_order_item.product_id=app_for_users_product.id
        GROUP BY app_for_users_order_item.product_id, app_for_users_product.title
        ORDER BY count DESC limit 10
        """)
        table=dictfetchall(cursor)
        return table