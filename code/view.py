import utilities

# with utilities.cursor_handler(utilities.con) as cur:
#         query = "DROP TABLE TEST_GU"
#         cur.execute(query)
#         print('DELETED')

with utilities.cursor_handler(utilities.con) as cur:
        query = "SELECT * FROM TRAIN_GU"
        rows = utilities.db_select(cur,query)
        print(rows)
        print(len(rows))