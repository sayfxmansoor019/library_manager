General Information:
Run the demo from this folder with `python3 main.py`.
It uses only the Python standard library and is compatible with Python 3.12 or later. 
The full console output from the final run is in `output.txt`.



1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

Answer:
LibraryItem describes shared state and behaviour, but it cannot define one correct late fee rate for every type. Making late_fee() abstract means Python raises TypeError if code tries to instantiate a child class that has not implemented it, such as an incomplete DVD.

2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?

Answer:
Python name mangles __available to discourage direct access, so item.__available raises AttributeError. is_available() provides a clear, stable way to check the status while keeping changes controlled by the item's methods.

3. What is the difference between LibraryItem.total_items and self.title?

Answer:
LibraryItem.total_items is a class attribute shared by every library item and counts all constructed items. self.title is an instance attribute, so each item stores its own title.