# pro_barcod = " "
# pro_name = " "
# pro_type = " "
# pro_price = " "
# pro_qty = " "
# pro_expired = " "

def add_pro():

    global pro_barcod, pro_name, pro_type, pro_price, pro_qty, pro_expired

    pro_barcod=int(input("Enther the product barcode : "))
    pro_name=input("Enter the product name : ")
    pro_type=input("Enter the product type : ")
    pro_price=int(input("Enter the product price : "))
    pro_qty=int(input("Enter the product quntitiy : "))
    pro_expired=int(input("Enter the product expired  : "))

def show_pro():
    print(f"product barcode : {pro_barcod}")
    print(f"product name : {pro_name}")
    print(f"product typr : {pro_type}")
    print(f"product price : {pro_price}")
    print(f"product quantity : {pro_qty}")
    print(f"product expired : {pro_expired}")

def update_pro():
    up_barcod=int(input("Enther the product barcode to update : "))
    if up_barcod == pro_barcod:
        add_pro()
    else:
        print("Invalid barcode")

def delete_pro():
    global pro_barcod, pro_name, pro_type, pro_price, pro_qty, pro_expired

    del_barcode = int(input("Enther the product barcode to delete : "))
    if del_barcode == pro_barcod:
        pro_barcod = " "
        pro_name = " "
        pro_type = " "
        pro_price = " "
        pro_qty = " "
        pro_expired = " "
    else:
        print("Invalid barcode")


while True:

    print("1. add product")
    print("2. show product")
    print("3. update product")
    print("4. delete product")
    choice=int(input("Enter a choice(1,2,3,4) : "))

    match choice:
        case 1:
            add_pro()
        case 2:
            show_pro()
        case 3:
            update_pro()
        case 4:
            delete_pro()
        case _ :
            print("Invalid choice")