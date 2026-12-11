import pytest
from contact import Contact
from contact_manager import ContactManager
from algorithms import linear_search, binary_search
from algorithms import bubble_sort, merge_sort


# Test creating a contact
def test_create_contact():
    contact = Contact(
        "Alice Brown",
        "07700900121",
        "alice@example.com",
        "Oxford"
    )

    assert contact.name == "Alice Brown"
    assert contact.phone == "07700900121"
    assert contact.email == "alice@example.com"
    assert contact.address == "Oxford"


# Test empty name
def test_empty_name():
    with pytest.raises(ValueError):
        Contact("", "07700900121", "", "")


# Test empty phone number
def test_empty_phone():
    with pytest.raises(ValueError):
        Contact("Alice Brown", "", "", "")


# Test adding a contact
def test_add_contact():
    manager = ContactManager()

    manager.add_contact(
        "Alice Brown", "07700900121",
        "alice@example.com", "Oxford"
    )

    assert len(manager.get_all_contacts()) == 1


# Test finding a contact
def test_find_contact():
    manager = ContactManager()

    manager.add_contact(
        "Alice Brown", "07700900121",
        "alice@example.com", "Oxford"
    )

    contact = manager.find_contact("07700900121")

    assert contact.name == "Alice Brown"


# Test duplicate phone number
def test_duplicate_contact():
    manager = ContactManager()

    manager.add_contact("Alice", "07700900121", "", "")

    with pytest.raises(ValueError):
        manager.add_contact("John", "07700900121", "", "")


# Test updating a contact
def test_update_contact():
    manager = ContactManager()

    manager.add_contact("Alice", "07700900121", "", "Oxford")

    manager.update_contact(
        "07700900121", "Alice Brown",
        "07700900121", "", "London"
    )

    contact = manager.find_contact("07700900121")

    assert contact.name == "Alice Brown"
    assert contact.address == "London"


# Test deleting a contact
def test_delete_contact():
    manager = ContactManager()

    manager.add_contact("Alice", "07700900121", "", "")

    manager.delete_contact("07700900121")

    assert manager.find_contact("07700900121") is None


# Test finding a nonexistent contact
def test_contact_not_found():
    manager = ContactManager()

    assert manager.find_contact("99999") is None


# Test empty contact manager
def test_empty_manager():
    manager = ContactManager()

    assert manager.get_all_contacts() == []

    # Create sample contacts for algorithm testing
def sample_contacts():
    return [
        Contact("Zara Khan", "07700900121", "", "London"),
        Contact("Alice Brown", "07700900122", "", "Oxford"),
        Contact("John Smith", "07700900123", "", "Manchester")
    ]


# Test linear search
def test_linear_search():
    results = linear_search(sample_contacts(), "Alice")

    assert len(results) == 1
    assert results[0].name == "Alice Brown"


# Test case-insensitive searching
def test_case_insensitive_search():
    results = linear_search(sample_contacts(), "alice")

    assert len(results) == 1


# Test searching by address
def test_search_address():
    results = linear_search(sample_contacts(), "London")

    assert results[0].name == "Zara Khan"


# Test searching by phone
def test_search_phone():
    results = linear_search(
        sample_contacts(), "07700900123"
    )

    assert results[0].name == "John Smith"


# Test unsuccessful search
def test_search_not_found():
    assert linear_search(sample_contacts(), "xyz") == []


# Test empty search
def test_empty_search():
    assert linear_search(sample_contacts(), "") == []


# Test binary search
def test_binary_search():
    contacts = merge_sort(sample_contacts())

    result = binary_search(contacts, "John Smith")

    assert result.name == "John Smith"


# Test unsuccessful binary search
def test_binary_search_not_found():
    contacts = merge_sort(sample_contacts())

    assert binary_search(contacts, "David") is None


# Test bubble sort
def test_bubble_sort():
    results = bubble_sort(sample_contacts())

    names = [contact.name for contact in results]

    assert names == [
        "Alice Brown", "John Smith", "Zara Khan"
    ]


# Test merge sort
def test_merge_sort():
    results = merge_sort(sample_contacts())

    names = [contact.name for contact in results]

    assert names == [
        "Alice Brown", "John Smith", "Zara Khan"
    ]


# Test sorting empty lists
def test_empty_sort():
    assert bubble_sort([]) == []
    assert merge_sort([]) == []


# Test searching an empty list
def test_empty_list_search():
    assert linear_search([], "Alice") == []
    assert binary_search([], "Alice") is None

    # Test saving and loading contacts
def test_save_and_load(tmp_path):
    manager = ContactManager()

    manager.add_contact(
        "Alice Brown", "07700900121",
        "alice@example.com", "Oxford"
    )

    filename = tmp_path / "contacts.json"

    manager.save_contacts(filename)

    new_manager = ContactManager()
    new_manager.load_contacts(filename)

    contact = new_manager.find_contact("07700900121")

    assert contact.name == "Alice Brown"
    assert contact.email == "alice@example.com"
    assert contact.address == "Oxford"


# Test loading a missing file
def test_missing_file(tmp_path):
    manager = ContactManager()

    filename = tmp_path / "missing.json"

    manager.load_contacts(filename)

    assert manager.get_all_contacts() == []


# Test invalid JSON data
def test_invalid_json(tmp_path):
    manager = ContactManager()

    filename = tmp_path / "invalid.json"

    filename.write_text("invalid json")

    with pytest.raises(ValueError):
        manager.load_contacts(filename)


# Test saving an empty contact list
def test_save_empty_contacts(tmp_path):
    manager = ContactManager()

    filename = tmp_path / "empty.json"

    manager.save_contacts(filename)

    new_manager = ContactManager()
    new_manager.load_contacts(filename)

    assert new_manager.get_all_contacts() == []

