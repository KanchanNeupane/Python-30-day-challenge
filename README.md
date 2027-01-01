# Python 30-Day Challenge
I'm a CSIT student learning Python from scratch in 30 days.

## Goal
Build 2-3 real projects I can explain line by line, and code every day.

## Resources
- CS50P (Harvard)
- Exercism Python track
- Automate the Boring Stuff with Python

## Daily Log

### Day 1
- CS50P lecture 0 (functions, variables, strings)
- **What I built:** `variables.py`, `calculator.py`
- **What I learned:** how `input()`,`print()`,`strip()`,`capitalize()`,`title()` and `split()` works, how to use def and how f-strings format text
- **What was hard:** honestly, working with f strings was a bit confusing

### Day 2
- CS50P lecture 1 (conditionals)
- **What I built:** `conditionals.py`, `grade.py`, `parity.py`, `house.py`
- **What I learned:** `if`/`elif`/`else`, `and`/`or`, parity with `%`, defining functions with `return`, indentation rules,  and `match` with `case |` and the `case _` wildcard 

### Day 3
- CS50P lecture 2 (loops)
- **What I built:** `codecat.py`,`hogwarts.py`,`mario.py`
- **What I learned:**
- `for` loops: repeat something for each item or a set number of times
- `while` loops: keep going until a condition changes
- `range()`: set how many times a loop runs
- `len()`: get the number of items or characters, often used inside `range(len(...))`
- `_`: a throwaway variable name for a loop counter I don't use
- Lists `[]`: ordered collections of items
- Dictionaries `{}`: data stored as key-value pairs
- Lists of dictionaries: a small "database" where each dictionary is a row
-`None`: represents "no value" (checked with `is None`)

### Day 4
- CS50P lecture 3 (Exceptions)
- **What I built:** `number.py`, `hello.py`
- **What I learned:**
- Types of errors: `SyntaxError`, `ValueError`, and `NameError`
- `try` and `except`: catch an error while the program runs so it doesn't crash. I name the specific error, like `except         ValueError`
- `else`: runs only when the `try` block succeeded with no error
- Loops for input: use `while True` to keep asking until the user gives valid input
- `pass`: do nothing when an error happens (use carefully, it can hide bugs)
- `raise`: trigger an error myself (just touched on it)
- Functions for error handling: wrote a function that takes a prompt as an argument, keeps asking until the input is valid,     and returns the result

### Day 5
- CS50P lecture 4 (Libraries)
- **What I built:** `say.py`, `sayings.py`,`itunes.py`,`name.py`, `average.py`, `generate.py`
- **What I learned:**
-  Modules and `import`: reuse code from Python's standard library
- `random` library
- `random.choice()`: pick a random item (coin toss: heads or tails)
- `random.shuffle()`: shuffle a list in place (cards, names)
- `random.randint()`: generate a random integer in a range
- `statistics` library: `mean()` and `median()`
- Command-line arguments
- `sys.argv`: list of arguments typed after the file name (argument vector)
- Slicing like `sys.argv[1:]` to skip the file name
- Handling `IndexError` with `try`/`except`, or more cleanly with `if len(sys.argv) ...`
- `sys.exit()`: stop the program, optionally with a message
- Packages and `pip`: installed third-party packages, like `cowsay`
- APIs: used `requests.get()` to call the iTunes API and read the JSON response
- My own library: wrote my own module and imported it to say hello and goodbye

### Day 6
- CS50P lecture 5 (Unit Tests)
- **What I built:** `hello.py`, `test_hello.py`, `calculator.py`, `test_calculator.py` and `__init__.py`
- **What I learned:**
- Why test : checking that my code works instead of trying it by hand each time
- `assert`: states what should be true; raises `AssertionError` if it isn't
- `try`/`except AssertionError`: catching failed assertions (works, but gets long)
- `pytest`: installed it and used it to run tests and report failures
- Separate test functions: one for positive numbers, one for negative, one for zero, and so on
- Testing for errors: `pytest.raises(TypeError)` checks that bad input raises the right error
- Test folder: made a `test` folder with `hello.py` and its test file
- `__init__.py`: marks a folder as a package so files can be imported from it
- Importing my own functions into the test file

