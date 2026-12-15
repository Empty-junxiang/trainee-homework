"""
按部门统计通讯录人数

Author: emptyjx
Date: 2026-12-15
"""

import json

def load_contacts(filename):
    """读取JSON通讯录文件，返回联系人列表"""
    f = open(filename, 'r', encoding='utf-8')
    contacts = json.load(f)
    f.close()
    return contacts


def count_by_department(contacts):
    """按部门统计人数，返回字典{部门名: 人数}"""
    result = {}
    for person in contacts:
        dept = person['department']
        if dept in result:
            result[dept] += 1
        else:
            result[dept] = 1
    return result


def print_result(result):
    """打印统计结果"""
    print('部门人数统计')
    print('-' * 20)
    total = 0
    for dept in result:
        count = result[dept]
        print('%s: %d 人' % (dept, count))
        total += count
    print('-' * 20)
    print('总计: %d 人' % total)


def main():
    filename = 'contacts.json'
    try:
        contacts = load_contacts(filename)
        result = count_by_department(contacts)
        print_result(result)
    except FileNotFoundError:
        print('无法打开指定的文件!')
    except json.JSONDecodeError:
        print('JSON格式错误!')


if __name__ == '__main__':
    main()

