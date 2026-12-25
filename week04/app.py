"""待办清单服务"""

from flask import Flask, request, jsonify
from db import get_conn, row_to_dict

app = Flask(__name__)
app.json.ensure_ascii = False

@app.route('/todos', methods=['GET', 'POST'])
def todos():
    if request.method == 'POST':
        data = request.get_json(silent=True)
        if data is None:
            return jsonify({'error': 'bad json'}), 400
        if not isinstance(data, dict) or not str(data.get('title', '')).strip():
            return jsonify({'error': 'title required'}), 400
        title = str(data['title']).strip()
        conn = get_conn()
        try:
            cur = conn.execute(
                'insert into todos (title) values (?)', (title,)
            )
            conn.commit()
            row = conn.execute(
                'select * from todos where id = ?', (cur.lastrowid,)
            ).fetchone()
        finally:
            conn.close()
        return jsonify(row_to_dict(row)), 201
    q = request.args.get('q')
    conn = get_conn()
    try:
        if q is not None:
            rows = conn.execute(
                'select * from todos where title like ?',
                ('%' + q + '%',)
            ).fetchall()
        else:
            rows = conn.execute('select * from todos').fetchall()
    finally:
        conn.close()
    if q is not None and len(rows) == 0:
        return jsonify({'error': 'no match'}), 404
    return jsonify([row_to_dict(r) for r in rows]), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