### Day 7
- Number Guessing Game
- **What I built:** `numberguess.py`

- **What it does:**
The program picks a secret random number. A cow asks me to guess it, and after each wrong guess the cow tells me if it was too high or too low. When I get it right, the cow tells me how many guesses it took.

- **What I used**
- `random.randint()`: pick the secret number once, before the loop starts
- `while True` and `break`: keep asking until the guess is correct
- `if` / `elif` / `else`: compare the guess with the secret number
- `try` / `except ValueError`: keep asking if the input isn't a whole number
- Functions: `main()` for the game and `get_guess()` for validated input, which returns the number
- `if __name__ == "__main__"`: runs the game only when the file is run directly
- `cowsay`: the cow speaks the question, the hints and the errors

### Day 8
- CS50P lecture 6 (File I/O)
- **What I built:** `names.py`, `names.csv`, `costumes.py`, `students.py` and `students.csv`
- **What I learned:**
- Opening files with `open()`: modes `"r"` (read), `"w"` (write, erases existing content) and `"a"` (append)
- `with open(...) as file`: closes the file automatically
- Writing: `file.write()`, adding `\n` myself for new lines
- Reading: `file.readlines()` and looping over lines, with `.strip()` / `.rstrip()` to remove the newline
- `sorted()`: sorting data read from a file
- Lists vs dictionaries: a list of dictionaries is easier than lists once records have several fields
- CSV (comma-separated values)
  - `csv.reader`: rows as lists
  - `csv.DictReader`: rows as dictionaries, using the header names
  - `csv.writer` / `csv.DictWriter`: writing rows
  - The `csv` module handles commas inside values, unlike splitting by hand
- Pillow: read how `PIL.Image` can combine images into an animated GIF (touched the concept)
- **What was hard:** honestly, this was the most confusing and time consuming topics yet would revise again.

### Day 9
- CS50P lecture 7 (Regular Expressions)
- **What I built:** `validate.py`,`format.py`, and `twitter.py`
- **What I learned:**
- The `re` library for validating and cleaning user input
- **Quantifiers:**
  - `.` any character except newline
  - `*` zero or more
  - `+` one or more
  - `?` zero or one (optional)
  - `{m}` exactly m times
  - `{m,n}` between m and n times
