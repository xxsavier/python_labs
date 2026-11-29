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