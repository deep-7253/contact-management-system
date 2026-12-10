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