- **Raw strings** (`r"..."`) and `\` to escape special characters, like `\.` for a literal dot
- **Anchors:** `^` start of string, `$` end of string
- **Sets:** `[abc]` any one of these, `[^abc]` anything except these
- **Shorthand classes:**
  - `\d` digit, `\D` non-digit
  - `\w` word character (letter, digit, underscore), `\W` non-word
  - `\s` whitespace, `\S` non-whitespace
- **`A|B`:** either A or B
- **Groups:** `( )` captures part of a match, `(?: )` groups without capturing
- **Flags:** `re.IGNORECASE`
- **Functions:**
   - `re.search()`: find a pattern anywhere in the string
   - `re.fullmatch()`: the whole string must match
   - `re.sub()`: replace matches
   - `re.split()`: split on a pattern
   - `re.findall()`: return a list of all matches
- **Walrus operator `:=`:** assigns and tests in one line, like `if matches := re.search(...)`
- **Plain string methods:** `url.replace()` and `url.removeprefix()` are simpler when no pattern is needed
  - Applied it to validating an email, extracting a username from a URL, and formatting a user's name
- **What was hard:** group numbering (`(www\.)?` took `group(1)`, so I printed the wrong thing), unbalanced parentheses, and  remembering when to use `search` vs `fullmatch`

### Day 10 
- **Topic:** CS50P lecture 8 (Object oriented programming 1.0)
- **What I built:** `student.py`
- **What I learned:**
  - **Tuples:** indexed by position, immutable (can't be changed)
  - **Dictionaries:** accessed by key, mutable (`student["house"] = "Ravenclaw"`)
  - **Classes:** a blueprint for making my own type of object, named with a capital letter (`Student`)
  - **Objects (instances):** one thing made from a class, like `Student(first, middle, last, house)`
  - **`__init__` (dunder init):** the constructor, which runs automatically when an object is created
  - **`self`:** the object itself, so `self.house` is that object's own attribute
  - **Attributes:** values stored on the object (`self.first`, `self.house`)
  - **`raise ValueError`** inside `__init__`: stops an invalid object from ever being created
  - **`__str__`:** controls what `print(student)` shows
  - **Methods:** functions inside a class, like the `charisma()` idea (commented out, to finish)

### Day 11
- **Topic:** CS50P lecture 8 (Object-Oriented Programming 2.0)
- **What I built:** `student.py`, `vault.py`, `wizard.py`, `hat.py` and `type.py`
- **What I learned:**
  - **`@property` (getter) and `@attr.setter`:** control how an attribute is read and written, with validation. The real value is stored as `self._attr`
  - **Types are classes:** `int`, `str`, `list` and `dict` are classes, and `type()` shows which one an object is
  - **`@classmethod`:** a method that belongs to the class and receives `cls`. Used for alternative constructors and for data shared by the whole class
  - **`@staticmethod`:** a function inside a class that needs neither `self` nor `cls`
  - **Inheritance:** subclasses reuse a superclass with `super().__init__()`
  - **Operator overloading:** `__add__(self, other)` defines what `+` does for my own objects

### Day 12
- **Topic:** CS50P lecture 9 (Et Cetera 1.0)
- **What I built:** `houses.py`, `meows.py`, `bank.py`
- **What I learned:**
  - **Sets:** unique values only, unordered. `set()` makes an empty set (`{}` is an empty dict). `.add()` adds an item, and `sorted()` turns a set into a sorted list
  - **Set comprehension:** `{student["house"] for student in students}`
  - **Global variables:** assigning to a variable inside a function makes it local, which causes `UnboundLocalError`. The `global` keyword fixes it, but a class with instance attributes (`self.balance`) is cleaner
  - **Constants:** written in ALL_CAPS at the top of the file. Python doesn't enforce them, it's a convention telling others not to change them
  - **Type hints:** `n: int`, `-> None`, `-> str`. Ignored by Python at runtime
  - **`mypy`:** checks type hints without running the code, with `python -m mypy meows.py`
  - **Docstrings:** triple-quoted description of a function, class or module
    
### Day 13
- **Topic:** CS50P lecture 9 (Et Cetera 2.0)
- **What I built:** `meowscmd.py`, `yell.py`, `unpack.py`, `gryffindors.py`, `dictcomp.py`, `sleep.py and `sayy.py`
- **What I learned:**
  - **`argparse`:** handles command-line flags like `-n 3`, builds `-h` help automatically, and `type=int` converts the value
  - **`*args` and `**kwargs`:** `*args` collects positional arguments (a tuple), `**kwargs` collects named arguments (a dict)
  - **Unpacking:** `print(*words)` passes each item as a separate argument
  - **`map()` and `filter()`:** apply a function to every item, or keep only items that pass a test
  - **List and dict comprehensions:** `[w.upper() for w in words]`, `{s: "Gryffindor" for s in students}`
  - **`lambda`:** a small one-line function, used as `key=` in `sorted()`
  - **`enumerate()`:** gives the index and the item together
  - **Generators and `yield`:** produce one value at a time, so huge sequences don't fill memory
  - **`pyttsx3`:** made the computer speak, combined with `cowsay`

### Day 14
- Contact Book
- **What I built:** `contacts.py`

- **What it does:**
A command-line contact manager. I can add a contact, list all contacts sorted by name, search by name, and delete by email. Everything is validated before it is saved, duplicate emails are rejected, and the data is stored in `contacts.csv`, which is created automatically.

