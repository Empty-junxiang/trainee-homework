"""数据库小工具：连库、建表、把一行转成字典"""
import sqlite3
db_file = 'todos.db'

def get_conn():
    """打开数据库连接，并确保 todos 表存在"""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row
    conn.execute(
        'create table if not exists todos ('
        'id integer primary key autoincrement, '
        'title text not null, '
        'done integer default 0)'
    )
    return conn

def row_to_dict(row):
    """把数据库的一行变成 JSON 友好的字典"""
    return {'id': row['id'], 'title': row['title'], 'done': bool(row['done'])}

if __name__ == '__main__':
    conn = get_conn()
    conn.execute('delete from todos')
    conn.execute('insert into todos (title) values (?)', ('买牛奶',))
    conn.execute('insert into todos (title) values (?)', ('写周报',))
    conn.commit()
    rows = conn.execute('select * from todos').fetchall()
    for row in rows:
        print(row_to_dict(row))
    conn.close()
