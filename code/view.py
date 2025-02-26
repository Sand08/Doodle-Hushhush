import utilities

with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM STACKOVERFLOW_USER"
        rows = utilities.db_select(cur, query)
        print(len(rows))
        for row in rows:
            print(row)