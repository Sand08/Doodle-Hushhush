import utilities

# with utilities.cursor_handler(utilities.con) as cur:
#         query = "DROP TABLE CANDIDATE_CREDENTIALS"
#         cur.execute(query)
#         print('DROPPED')

with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM CANDIDATE_CREDENTIALS"
        rows = utilities.db_select(cur,query)
        print(rows)
        print(len(rows))