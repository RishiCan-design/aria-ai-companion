import psycopg2
from connection import connection

class Manager_database:

    def __init__(self):
        self.con = connection
        self.cursor = self.con.cursor()

    def create_table(self):

        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS schedule (id SERIAL PRIMARY KEY,
                                                                title VARCHAR(80),
                                                                priority VARCHAR(10) DEFAULT 'Medium',
                                                                status BOOLEAN DEFAULT False,
                                                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
        """)


    def add_tasks(self,title,priority):
        self.create_table()
        

        self.cursor.execute("""
                        INSERT INTO schedule (title,priority)
                        VALUES (%s,%s)""",(title,priority))
        
        self.con.commit()
        return f"{title} Added in a schedule and the priority is {priority}"

        


    def mark_done(self,id):

        self.cursor.execute("""
                            UPDATE schedule
                            SET status = True
                            WHERE id = %s
        """,(id,))

        self.cursor.execute("SELECT * FROM schedule")
        row = self.cursor.fetchall()

        self.con.commit()
        return f"{id} is mark done"

        
       
    def delete_task(self,id):

        self.cursor.execute("""
                            DELETE FROM schedule
                            WHERE id = %s
        """,(id,))

        self.con.commit()
        return f"{id} is deleted"


    def show_pending_task(self):

        self.cursor.execute("SELECT * FROM schedule WHERE status = False")
        row = self.cursor.fetchall()

        self.con.commit()
        return row
        

    def show_all_task(self):

        self.cursor.execute("SELECT * FROM schedule ORDER BY id ASC")    
        row = self.cursor.fetchall()
        
        self.con.commit()
        return row

           
    def close(self):
        self.cursor.close()
        self.con.close()


class chat_history:

    def __init__(self):
        self.con = connection
        self.cursor = self.con.cursor()
        self.session_table()
        self.message_table()

    def session_table(self):
        self.cursor.execute("""
                                CREATE TABLE IF NOT EXISTS session (session_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                                                                    title TEXT,
                                                                    session_date TIMESTAMPTZ DEFAULT NOW())
                                                                
                                """)
        
    def message_table(self):

        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS messages (row_id SERIAL PRIMARY KEY,
                                                               session_id UUID REFERENCES session(session_id) ON DELETE CASCADE,
                                                               chats JSONB,
                                                               date TIMESTAMPTZ DEFAULT NOW())
                                                               
                                """)

    def sess_id(self):
        
        self.cursor.execute("""
                            INSERT INTO session(title)
                            VALUES('untitled') RETURNING session_id""")

        session_id = self.cursor.fetchone()[0]

        self.con.commit()
        return session_id
    
        

    def data(self,session_id, chats):
    

        self.cursor.execute("""
                                INSERT INTO messages(session_id,chats)
                                VALUES(%s,%s)""",(session_id,chats))
        
        self.con.commit()

    def remember(self):
        self.cursor.execute("""
                        SELECT title FROM session
                        ORDER BY session_date DESC
                        LIMIT 2 
        """)

        remember = self.cursor.fetchall()

        self.con.commit()
        return remember
        
    
    def update_session(self,session_id,title):

        self.cursor.execute(""" UPDATE session
        SET title = %s
        WHERE session_id = %s """,(title,session_id))

        self.con.commit()

        
    def close(self):
        self.cursor.close()
        self.con.close()

task = Manager_database()
chathistory = chat_history()


