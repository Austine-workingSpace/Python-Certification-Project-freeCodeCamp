# Python Certification Projects

This repository contains five small Python projects completed as part of a Python learning journey and the freeCodeCamp-style certification exercises. Each project focuses on a different programming concept: key-value storage, financial records, object-oriented geometry, recursive algorithms, and dictionary-based configuration management.

The projects are intentionally standalone. They do not require third-party packages or a framework, and every implementation lives in a `main.py` file inside its own folder.

## Projects at a Glance

| Project | Folder | Main concept | Key classes or functions |
| --- | --- | --- | --- |
| Hash Table | [`Hash-Table`](./Hash-Table/) | Hashing and collision handling | `HashTable`, `hash`, `add`, `remove`, `lookup` |
| Budget App | [`Budget-App`](./Budget-App/) | Ledgers and financial formatting | `Category`, `create_spend_chart` |
| Polygon Area Calculator | [`Polygon-Area-Calculator`](./Polygon-Area-Calculator/) | Object-oriented programming and inheritance | `Rectangle`, `Square` |
| Tower of Hanoi Algorithm | [`Tower-of-Hanoi-Algorithm`](./Tower-of-Hanoi-Algorithm/) | Recursion and state tracking | `hanoi_solver` |
| User Configuration Manager | [`User-Configuration-Manager`](./User-Configuration-Manager/) | Dictionary operations and input normalization | `add_setting`, `update_setting`, `delete_setting`, `view_settings` |

## Requirements

- Python 3
- No external libraries

Run Python code from the repository root:

```bash
python3 <project-folder>/main.py
```

For example:

```bash
python3 Tower-of-Hanoi-Algorithm/main.py
```

Most files expose classes or functions for use from another Python script rather than providing an interactive command-line interface.

## 1. Hash Table

**Folder:** [`Hash-Table/main.py`](./Hash-Table/main.py)

This project demonstrates how a hash table can map keys to values. `HashTable.collection` is a nested dictionary:

- The outer key is the numeric hash returned for a string.
- The inner dictionary stores the original key and its value.

### How hashing works

The `hash()` method calculates a value by adding the Unicode code point of every character in the key:

```python
sum(ord(character) for character in string)
```

For example, the string `"cat"` produces the sum of the character values for `c`, `a`, and `t`. Because two different strings can produce the same total, the inner dictionary keeps both keys as separate entries in the same bucket. This is a simple collision-handling strategy.

### API

```python
table = HashTable()

table.add("theme", "dark")
table.lookup("theme")     # "dark"
table.lookup("missing")   # None

table.remove("theme")
table.lookup("theme")     # None
```

An existing key is replaced when `add()` receives the same key with a new value. Removing the final key from a bucket also removes that empty bucket from the collection.

## 2. Budget App

**Folder:** [`Budget-App/main.py`](./Budget-App/main.py)

This project models budget categories and the money moving through them. It can record deposits and withdrawals, check whether a category has enough funds, transfer money between categories, display a ledger, and create a text-based spending chart.

### `Category`

Each category has:

- A name
- A ledger of amount and description pairs

```python
food = Category("Food")
food.deposit(100, "monthly budget")
food.withdraw(25.50, "groceries")

print(food.get_balance())  # 74.5
print(food)
```

A withdrawal is accepted only when the requested amount does not exceed the category balance. Accepted withdrawals are stored as negative amounts, while deposits are stored as positive amounts.

Transfers are two ledger operations: the source withdraws money with a transfer description, and the destination deposits it with a matching description.

### Text representation

`str(category)` creates a formatted ledger containing:

- A title line of asterisks
- At most 23 characters of each description
- Up to seven characters of each formatted amount
- The current balance

### Spending chart

`create_spend_chart(categories)` calculates each category's withdrawals and scales those totals into ten-percent bands. It produces a chart with percentages from 100 down to 0, plus the category names written vertically below the bars.

```python
entertainment = Category("Entertainment")
entertainment.deposit(50)
entertainment.withdraw(15, "movie")

print(create_spend_chart([food, entertainment]))
```

The chart divides withdrawals by the total amount spent, so the categories being charted should contain at least one withdrawal.

## 3. Polygon Area Calculator

**Folder:** [`Polygon-Area-Calculator/main.py`](./Polygon-Area-Calculator/main.py)

This object-oriented project provides two shape classes. `Square` inherits from `Rectangle`, so it reuses the rectangle area, perimeter, diagonal, picture, and capacity methods while overriding behavior that must keep both sides equal.

