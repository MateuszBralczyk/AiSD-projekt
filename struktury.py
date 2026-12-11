class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        new_node.next_node = self.head
        if self.head is None:
            self.tail = new_node
        self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def count_elements(self):
        return self._size

    def to_list(self):
        current = self.head
        wynik = []
        if current is None:
            return []
        while current is not None:
            wynik.append(current.value)
            current = current.next_node
        return wynik

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self._size -= 1
            return removed_value
        else:
            current = self.head
            while current.next_node is not self.tail:
                current = current.next_node
            removed_value = self.tail.value
            current.next_node = None
            self.tail = current
            self._size -= 1
            return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        prev = self.head
        current = self.head.next_node
        while current is not None:
            if current.value == value:
                prev.next_node = current.next_node
                if current == self.tail:
                    self.tail = prev
                self._size -= 1
                return current.value
            prev = current
            current = current.next_node
        return None


class DoublyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def to_list_reverse(self):
        current = self.tail
        wynik = []
        while current is not None:
            wynik.append(current.value)
            current = current.previous_node
        return wynik

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        else:
            self.head.previous_node = None
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        removed_value = self.tail.value
        self.tail = self.tail.previous_node
        if self.tail is None:
            self.head = None
        else:
            self.tail.next_node = None
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        current = self.find(value)
        if current is None:
            return None
        if current == self.head:
            return self.remove_from_beginning()
        if current == self.tail:
            return self.remove_from_end()
        else:
            current.previous_node.next_node = current.next_node
            current.next_node.previous_node = current.previous_node
            self._size -= 1
        return current.value


class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
            self.tail.next_node = self.head
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
            self.tail.next_node = self.head
        self._size += 1

    def to_list(self):
        current = self.head
        wynik = []
        for i in range(self._size):
            wynik.append(current.value)
            current = current.next_node
        return wynik

    def find(self, value):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self._size -= 1
            return removed_value
        else:
            current = self.head
            while current.next_node is not self.tail:
                current = current.next_node
            removed_value = self.tail.value
            current.next_node = self.head
            self.tail = current
            self._size -= 1
            return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        if self.head.value == value:
            return self.remove_from_beginning()
        prev = self.head
        current = self.head.next_node
        while current != self.head:
            if current.value == value:
                prev.next_node = current.next_node
                if current == self.tail:
                    self.tail = prev
                self._size -= 1
                return current.value
            prev = current
            current = current.next_node
        return None


class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.tail = new_node
        self._size += 1

    def to_list(self):
        current = self.head
        wynik = []
        for i in range(self._size):
            wynik.append(current.value)
            current = current.next_node
        return wynik

    def find(self, value):
        current = self.head
        for i in range(self._size):
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list_reverse(self):
        current = self.tail
        wynik = []
        for i in range(self._size):
            wynik.append(current.value)
            current = current.previous_node
        return wynik

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        self._size -= 1
        return removed_value


class QueueFIFO:
    def __init__(self):
        self._lista = SinglyLinkedList()

    def enqueue(self, value):
        self._lista.add_at_end(value)

    def dequeue(self):
        return self._lista.remove_from_beginning()

    def peek(self):
        if self._lista.head is None:
            return None
        else:
            return self._lista.head.value

    def to_list(self):
        return self._lista.to_list()

    def count_elements(self):
        return self._lista.count_elements()


class StackLIFO:
    def __init__(self):
        self._lista = SinglyLinkedList()

    def push(self, value):
        self._lista.add_at_beginning(value)

    def pop(self):
        return self._lista.remove_from_beginning()

    def to_list(self):
        return self._lista.to_list()

    def count_elements(self):
        return self._lista.count_elements()