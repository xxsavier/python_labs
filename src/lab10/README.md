# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

## Содержание

1. [Теоретическая часть](#теоретическая-часть)
2. [Реализация стека и очереди](#реализация-стека-и-очереди)
3. [Реализация односвязного списка](#реализация-односвязного-списка)
4. [Бенчмарки](#бенчмарки)
5. [Выводы](#выводы)

## Теоретическая часть

### Стек

Стек — структура данных принципа **LIFO** (Last In, First Out): последним добавленным элементом извлекается первым. В лабораторной стек реализован на базе обычного `list`; вершиной считается последний элемент списка.

| Операция | Сложность |
|---|---:|
| Добавление элемента | O(1) |
| Удаление верхнего элемента | O(1) в среднем |
| Просмотр верхнего элемента | O(1) |
| Проверка на пустоту | O(1) |

### Очередь

Очередь — структура данных принципа **FIFO** (First In, First Out): первым извлекается элемент, который был добавлен раньше. Реализация использует `collections.deque`:

- элементы добавляются справа методом `append`;
- элементы извлекаются слева методом `popleft`;
- обе операции выполняются за O(1).

В обычном `list` операция `pop(0)` выполняется за O(n), потому что после удаления первого элемента все остальные элементы сдвигаются влево.

| Операция | Сложность в `deque` |
|---|---:|
| Добавление в конец | O(1) |
| Извлечение из начала | O(1) |
| Просмотр первого элемента | O(1) |
| Проверка на пустоту | O(1) |

### Односвязный список

Односвязный список состоит из узлов. Каждый узел хранит значение `value` и ссылку `next` на следующий узел. Конец списка обозначается `None`. Сам список задаётся ссылкой на голову.

| Операция | Сложность |
|---|---:|
| Вставка в начало | O(1) |
| Вставка в конец | O(n) |
| Вставка по индексу | O(n) |
| Поиск и удаление | O(n) |
| Доступ по индексу | O(n) |
| Обращение списка на месте | O(n) |

Голова списка может измениться. Поэтому функции, которые могут изменить голову, возвращают новую голову и вызываются с присваиванием:

```python
head = ll_prepend(head, 10)
head = ll_reverse(head)
```

## Реализация стека и очереди

Файл: [`src/lab10/structures.py`](./structures.py)

<details>
<summary>Код src/lab10/structures.py</summary>

``` python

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

```

</details>

### Стек

Функции:

- `stack_push(st, item)` — добавляет элемент на вершину;
- `stack_pop(st)` — удаляет и возвращает верхний элемент; для пустого стека выбрасывает `IndexError`;
- `stack_peek(st)` — возвращает верхний элемент без удаления; для пустого стека возвращает `None`;
- `stack_is_empty(st)` — проверяет, пуст ли стек.

![img01](../../images/lab10/image01.png)

### Очередь

Функции:

- `queue_enqueue(q, item)` — добавляет элемент в конец;
- `queue_dequeue(q)` — удаляет и возвращает первый элемент; для пустой очереди выбрасывает `IndexError`;
- `queue_peek(q)` — возвращает первый элемент без удаления; для пустой очереди возвращает `None`;
- `queue_is_empty(q)` — проверяет, пуста ли очередь.

![img02](../../images/lab10/image02.png)

### Проверка скобок

![img03](../../images/lab10/image03.png)

Алгоритм выполняет один проход по строке. Открывающие скобки помещаются в стек. При закрывающей скобке проверяется соответствие верхнему элементу. Остальные символы не обрабатываются - вызывается исключение.

## Реализация односвязного списка

Файл: [`src/lab10/linked_list.py`](./linked_list.py)

<details>
<summary>Код src/lab10/structures.py</summary>

``` python

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
        
def ll_from_list(values) -> Node | None:
    '''Создаёт связанный список из списка значений.'''
    head = None
    for value in values[::-1]:
        head = Node(value, head)
    return head    

def ll_to_list(head) -> list:
    '''Создаёт список значений из связанного списка.'''
    received_list = []
    head_ll = head
    while head_ll is not None:
        received_list.append(head_ll.value)
        head_ll = head_ll.next
    return received_list

def ll_length(head) -> int:
    '''Возвращает длину связанного списка.'''
    length = 0
    head_ll = head
    while head_ll is not None:
        length += 1
        head_ll = head_ll.next
    return length

def ll_prepend(head, value) -> Node:
    '''Добавляет элемент в начало связанного списка.'''
    return Node(value, head)

def ll_append(head, value) -> Node:
    '''Добавляет элемент в конец связанного списка.'''
    if head is None:
        return Node(value)
    head_ll = head
    while head_ll.next is not None:
        head_ll = head_ll.next
    head_ll.next = Node(value)
    return head

def ll_insert(head, idx: int, value) -> Node:
    '''Вставляет элемент в связанный список по индексу.'''
    if idx == 0:
        return Node(value, head)
    head_ll = head
    for _ in range(idx - 1):
        if head_ll is None:
            raise IndexError("Индекс вне диапазона")
        head_ll = head_ll.next
    if head_ll is None:
        raise IndexError("Индекс вне диапазона")
    head_ll.next = Node(value, head_ll.next)
    return head

def ll_remove(head, idx: int) -> Node | None:
    '''Удаляет элемент из связанного списка по индексу.'''
    if idx == 0:
        return head.next if head is not None else None
    head_ll = head
    for _ in range(idx - 1):
        if head_ll is None:
            raise IndexError("Индекс вне диапазона")
        head_ll = head_ll.next
    if head_ll is None or head_ll.next is None:
        raise IndexError("Индекс вне диапазона")
    head_ll.next = head_ll.next.next
    return head

def ll_reverse(head) -> Node | None:
    '''Разворачивает связанный список.'''
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

def ll_repr(head) -> str:
    '''Возвращает строковое представление связанного списка.'''
    values = []
    head_ll = head
    while head_ll is not None:
        values.append(str(head_ll.value))
        head_ll = head_ll.next
    return " -> ".join(values)


if __name__ == "__main__":
    print(f"ll_from_list([1, 2, 3]) = {ll_repr(ll_from_list([1, 2, 3]))}")
    print(f'll_to_list(ll_from_list([1, 2, 3])) = {ll_to_list(ll_from_list([1, 2, 3]))}')
    print(f'll_length(ll_from_list([1, 2, 3])) = {ll_length(ll_from_list([1, 2, 3]))}')
    print(f'll_prepend(ll_from_list([1, 2, 3]), 0) = {ll_repr(ll_prepend(ll_from_list([1, 2, 3]), 0))}')
    print(f'll_append(ll_from_list([1, 2, 3]), 4) = {ll_repr(ll_append(ll_from_list([1, 2, 3]), 4))}')
    print(f'll_insert(ll_from_list([1, 2, 3]), 1, 1.5) = {ll_repr(ll_insert(ll_from_list([1, 2, 3]), 1, 1.5))}')
    print(f'll_remove(ll_from_list([1, 2, 3]), 1) = {ll_repr(ll_remove(ll_from_list([1, 2, 3]), 1))}')
    print(f'll_reverse(ll_from_list([1, 2, 3])) = {ll_repr(ll_reverse(ll_from_list([1, 2, 3])))}') 
    print(f'll_repr(ll_from_list([1, 2, 3])) = {ll_repr(ll_from_list([1, 2, 3]))}')    

```

</details>

### Примеры использования

![img04](../../images/lab10/image04.png)

Реализованные функции:

- `ll_from_list(values)` — создаёт список из обычного `list`;
- `ll_to_list(head)` — преобразует список в обычный `list`;
- `ll_length(head)` — возвращает количество узлов;
- `ll_prepend(head, value)` — вставляет узел в начало за O(1);
- `ll_append(head, value)` — вставляет узел в конец за O(n);
- `ll_insert(head, idx, value)` — вставляет узел по индексу;
- `ll_remove(head, value)` — удаляет первое вхождение значения;
- `ll_reverse(head)` — разворачивает список на месте за O(n);
- `ll_repr(head)` — возвращает строковое представление списка.

При некорректном индексе `ll_insert` выбрасывает `IndexError`. Допускаются индексы от `0` до длины списка включительно. При удалении отсутствующего значения выбрасывается `ValueError`, как у `list.remove`.

## Бенчмарки

Файл: [`src/lab10/bench.py`](./bench.py)

<details>
<summary>Код src/lab10/structures.py</summary>

``` python

import timeit
from collections import deque
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def pop_list(lst: list) -> None:
    """Снимает все элементы с начала обычного списка: n раз lst.pop(0)."""
    for _ in range(len(lst)):
        lst.pop(0)


def pop_deque(dq: deque) -> None:
    """Снимает все элементы с начала deque: n раз dq.popleft()."""
    for _ in range(len(dq)):
        dq.popleft()


def insert_list(n: int) -> None:
    """Вставляет n элементов в начало обычного списка: n раз lst.insert(0, x)."""
    lst = []
    for i in range(n):
        lst.insert(0, i)


def prepend_list(n: int) -> None:
    """Вставляет n элементов в начало связного списка: n раз head = ll_prepend(head, x)."""
    head = None
    for i in range(n):
        head = ll_prepend(head, i)


def timing(prepare, run, repeats: int = 1) -> float:
    """Время run(data) в секундах."""
    best = None
    for _ in range(repeats):
        data = prepare()
        t = timeit.timeit(lambda: run(data), number=1)
        if best is None or t < best:
            best = t
    return best


def main() -> None:
    """Запускает бенчмарки, выводит таблицу в консоль и сохраняет её в CSV."""
    csv_rows: list[tuple[str, int, str, str, str]] = []

    for n in [10_000, 100_000]:
        # 1. Очередь: n раз list.pop(0) против n раз deque.popleft()
        t_list = timing(lambda: list(range(n)), pop_list)
        t_deque = timing(lambda: deque(range(n)), pop_deque, repeats=5)
        csv_rows.append(("queue_pop_front", n, f"{t_list:.6f}", f"{t_deque:.6f}", f"{t_list / t_deque:.1f}"))

        # 2. Вставка в начало: n раз list.insert(0, x) против n раз ll_prepend
        t_list = timing(lambda: n, insert_list)
        t_ll = timing(lambda: n, prepend_list, repeats=5)
        csv_rows.append(("insert_front", n, f"{t_list:.6f}", f"{t_ll:.6f}", f"{t_list / t_ll:.1f}"))

    header = ("operation", "n", "list", "deque_ll", "ratio")
    write_csv(csv_rows, "data/lab10/bench.csv", header=header)

    print(f"| {'Operation':<16} | {'Length':<8} | {'list':<10} | {'deque/LL':<10} | {'Ratio':<5} |")
    print("—" * 64)
    for operation, n, t_list, t_other, ratio in csv_rows:
        print(f"| {operation:<16} | {n:<8} | {t_list:<10} | {t_other:<10} | {ratio:<5} |")


if __name__ == "__main__":
    main() 

```

</details>

Для `n = 10_000` и `n = 100_000` сравниваются:

1. `list.pop(0)` и `deque.popleft()` при извлечении всех элементов;
2. `list.insert(0, x)` и `ll_prepend(head, x)` при вставке в начало.

Результаты выводятся в консоль и сохраняются в [`data/lab10/bench.csv`](../../data/lab10/bench.csv) с помощью функции `write_csv` из ЛР4.

![img05](../../images/lab10/image05.png)

![img06](../../images/lab10/image06.png)

## Выводы

### Почему `pop(0)` медленный

При удалении элемента с индексом `0` обычный `list` должен сдвинуть все оставшиеся элементы влево. Поэтому операция выполняется за O(n) и становится заметно медленнее с ростом размера очереди. В `deque` элемент извлекается слева за O(1), поскольку структура позволяет изменить связанные блоки без сдвига всего массива.

### Почему `ll_prepend` не медленнее с ростом `n`

Вставка в начало односвязного списка создаёт новый узел и устанавливает его ссылку `next` на прежнюю голову. Проход по всем существующим узлам не требуется, поэтому сложность операции O(1). Напротив, `list.insert(0, x)` сдвигает все элементы на одну позицию вправо и выполняется за O(n). Поэтому при повторной вставке в начало связный список сохраняет постоянную сложность независимо от размера `n`.
