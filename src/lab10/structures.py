from collections import deque
from typing import Any

def stack_push(st, item) -> None:
    '''Помещает элемент на вершину стека.'''
    st.append(item)

def stack_pop(st) -> Any:
    '''Извлекает элемент с вершины стека и возвращает его.'''
    if stack_is_empty(st):
        raise IndexError("Стек пуст, невозможно извлечь элемент.")
    return st.pop()

def stack_peek(st) -> Any | None:
    '''Возвращает элемент с вершины стека, не удаляя его.'''
    if stack_is_empty(st):
        return None
    return st[-1]

def stack_is_empty(st) -> bool:
    '''Проверяет, пуст ли стек.'''
    return len(st) == 0

def queue_enqueue(q, item) -> None:
    '''Добавляет элемент в конец очереди.'''
    q.append(item)

def queue_dequeue(q) -> Any:
    '''Извлекает элемент из начала очереди и возвращает его.'''
    if queue_is_empty(q):
        raise IndexError("Очередь пуста, невозможно извлечь элемент.")
    return q.popleft()

def queue_peek(q) -> Any | None:
    '''Возвращает элемент из начала очереди, не удаляя его.'''
    if queue_is_empty(q):
        return None
    return q[0]

def queue_is_empty(q) -> bool:
    '''Проверяет, пуста ли очередь.'''
    return len(q) == 0

def is_balanced(s: str) -> bool:
    '''Проверяет, сбалансированы ли скобки в строке.'''
    stack = []
    open_brackets = {'(': '(', '[': '[', '{': '{'}
    close_brackets = {')': '(', ']': '[', '}': '{'}
    for bracket in s:
        if bracket in open_brackets:
            stack_push(stack, bracket)
        elif bracket in close_brackets:
            open_bracket = stack_peek(stack)
            if close_brackets[bracket] == open_bracket:
                stack_pop(stack)
        else:
            raise ValueError("Строка не является последовательностью скобок.")
    return stack_is_empty(stack)

if __name__ == "__main__":
    print("Создаём стек")
    st = []
    stack_push(st, 'one')
    stack_push(st, 'two')
    stack_push(st, 'three')
    print(f'После добавления элементов: {st}')
    print(f'stack_pop: {stack_pop(st)}. Стек: {st}')
    print(f'stack_peek: {stack_peek(st)}. Стек: {st}')
    print(f'stack_is_empty: {stack_is_empty(st)}.')
    
    print()
    print("Создаём очередь")
    q = deque()
    queue_enqueue(q, 'one')
    queue_enqueue(q, 'two')
    queue_enqueue(q, 'three')
    print(f'После добавления элементов: {q}')
    print(f'queue_dequeue: {queue_dequeue(q)}. Очередь: {q}')
    print(f'queue_peek: {queue_peek(q)}. Очередь: {q}')
    print(f'queue_is_empty: {queue_is_empty(q)}.')
    
    print()
    brackets_strings = ["([]{})", "([)]", "((", "", "a(b)c", ")("]
    for s in brackets_strings:
        try:
            print(f'Строка: "{s}". Сбалансированы ли скобки? {is_balanced(s)}')
        except ValueError as e:
            print(f'Строка: "{s}". Ошибка: {e}')    