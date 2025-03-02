import utilities

# with utilities.cursor_handler(utilities.con) as cur:
#         query = "DELETE from CANDIDATE_CREDENTIALS"
#         cur.execute(query)
#         print('DELETED')

with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM CANDIDATE_CREDENTIALS"
        rows = utilities.db_select(cur,query)
        print(rows)