- **What I used:**
  - `Contact` class with `@property` getters and setters: validate the name, email and phone, so an invalid contact can never be created
  - `re.fullmatch()`: regex checks for the email pattern and the 10-digit phone number
  - `raise ValueError` and `try` / `except ValueError`: report bad input and ask again
  - `@classmethod` `from_row()` and `to_row()`: convert between `Contact` objects and CSV rows
  - `csv.DictReader` and `csv.DictWriter`: load and save contacts
  - `argparse`: handles the `add`, `list`, `search` and `delete` commands
  - List comprehensions: filter contacts for `search` and `delete`
  - A set: `{c.email for c in contacts}` detects duplicate emails
  - `sorted()` with `lambda`: sort contacts by name
  - `FileNotFoundError`: start with an empty list if the file doesn't exist yet
  - Type hints, checked with `python -m mypy contacts.py`
  - `if __name__ == "__main__"`: runs `main()` only when the file is run directly

### Day 15
- **Topic:** Tech with Tim (SQL basics with MySQL)
- **What I built:** `sql.py`
- **What I learned:**
  - **`mysql-connector-python`:** connects Python to a MySQL server. The old `mysql-connector` package can't log in to MySQL 8, so I uninstalled it and installed this one
  - **`mysql.connector.connect()`:** takes host, user and password. The `database=` option only works after the database exists
  - **`cursor.execute()`:** runs SQL statements from Python
  - **`CREATE DATABASE IF NOT EXISTS` and `CREATE TABLE IF NOT EXISTS`:** safe to run more than once
  - **`INSERT INTO ... VALUES (%s, %s)`:** parameterized queries, never f-strings, to avoid SQL injection
  - **`conn.commit()`:** saves changes after `INSERT`, `UPDATE` or `DELETE`
  - **`PRIMARY KEY`, `AUTO_INCREMENT` and `NOT NULL`:** basic table rules
  - **`input("Password: ")`:** keeps the password out of the code and out of GitHub
- **What was hard:** setup took most of the day. `caching_sha2_password` was not supported by the old package, `getaddrinfo failed` came from my internet dropping during `pip install`, and `Unknown database 'mydb'` appeared because I connected before creating it.

### Day 16
- **Topic:** Tech with Tim (SQL tables, inserting, selecting and altering (MySQL))
- **What I built:** `db.py`
- **What I learned:**
  - **Tables, rows and columns:** a table is like a spreadsheet tab, each row is one record (a person) and each column is a field (`name`, `age`)
  - **`CREATE TABLE`:** made `Person` and `Citizens` tables with column types
  - **Data types:**
    - `VARCHAR(50)`: text up to 50 characters
    - `SMALLINT UNSIGNED`: a small whole number that can't be negative, good for age
    - `DATETIME`: stores a date and time
    - `ENUM('M','F','O')`: only allows one of the listed values
  - **Constraints:** `PRIMARY KEY` (unique for every row), `AUTO_INCREMENT` (MySQL fills in the id) and `NOT NULL` (a value is required)
  - **`DESCRIBE`:** shows a table's columns and types
  - **`INSERT INTO ... VALUES (%s, %s)`:** parameterized queries, with `datetime.now()` for the created time
  - **`db.commit()`:** saves the inserted data
  - **`SELECT * FROM ... WHERE ... ORDER BY ... DESC`:** read specific rows in a chosen order
  - **`fetchone()` vs looping over the cursor:** get one row, or all of them
  - **`ALTER TABLE`:** `ADD COLUMN`, `DROP` a column and `CHANGE` a column name

### Day 17
- **Topic:** Tech with Tim(Linking tables with a foreign key (one-to-one)) 
- **What I built:** `db.py`
- **What I learned:**
  - **Foreign key:** `FOREIGN KEY (userId) REFERENCES Users(id)` makes a column match an id in another table, so no score can exist without a real user
  - **Relationship types:** one-to-one, one-to-many, many-to-one, many-to-many
  - **`DEFAULT 0`:** gives a column a value when none is inserted
  - **`cursor.lastrowid`:** the `AUTO_INCREMENT` id of the row just inserted, used to fill the linked table
  - **`enumerate()` with tuples:** `(last_id,) + user_scores[x]` builds one row from two lists
  - **`CREATE TABLE IF NOT EXISTS`:** safe to run more than once
  - **Order matters:** create `Users` before `Scores`, and drop `Scores` before `Users`

