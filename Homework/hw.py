
def online(name, product, quantity, price, shipping, discount):

    product_total = quantity * price
    discount_amount = product_total * discount / 100
    final_product_price = product_total - discount_amount
    grand_total = final_product_price + shipping


    print(" ONLINE SHOPPING ")
 

    print(f"Customer Name : {name}")
    print(f"Product Name : {product}")
    print(f"Quantity : {quantity}")
    print(f"Unit Price ($) : {price}")



    print(f"Product Total ($) : {product_total}")
    print(f"Discount (%) : {discount}")
    print(f"Discount Amount ($) : {discount_amount}")
    print(f"Final Product ($) : {final_product_price}")
    print(f"Shipping Fee ($) : {shipping}")



    print(f"Grand Total ($) : {grand_total}")



name = input("Enter customer name : ")
product = input("Enter product name : ")
quantity = int(input("Enter quantity : "))
price = float(input("Enter unit price : "))
shipping = float(input("Enter shipping fee : "))
discount = float(input("Enter discount percentage : "))

online(name, product, quantity, price, shipping, discount)
