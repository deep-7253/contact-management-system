import time
import random

from contact_manager import ContactManager
from algorithms import linear_search, binary_search
from algorithms import bubble_sort, merge_sort


# Generate test contacts
def generate_contacts(size):
    manager = ContactManager()

    numbers = list(range(size))
    random.shuffle(numbers)

    for i in numbers:
        manager.add_contact(
            f"Contact {i:06d}",
            f"000{i:08d}",
            f"contact{i}@example.com",
            "London"
        )

    return manager


# Measure execution time in milliseconds
def measure_time(function, arguments, repeats):
    start = time.perf_counter()

    for i in range(repeats):
        function(*arguments)

    end = time.perf_counter()

    return (end - start) * 1000 / repeats


# Performance and scalability testing
def main():
    random.seed(42)

    sizes = [100, 1000, 5000]

    for size in sizes:
        manager = generate_contacts(size)
        contacts = manager.get_all_contacts()
        sorted_contacts = merge_sort(contacts)

        print(f"\nDataset size: {size}")

        linear_time = measure_time(
            linear_search, (contacts, "Missing"), 100
        )

        binary_time = measure_time(
            binary_search, (sorted_contacts, "Missing"), 100
        )

        dictionary_time = measure_time(
            manager.find_contact, ("99999",), 100
        )

        bubble_time = measure_time(
            bubble_sort, (contacts,), 1
        )

        merge_time = measure_time(
            merge_sort, (contacts,), 1
        )

        print(f"Linear Search: {linear_time:.6f} ms")
        print(f"Binary Search: {binary_time:.6f} ms")
        print(f"Dictionary Lookup: {dictionary_time:.6f} ms")
        print(f"Bubble Sort: {bubble_time:.6f} ms")
        print(f"Merge Sort: {merge_time:.6f} ms")


if __name__ == "__main__":
    main()