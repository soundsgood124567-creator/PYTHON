product_barcode = " "
product_name= " "
product_price= " "
product_cate= " "
product_qty= " "
search_barcode = " "
update_barcode = " "
delete_barcode = " "
sale_barcode = " "
sale_price = " "
sale_qty = " "
sale_cate = " "
def add_pro():
    global product_barcode,product_name,product_price,product_cate,product_qty
    product_barcode=int(input("Enter the product barcode : "))
    product_name=input("Enter the product name : ")
    product_price=int(input("Enter the product price : "))
    product_cate=input("Enter the product category : ")
    product_qty=int(input("Enter the product qunatity : "))

def show_pro():
    global product_barcode,product_name,product_price,product_cate,product_qty
    print(f"product barcode : {product_barcode}")
    print(f"product name : {product_name}")
    print(f"product product price : {product_price}")
    print(f"product category : {product_cate}")
    print(f"product qunatity : {product_qty}")

def search_pro(search_barcode):


    if search_barcode == product_barcode:
        show_pro()
    else:
        print("wrong barcode")

def update_pro(update_barcode):
    
    if update_barcode == product_barcode:
        add_pro()
    else:
         print("wrong barcode")

def delete_pro(delete_barcode):
    global product_barcode,product_name,product_price,product_cate,product_qty
    if delete_barcode == product_barcode:
        product_barcode = " "
        product_name= " "
        product_price= " "
        product_cate= " "
        product_qty= " "

    else :
        print("wrong barcode")


def order():

    global sale_barcode,sale_price,sale_qty,sale_cate
    sale_barcode = int(input("Enter the barcode : "))
    sale_price = int(input("Enter the price : " ))
    sale_qty = int(input(" Enter the quantity : "))
    sale_cate =input("Enter the category : ")

def show_order():
    print (f"barcode : {sale_barcode}")
    print (f"price : {sale_price}")
    print (f"quantity : {sale_qty}")
    print (f"category : {sale_cate}")

def calculate(sale_price,sale_qty):
    #global sale_price,sale_qty
    total = sale_price * sale_qty
    print (f"total payment is : {total}")

while True :
    print("1.product management ")
    print("2.sales management ")
    print("3.exits ")

    main=int(input("Enter a option (1,2,3) : " ))

    match main:
        case 1:
            print("1. add product")
            print("2. show product")
            print("3. search product")
            print("4. update product")
            print("5. delete product")
            print("6. exit product")
            product=int(input("Enter a option(1,2,3,4,5,6) : "))
            match product:
                case 1 :
                    add_pro()
                case 2 :
                    show_pro()
                case 3:
                    search_barcode = int(input("Enter barcode to search : "))
                    search_pro(search_barcode)
                case 4: 
                    update_barcode = int(input("Enter barcode to search : ")) 
                    update_pro(update_barcode)
                case 5:
                    delete_barcode = int(input("Enter product barcode to delete : "))
                    delete_pro(delete_barcode)
        case  2:
            print("1.user order")
            print("2.show order")
            print("3.caculate total")
            print("4.exit")
            sale=int(input("Enter a choice(1,2,3,4) : "))
            match sale:
                case 1:
                    order()
                case  2:
                    show_order()
                case 3 :
                    calculate(sale_price,sale_qty)
                case 4 :
                    break
