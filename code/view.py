import utilities

with utilities.cursor_handler(utilities.con) as cur:
        query = "DELETE FROM GITHUB_USER WHERE 'USER_ID'=6309"
        cur.execute(query)
        print("Deleted the rows in Github_user")