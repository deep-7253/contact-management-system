This is my contact management system project for COM5013 Algorithms and Data Structures. I made this application using Python and Tkinter. The user can add new contacts, update their details, delete contacts and search for contacts. There is also a sort button to arrange the contacts in alphabetical order.

I used a dictionary to store the contacts because it makes finding contacts by phone number faster. I used linear search for searching and merge sort for sorting. I also used binary search and bubble sort to compare how different algorithms perform.

The contact details are saved in a JSON file so when the user closes and opens the application again the details are still there. The application also checks for empty names, empty phone numbers and duplicate phone numbers.

I used pytest to check if the functions are working properly. I also did performance testing with 100, 1000 and 5000 contacts. The results showed that merge sort was faster than bubble sort when the number of contacts increased.

To install the required packages use

pip install -r requirements.txt

To open the application use

python main.py

To run the automated tests use

python -m pytest test_contacts.py -v

To run the performance test use

python performance_test.py

I used GitHub to keep track of the changes I made during the development of this project. I also used GitHub issues to manage different tasks.