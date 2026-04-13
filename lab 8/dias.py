import psycopg2
conn = psycopg2.connect(
    dbname="mydb",
    user="postgres",
    password="13071307",
    host="localhost",
    port="5432"
)
cur = conn.cursor()
while True:
    print("\n1 - Search")
    print("2 - Upsert (insert/update)") #новый косад или меняет
    print("3 - Insert many (with validation)")
    print("4 - Pagination")
    print("5 - Delete")
    print("0 - Exit")

    choice = input("Choose: ")
    if choice == "1":
        pattern = input("Search: ")
        cur.execute("SELECT * FROM search_phonebook(%s)", (pattern,))
        print(cur.fetchall())
    elif choice == "2":
        name = input("Name: ")
        phone = input("Phone: ")
        cur.execute("CALL upsert_user(%s, %s)", (name, phone))
        conn.commit()
        print("Done")
    elif choice == "3":
        count = int(input("How many contacts? "))
        names = []
        phones = []
        for i in range(count):
            names.append(input(f"  Name {i+1}: "))
            phones.append(input(f"  Phone {i+1}: "))
        cur.execute("CALL insert_many_users(%s::TEXT[], %s::TEXT[])", (names, phones))
        conn.commit()
        print("Done")
    elif choice == "4":
        limit = int(input("Limit: ")) #сколько показать
        offset = int(input("Offset: ")) #скок пропустить
        cur.execute("SELECT * FROM get_phonebook_paginated(%s, %s)", (limit, offset))
        print(cur.fetchall())
    elif choice == "5":
        value = input("Name or phone to delete: ")
        cur.execute("CALL delete_user(%s)", (value,))
        conn.commit()
        print("Deleted")
    elif choice == "0":
        break
cur.close()
conn.close()