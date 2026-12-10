def linear_search(contacts, query):
    results = []
    query = query.strip().lower()

    if not query:
        return results

    for contact in contacts:
        if (query in contact.name.lower()
                or query in contact.phone
                or query in contact.email.lower()
                or query in contact.address.lower()):
            results.append(contact)

    return results

def binary_search(contacts, name):
    name = name.strip().lower()
    low = 0
    high = len(contacts) - 1

    while low <= high:
        mid = (low + high) // 2
        middle_name = contacts[mid].name.lower()

        if middle_name == name:
            return contacts[mid]

        elif middle_name < name:
            low = mid + 1

        else:
            high = mid - 1

    return None

def bubble_sort(contacts):
    contacts = contacts.copy()
    n = len(contacts)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if contacts[j].name.lower() > contacts[j + 1].name.lower():
                contacts[j], contacts[j + 1] = contacts[j + 1], contacts[j]
                swapped = True

        if not swapped:
            break

    return contacts

def merge_sort(contacts):
    if len(contacts) <= 1:
        return contacts.copy()

    mid = len(contacts) // 2

    left = merge_sort(contacts[:mid])
    right = merge_sort(contacts[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i].name.lower() <= right[j].name.lower():
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result