### `Rectangle`

Create and inspect a rectangle:

```python
rectangle = Rectangle(5, 3)

rectangle.get_area()       # 15
rectangle.get_perimeter()  # 16
rectangle.get_diagonal()   # 5.830951...
str(rectangle)             # "Rectangle(width=5, height=3)"
print(rectangle.get_picture())
```

Available methods include:

- `set_width(width)` and `set_height(height)`
- `get_area()`
- `get_perimeter()`
- `get_diagonal()`
- `get_picture()`
- `get_amount_inside(shape)`

`get_picture()` returns one `*` per unit of width and height. It refuses to draw shapes larger than 50 units in either dimension.

`get_amount_inside(shape)` reports how many copies of another shape can fit inside the rectangle using whole-number division.

### `Square`

A square needs only a side length:

```python
square = Square(4)

str(square)               # "Square(side=4)"
square.set_side(6)
square.get_area()         # 36
square.set_width(7)       # This also changes the height
square.height             # 7
```

The square overrides width and height setters so that all sides remain equal. For example, changing `set_width()` updates both dimensions.

## 4. Tower of Hanoi Algorithm

**Folder:** [`Tower-of-Hanoi-Algorithm/main.py`](./Tower-of-Hanoi-Algorithm/main.py)

This project solves the Tower of Hanoi puzzle recursively. The function records the state of all three rods after each move and returns those states as a newline-separated string.

Call the solver with the number of disks:

```python
solution = hanoi_solver(3)
print(solution)
```

The output begins with the initial state and contains one state per move:

- Rod A starts with disks from largest to smallest.
- Rod B starts empty.
- Rod C starts empty.
- Disk `1` is the smallest disk.
- A move removes the top disk from a rod and adds it to another.

For `n` disks, the function records `2^n` states in total, including the initial state. This means:

- 3 disks require 7 moves.
- 4 disks require 15 moves.
- 10 disks require 1023 moves.

The implementation solves larger cases by:

1. Moving `n - 1` disks to the auxiliary rod.
2. Moving disk `n` to the destination rod.
3. Moving the `n - 1` disks from the auxiliary rod to the destination.

## 5. User Configuration Manager

**Folder:** [`User-Configuration-Manager/main.py`](./User-Configuration-Manager/main.py)

This project provides simple operations for a dictionary of user settings.

```python
settings = {
    "theme": "dark",
    "language": "english",
    "notifications": "enabled"
}
```

Keys and values supplied to `add_setting()` and `update_setting()` are normalized with `.lower()`. Keys passed to `delete_setting()` are also normalized.

### Available operations

```python
add_setting(settings, ("VOLUME", "HIGH"))
# "Setting 'volume' added with value 'high' successfully!"

update_setting(settings, ("THEME", "LIGHT"))
# "Setting 'theme' updated to 'light' successfully!"

delete_setting(settings, "LANGUAGE")
# "Setting 'language' deleted successfully!"

print(view_settings(settings))
```

`view_settings()`:

- Returns `"No settings available."` for an empty dictionary.
- Otherwise, prints a heading and one capitalized key/value pair per line.

When a setting already exists or cannot be found, the add, update, and delete functions return descriptive error messages instead of changing the dictionary.

## Example Import Pattern

Because the folders use hyphenated names, use `importlib` when loading a module programmatically:

```python
import importlib.util

spec = importlib.util.spec_from_file_location(
    "budget",
    "Budget-App/main.py"
)
budget = importlib.util.module_from_spec(spec)
spec.loader.exec_module(budget)

food = budget.Category("Food")
food.deposit(100)
print(food.get_balance())
```

Running the files directly is useful for confirming syntax and execution. There is no shared package setup or unified command that runs all five projects.

## Repository Structure

```text
python-Certification-Project-freeCodeCamp/
├── Budget-App/
│   └── main.py
├── Hash-Table/
│   └── main.py
├── Polygon-Area-Calculator/
│   └── main.py
├── Tower-of-Hanoi-Algorithm/
│   └── main.py
├── User-Configuration-Manager/
│   └── main.py
└── README.md
```

## Learning Outcomes

Together, these projects demonstrate:

- Basic and nested dictionary operations
- Classes, methods, and inheritance
- Function composition and code organization
- Recursive problem solving
- Input normalization and validation
- String formatting and console-friendly output
- Ledgers, totals, transfers, and data visualization
- Hashing and handling collisions
