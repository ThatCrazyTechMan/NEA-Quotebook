import databaseConnector
from databaseConnector import quoteIfReserved
from sqlalchemy import text
import logging

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                    )

async def exportQuotes():

    try:
        session = databaseConnector.get_session()
        
        sql_query = "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_type = 'BASE TABLE' ORDER BY table_name"
        stmt = text(sql_query)
        table_names = session.execute(stmt).scalars().all()
        print(f"1. table names: {table_names}")
        
        insert_statements=""

        for table_name in table_names:
            sql_query = "SELECT column_name FROM information_schema.columns WHERE table_schema = 'public' AND table_name = :table_name AND is_generated = 'NEVER' ORDER BY table_name, ordinal_position"
            stmt = text(sql_query)
            column_names = session.execute(stmt, {"table_name": quoteIfReserved(table_name)}).scalars().all()
            print(f"2. table {table_name}, column names: {column_names}")


            quoted_column_names = []
            for column_name in column_names:
                 quoted_column_names.append(quoteIfReserved(column_name))

            print(f"3. table {table_name}, quoted column names: {quoted_column_names}")

            query_col_list = ""
            insert_col_list = ""
            for colname in quoted_column_names:
                    query_col_list = query_col_list + f"quote_nullable({colname})"
                    insert_col_list = insert_col_list + f"{colname}"

                    last_colname = quoted_column_names[-1]
                    if colname != last_colname:
                        insert_col_list = insert_col_list + ", "
                        query_col_list = query_col_list + ", "


            print(f"4. table {table_name}, column list: {query_col_list}")

            sql_query = f"SELECT {query_col_list} FROM {table_name}"
            stmt = text(sql_query)
            table_values = session.execute(stmt).all()

            for row in table_values:
                print(f"5. table {table_name}, columns: {quoted_column_names}, row: {row}")

                col_values = []
                for i in range(len(column_names)):
                    col_values.append(row[i])

                colvalues_list = ""
                for colvalue in col_values:
                    colvalues_list = colvalues_list + str(colvalue)

                    last_colvalue = col_values[-1]
                    
                    if colvalue != last_colvalue:
                        colvalues_list = colvalues_list + ", "

                print(f"6. table {table_name}, columns: {quoted_column_names}, values list: {colvalues_list}")

                insert_statement = f"INSERT INTO {quoteIfReserved(table_name)} ({insert_col_list}) VALUES({colvalues_list});"
                print(f"7. {insert_statement}")

                insert_statements = insert_statements + (insert_statement) + "\n"

        print(f"8. {insert_statements}")
        return insert_statements
    except SQLAlchemyError as e:
        logging.error(f"Error: {e}")
    finally:
        session.close()
    