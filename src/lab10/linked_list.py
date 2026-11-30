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