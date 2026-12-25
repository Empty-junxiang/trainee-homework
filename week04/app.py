"""待办清单服务"""

from flask import Flask, jsonify
from db import get_conn, row_to_dict

app = Flask(__name__)
app.json.ensure_ascii = False

@app.route('/todos', methods=['GET'])
def todos():
    conn = get_conn()
    try:
        rows = conn.execute('select * from todos').fetchall()
    finally:
        conn.close()
    return jsonify([row_to_dict(r) for r in rows]), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000)
