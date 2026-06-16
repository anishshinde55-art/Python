def main():
    try:

         a=int(input('Enter a number'))
         print(a)
         return

    except Exception as e:
         print(e)
         return

    finally:
         print("I am inside of finally")   

main()
#return ka matlab yee hota hai ki function return hogaya ab iske niche ka code nahi chalega function mein 
#finally over writes this thing