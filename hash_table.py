class Contact:
    def __init__(self, name: str, number: str):
        self.name = name
        self.number = number

    def __str__(self) -> str:
        return f"{self.name}: {self.number}"


class Node:
    def __init__(self, key: str, value: Contact):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    def __init__(self, size: int):
        if size <= 0:
            raise ValueError("The table size must be positive.")
        self.size = size
        self.data = [None] * size

    def hash_function(self, key: str) -> int:
        index = 0
        for character in key:
            index = (index * 31 + ord(character)) % self.size
        return index

    def insert(self, key: str, value: str) -> None:
        index = self.hash_function(key)
        current = self.data[index]
        previous = None

        while current is not None:
            if current.key == key:
                current.value.number = value
                return
            previous = current
            current = current.next

        new_node = Node(key, Contact(key, value))
        if previous is None:
            self.data[index] = new_node
        else:
            previous.next = new_node

    def search(self, key: str):
        current = self.data[self.hash_function(key)]
        while current is not None:
            if current.key == key:
                return current.value
            current = current.next
        return None

    def print_table(self) -> None:
        for index, current in enumerate(self.data):
            contacts = []
            while current is not None:
                contacts.append(f"- {current.value}")
                current = current.next
            print(f"Index {index}: {' '.join(contacts) or 'Empty'}")


if __name__ == "__main__":
    table = HashTable(10)
    print("Empty table")
    table.print_table()

    table.insert("John", "909-876-1234")
    table.insert("Rebecca", "111-555-0002")
    print("\nAfter adding John and Rebecca")
    table.print_table()
    print("\nSearch result:", table.search("John"))

    table.insert("Amy", "111-222-3333")
    table.insert("May", "222-333-1111")
    print("\nAfter adding Amy and May to the same index")
    table.print_table()

    table.insert("Rebecca", "999-444-9999")
    print("\nAfter updating Rebecca's number")
    table.print_table()
    print("\nSearch for Chris:", table.search("Chris"))
    