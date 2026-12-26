截止：2026-12-29 23:59（北京时间）

## 要交什么

待办清单服务，要求见[课程页](https://minrit.github.io/trainee-2027/)「阶段一验收」：

- 用 Python 写，数据存 SQLite
- `GET /todos`、`POST /todos`、`GET /todos?q=关键词`
- 这个文件夹里的 README 要写清楚从零开始怎么跑起来，并附 curl 调用示例
- 至少 5 次能看懂在改什么的提交

## 我的说明

# 待办清单服务（week04 结业项目）

用 Python + Flask + SQLite 写的待办清单小服务。

## 启动

    cd week04
    python3 app.py

看到 `Running on http://127.0.0.1:8000` 就说明启动成功了。要停止服务，在终端按 `Ctrl+C`。

## 运行前准备

我用的环境是 WSL2 里的 Ubuntu，Python 3 是系统自带的。装 Flask 的时候提示没有 pip，后来直接用了：

```bash
sudo apt install -y python3-flask
```

装的是 Flask 3.1.3。检查版本时有一条黄色的 `DeprecationWarning`，不影响运行：

![flask版本](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/flask%E7%89%88%E6%9C%AC.png)

## 它现在能做什么

- 查看所有待办：`GET /todos`
- 新增一条待办：`POST /todos`
- 按标题里的关键词查找：`GET /todos?q=关键词`
- 数据存在 `todos.db` 里，服务停掉再开，之前的待办还在

## 我写了什么

`app.py` 负责接请求、回 JSON，`db.py` 负责连数据库，两个文件分开写。

数据库里只有一张 `todos` 表，三列：

- `id`：待办编号，数据库自动生成
- `title`：待办内容，不能为空
- `done`：完成没有，默认是 0（SQLite 没有布尔类型，0 是未完成，1 是完成；接口返回时转成 `false` / `true`）

`db.py` 最后有一段 `if __name__ == '__main__':`，直接运行 `python3 db.py` 会清空表并插入「买牛奶」「写周报」两条测试数据。用 `app.py` 启动服务时不会执行这段，所以不会把真实数据清掉。

`.gitignore` 里写了 `__pycache__/`、`*.pyc`、`todos.db`，数据库文件不会传到 GitHub。

## 怎么确认服务能访问

服务启动后，另开一个终端，输入：

```bash
curl -i http://127.0.0.1:8000/todos
```

返回 `200 OK` 和全部待办的 JSON 列表：

![启动与查询](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/%E5%90%AF%E5%8A%A8%E4%B8%8E%E6%9F%A5%E8%AF%A2.png)

## 用 curl 调用接口

### 1. 新增一条待办

```bash
curl -i -X POST http://127.0.0.1:8000/todos -H "Content-Type: application/json" -d '{"title":"写周报"}'
```

新增成功时返回 `201` 和新建的那条记录：

```json
{"done": false, "id": 3, "title": "写周报"}
```

如果请求体不是合法 JSON，或者没有 `title`，会返回 `400`：

```bash
curl -i -X POST http://127.0.0.1:8000/todos -H "Content-Type: application/json" -d 'not-json'
curl -i -X POST http://127.0.0.1:8000/todos -H "Content-Type: application/json" -d '{}'
```

第一条返回 `{"error": "bad json"}`，第二条返回 `{"error": "title required"}`。运行结果：

![新增与400测试](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/%E6%96%B0%E5%A2%9E%E4%B8%8E400%E6%B5%8B%E8%AF%95.png)

### 2. 按关键词搜索

```bash
curl -i -G http://127.0.0.1:8000/todos --data-urlencode "q=周报"
```

找到时返回 `200` 和包含「周报」的待办。搜索不存在的关键词：

```bash
curl -i -G http://127.0.0.1:8000/todos --data-urlencode "q=不存在"
```

返回 `404`：

```json
{"error": "no match"}
```

再查一次全部，能看到刚才 POST 进去的记录还在：

![搜索与重启后查询](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/%E6%90%9C%E7%B4%A2%E4%B8%8E%E9%87%8D%E5%90%AF%E5%90%8E%E6%9F%A5%E8%AF%A2.png)

POST 里调用了 `conn.commit()`，数据写进了 `todos.db`。把服务停掉再启动，这些记录也还在。

## 开发过程中遇到的问题

1. `db.py` 是从聊天窗口复制过来的，函数体前面的空格全没了，运行时报 `IndentationError`。后来把缩进补成 4 个空格，`for` 里的语句补成 8 个空格，才跑起来。
2. `if __name__ == '__main__':` 里混进了网页复制带出来的零宽字符，字符串对不上。运行 `python3 app.py` 什么也不打印、也不报错，来回改了好几次：

![app.py没反应](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/app.py%E6%B2%A1%E5%8F%8D%E5%BA%94.png)

后来把这一行删掉手敲，服务才正常起来。
3. 第一次保存 `.gitignore` 时文件名多打出了几个字符，目录里出现两个近似文件：

![gitignore多了一份](https://raw.githubusercontent.com/Empty-junxiang/trainee-homework/dd08667/week04/gitignore%E5%A4%9A%E4%BA%86%E4%B8%80%E4%BB%BD.png)

删掉多余的那个就行。
