import utilities

with utilities.cursor_handler(utilities.con) as cur:
        query = "select * from STACKOVERFLOW_USER"
        rows = utilities.db_select(cur,query)
        print("length of the database", len(rows))
        print(rows)