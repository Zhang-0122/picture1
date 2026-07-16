import json
import os
from datetime import datetime

TODO_FILE = "todos.json"

def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_todos(todos):
    with open(TODO_FILE, 'w', encoding='utf-8') as f:
        json.dump(todos, f, indent=2, ensure_ascii=False)

def add_todo(title, priority="medium"):
    todos = load_todos()
    todo = {
        "id": len(todos) + 1,
        "title": title,
        "priority": priority,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    todos.append(todo)
    save_todos(todos)
    print(f"✅ 已添加待办事项: {title}")

def list_todos():
    todos = load_todos()
    if not todos:
        print("📭 暂无待办事项")
        return
    
    priority_colors = {
        "high": "\033[91m",
        "medium": "\033[93m",
        "low": "\033[92m",
        "reset": "\033[0m"
    }
    
    print("\n===== 待办事项列表 =====")
    for todo in todos:
        status = "✅" if todo["completed"] else "🔲"
        priority = f"{priority_colors[todo['priority']]}{todo['priority'].upper()}{priority_colors['reset']}"
        print(f"{todo['id']}. {status} [{priority}] {todo['title']}")
    print("=======================")

def complete_todo(todo_id):
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            save_todos(todos)
            print(f"✅ 已完成: {todo['title']}")
            return
    print(f"❌ 未找到 ID 为 {todo_id} 的待办事项")

def delete_todo(todo_id):
    todos = load_todos()
    new_todos = [t for t in todos if t["id"] != todo_id]
    if len(new_todos) < len(todos):
        save_todos(new_todos)
        print(f"🗑️ 已删除 ID 为 {todo_id} 的待办事项")
    else:
        print(f"❌ 未找到 ID 为 {todo_id} 的待办事项")

def show_menu():
    print("\n===== 待办事项管理器 =====")
    print("1. 添加待办事项")
    print("2. 查看待办事项")
    print("3. 标记完成")
    print("4. 删除待办事项")
    print("5. 退出")
    print("=========================")

def main():
    print("欢迎使用待办事项管理器！")
    
    while True:
        show_menu()
        choice = input("请输入选择 (1-5): ")
        
        if choice == "1":
            title = input("请输入待办事项标题: ")
            priority = input("请输入优先级 (high/medium/low，默认 medium): ").strip().lower() or "medium"
            if priority not in ["high", "medium", "low"]:
                priority = "medium"
            add_todo(title, priority)
        
        elif choice == "2":
            list_todos()
        
        elif choice == "3":
            try:
                todo_id = int(input("请输入要标记完成的待办事项 ID: "))
                complete_todo(todo_id)
            except ValueError:
                print("❌ 请输入有效的数字 ID")
        
        elif choice == "4":
            try:
                todo_id = int(input("请输入要删除的待办事项 ID: "))
                delete_todo(todo_id)
            except ValueError:
                print("❌ 请输入有效的数字 ID")
        
        elif choice == "5":
            print("👋 再见！")
            break
        
        else:
            print("❌ 无效选项，请输入 1-5")

if __name__ == "__main__":
    main()