### Day 18
- **Topic:** SQLite with Python, `UNIQUE` and `JOIN`, plus revising MySQL operations in SQLite
- **What I built:** `insertingdata.py`, `updating.py` and `delete.py`,`deleteduplicates.py`, `unique.py` demo, and `join.py` (all in `Techwithkanchan.db`)
  
- **What I learned:**
  - **`sqlite3`:** built into Python, needs no server or password, and uses `?` placeholders (MySQL uses `%s`)
  - **`INSERT`, `SELECT`, `UPDATE`, `DELETE`:** the same operations as MySQL, always with `WHERE` on `UPDATE` and `DELETE`
  - **Removing duplicates:** filter in Python or SQL, but `UNIQUE` prevents them in the first place
  - **`UNIQUE`:** the database refuses a repeated value, raising `sqlite3.IntegrityError`, which I catch with `try`/`except`
  - **`JOIN`:** `FROM sample JOIN sample2 ON sample.contacts = sample2.contacts` combines rows that match in both tables
  - **`INSERT OR IGNORE`:** skips a row that would break `UNIQUE`
  - **`typeof()`:** shows a stored value's type
    
### Day 19
- **Topic:** The contact book rebuilt on SQLite
- **What I built:** `contacts_db.py`, with add, list, update, search and delete functions using `contacts.db`

- **What I learned:**
  - **`LEFT JOIN`:** keeps every row from the left table, with `None` where there is no match. `WHERE ... IS NULL` finds the unmatched rows
  - **`get_connection()`:** a function that opens a fresh connection, creates the table if needed, and returns the connection
  - **`with connection:`:** commits on success and rolls back on error, but doesn't close the connection, so I close it in `finally`
  - **`UNIQUE` on `email`:** the database blocks duplicates and raises `sqlite3.IntegrityError`, which I turn into a `ValueError`. This replaced my set-based duplicate check
  - **`LIKE ?` with `f"%{term}%"`:** searches part of a name
  - **`cursor.rowcount`:** tells me how many rows an `UPDATE` or `DELETE` changed
  - **`if __name__ == "__main__":`:** keeps the seed data from running when the file is imported
    
- **What was hard:** a global connection got closed after the first insert, so the next calls crashed with "Cannot operate on a closed database". The fix was a fresh connection per function.
  
- **Tomorrow:** connect the `Contact` class validation and `argparse` commands to the SQLite functions


### Day 20 – Completing the SQLite Contact Book
- **Topic:** Integrating OOP, SQLite, input validation, and command-line arguments.
- **What I built:**
  - Continued the SQLite Contact Book project from Day 19.
  - Connected my existing `Contact` class with the SQLite database functions.
  - Integrated `app.py` with `contacts_db.py`.
  - Implemented command-line operations using Python's `argparse`.
  - Added commands to add, list, search, delete, and edit contacts.
  - Reused the `show()` function to display database records consistently.

- **What I learned:**
  - **OOP integration:** Used my `Contact` class to validate contact information before inserting it into the database.
  - **`argparse`:** Used command-line arguments to perform different operations without writing a menu-based program.
  - **`choices`:** Restricted commands to valid options such as `add`, `list`, `search`, `delete`, and `edit`.
  - **`nargs="?"`:** Made the command value optional.
  - **`parser.error()`:** Displayed appropriate usage errors when required arguments were missing.
  - **Function integration:** Imported database functions from `contacts_db.py` and reused them in `app.py`.
  - **Boolean return values:** Used `cursor.rowcount > 0` to determine whether an update or delete operation was successful.
  - **Database consistency:** Used the database's `UNIQUE` constraint to prevent duplicate email addresses.
  - **Separation of concerns:** Kept contact validation, database operations, and command-line interaction in separate modules.

- **What was hard:**
  - Encountered a `ValueError: too many values to unpack (expected 3)` because `SELECT *` returned four columns, including the contact ID. Fixed it by explicitly selecting only `name`, `email`, and `phone`.
  - Learned that `with connection:` handles transactions but does not automatically close the database connection.

- **Tomorrow:** Write pytest tests for the Contact Book.
 
