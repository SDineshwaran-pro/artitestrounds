"""
generators_fresher.py — Fresher-level (entry-level graduate) question
pools for Java, C, and Python.

Design: a hand-written CORE set of ~20 solid conceptual questions per
language, PLUS a template-based generator that produces many parameterized
"predict the output / explain what this does" questions from a handful
of template families. This is the honest, sustainable way to reach large
volume without 300 hand-typed near-duplicates per language — widening the
parameter ranges below instantly gives you more, at the same quality.

Every generated question still follows the same dict schema the scorer
expects: id, category, track, level, type, question, ideal_answer,
keywords, min_words.
"""

import random

# ---------------------------------------------------------------------------
# JAVA
# ---------------------------------------------------------------------------

JAVA_CORE = [
    {"q": "What is the difference between JDK, JRE, and JVM?",
     "a": "JDK is the full development kit including compiler and tools, JRE is the runtime environment needed to run Java programs, and JVM is the virtual machine that actually executes the compiled bytecode.",
     "kw": ["jdk", "jre", "jvm", "bytecode", "compiler"], "mw": 15},
    {"q": "What is the difference between '==' and '.equals()' for comparing objects in Java?",
     "a": "'==' compares object references to check if they point to the same memory location, while '.equals()' compares the actual content/value of objects, and is typically overridden for meaningful value comparison like Strings.",
     "kw": ["reference", "equals", "value comparison", "override"], "mw": 15},
    {"q": "Explain method overloading vs method overriding.",
     "a": "Overloading means having multiple methods with the same name but different parameters within the same class, resolved at compile time, while overriding means a subclass provides a specific implementation of a method already defined in its superclass, resolved at runtime.",
     "kw": ["overload", "override", "compile time", "runtime", "subclass"], "mw": 20},
    {"q": "What are the four pillars of Object-Oriented Programming?",
     "a": "The four pillars are Encapsulation, bundling data and methods together and restricting direct access; Abstraction, hiding implementation details; Inheritance, reusing behavior from a parent class; and Polymorphism, allowing objects to take multiple forms through overriding or interfaces.",
     "kw": ["encapsulation", "abstraction", "inheritance", "polymorphism"], "mw": 20},
    {"q": "What is the difference between an abstract class and an interface in Java?",
     "a": "An abstract class can have both abstract and concrete methods and supports single inheritance, while an interface traditionally only declares method signatures (though it can now have default methods) and a class can implement multiple interfaces.",
     "kw": ["abstract class", "interface", "multiple inheritance", "default method"], "mw": 20},
    {"q": "What is exception handling and what is the purpose of try-catch-finally?",
     "a": "Exception handling manages runtime errors gracefully. Code that might throw an error goes in try, the catch block handles the specific exception type, and finally runs cleanup code regardless of whether an exception occurred.",
     "kw": ["try", "catch", "finally", "exception", "runtime error"], "mw": 20},
    {"q": "What is the difference between checked and unchecked exceptions?",
     "a": "Checked exceptions must be declared or caught at compile time, like IOException, while unchecked exceptions, like NullPointerException, extend RuntimeException and aren't required to be handled explicitly.",
     "kw": ["checked exception", "unchecked exception", "runtimeexception", "compile time"], "mw": 15},
    {"q": "What is a constructor in Java, and what is a default constructor?",
     "a": "A constructor is a special method used to initialize an object when it's created, sharing the class name and no return type. A default constructor is automatically provided by Java with no arguments if no constructor is explicitly defined.",
     "kw": ["constructor", "initialize", "default constructor", "object creation"], "mw": 15},
    {"q": "What is the difference between ArrayList and LinkedList in Java?",
     "a": "ArrayList is backed by a dynamic array offering fast random access but slower insertions/deletions in the middle, while LinkedList is backed by a doubly linked list offering faster insertions/deletions but slower random access.",
     "kw": ["arraylist", "linkedlist", "random access", "insertion", "array"], "mw": 20},
    {"q": "What does the 'static' keyword mean in Java?",
     "a": "The 'static' keyword means a member belongs to the class itself rather than to any instance, so it's shared across all objects and can be accessed without creating an instance.",
     "kw": ["static", "class member", "instance", "shared"], "mw": 15},
    {"q": "What is the purpose of the 'final' keyword in Java?",
     "a": "'final' prevents modification: a final variable can't be reassigned, a final method can't be overridden, and a final class can't be subclassed.",
     "kw": ["final", "variable", "method", "class", "immutable"], "mw": 15},
    {"q": "Explain what happens during Java's garbage collection at a basic level.",
     "a": "Garbage collection automatically frees memory used by objects that are no longer reachable from any active reference, removing the need for manual memory management like in C or C++.",
     "kw": ["garbage collection", "memory", "reachable", "reference"], "mw": 15},
    {"q": "What is a package in Java and why is it used?",
     "a": "A package groups related classes and interfaces together, helping avoid naming conflicts, organizing code logically, and controlling access with visibility modifiers.",
     "kw": ["package", "namespace", "organize", "access modifier"], "mw": 15},
    {"q": "What is polymorphism and give a simple example in Java.",
     "a": "Polymorphism allows objects of different classes to be treated through a common interface, such as a Shape reference pointing to a Circle or Square object, calling the same method name but getting different behavior depending on the actual object type.",
     "kw": ["polymorphism", "interface", "method", "object type"], "mw": 20},
    {"q": "What is the difference between String, StringBuilder, and StringBuffer in Java?",
     "a": "String is immutable, meaning every modification creates a new object, while StringBuilder is mutable and faster for frequent modifications in single-threaded contexts, and StringBuffer is also mutable but synchronized, making it thread-safe at some performance cost.",
     "kw": ["string", "stringbuilder", "stringbuffer", "immutable", "thread-safe"], "mw": 20},
    {"q": "What is the difference between public, private, protected, and default access modifiers?",
     "a": "Public members are accessible from anywhere, private members are only accessible within the same class, protected members are accessible within the same package and subclasses, and default (no modifier) is accessible only within the same package.",
     "kw": ["public", "private", "protected", "default", "access modifier"], "mw": 20},
    {"q": "What is a HashMap and how does it work internally at a high level?",
     "a": "A HashMap stores key-value pairs, computing a hash code for each key to determine which bucket to store it in, allowing average constant-time lookup, insertion, and deletion, with collisions handled via linked lists or trees in that bucket.",
     "kw": ["hashmap", "hash code", "bucket", "key-value", "collision"], "mw": 20},
    {"q": "What is multithreading and why would you use it?",
     "a": "Multithreading allows a program to execute multiple threads concurrently, useful for improving performance on multi-core processors, keeping an application responsive while doing background work, or handling multiple client requests simultaneously.",
     "kw": ["thread", "concurrent", "multi-core", "responsive"], "mw": 15},
    {"q": "What is the purpose of the 'this' keyword in Java?",
     "a": "'this' refers to the current object instance, commonly used to distinguish instance variables from parameters with the same name, or to call another constructor within the same class.",
     "kw": ["this", "current instance", "constructor", "instance variable"], "mw": 15},
    {"q": "What is an array in Java and how is it different from an ArrayList?",
     "a": "An array has a fixed size set at creation and can hold primitives or objects, while an ArrayList is a resizable collection from the Java Collections Framework that only holds objects and can grow or shrink dynamically.",
     "kw": ["array", "arraylist", "fixed size", "resizable", "primitive"], "mw": 20},
]

# ---------------------------------------------------------------------------
# C
# ---------------------------------------------------------------------------

C_CORE = [
    {"q": "What is a pointer in C and why is it useful?",
     "a": "A pointer is a variable that stores the memory address of another variable, useful for direct memory manipulation, passing large structures efficiently by reference, dynamic memory allocation, and building data structures like linked lists.",
     "kw": ["pointer", "memory address", "reference", "dynamic memory"], "mw": 20},
    {"q": "What is the difference between malloc() and calloc()?",
     "a": "malloc() allocates a block of uninitialized memory of a given size, while calloc() allocates memory for an array of elements and initializes all bytes to zero, taking two arguments: number of elements and size of each.",
     "kw": ["malloc", "calloc", "uninitialized", "zero-initialized", "dynamic allocation"], "mw": 20},
    {"q": "What is the difference between structures (struct) and unions in C?",
     "a": "A struct allocates separate memory for each member so all members can hold values simultaneously, while a union allocates shared memory sized to its largest member, so only one member holds a valid value at any time.",
     "kw": ["struct", "union", "shared memory", "member"], "mw": 20},
    {"q": "What is a memory leak, and how do you avoid one in C?",
     "a": "A memory leak occurs when dynamically allocated memory is never freed and becomes unreachable, wasting resources over time. It's avoided by always pairing malloc/calloc with a corresponding free() once the memory is no longer needed.",
     "kw": ["memory leak", "free", "malloc", "unreachable"], "mw": 15},
    {"q": "What is the difference between call by value and call by reference in C?",
     "a": "Call by value passes a copy of the argument, so changes inside the function don't affect the original variable, while call by reference passes a pointer to the original variable, allowing the function to modify the caller's data directly.",
     "kw": ["call by value", "call by reference", "pointer", "copy"], "mw": 20},
    {"q": "What is the difference between an array and a pointer in C?",
     "a": "An array is a fixed-size, contiguous block of memory whose name decays to a pointer to its first element in most expressions, but unlike a pointer, an array's size is fixed at compile time and it can't be reassigned to point elsewhere.",
     "kw": ["array", "pointer", "contiguous memory", "decay", "fixed size"], "mw": 20},
    {"q": "What are storage classes in C (auto, static, extern, register)?",
     "a": "auto is the default local, function-scoped storage; static preserves a variable's value between function calls and limits linkage to the file; extern declares a variable defined elsewhere, enabling sharing across files; and register suggests storing a variable in a CPU register for faster access.",
     "kw": ["auto", "static", "extern", "register", "storage class"], "mw": 20},
    {"q": "What is a segmentation fault and what commonly causes it?",
     "a": "A segmentation fault occurs when a program tries to access memory it isn't allowed to, commonly caused by dereferencing a null or uninitialized pointer, buffer overflows, or accessing freed memory.",
     "kw": ["segmentation fault", "null pointer", "buffer overflow", "freed memory"], "mw": 15},
    {"q": "What is the difference between '#define' and 'const' for defining constants in C?",
     "a": "'#define' is a preprocessor directive that does a textual substitution before compilation with no type checking, while 'const' creates a typed, scoped variable that the compiler enforces as read-only, offering better type safety and debuggability.",
     "kw": ["#define", "const", "preprocessor", "type safety", "textual substitution"], "mw": 20},
    {"q": "Explain the difference between pass-by-value and passing an array to a function in C.",
     "a": "Regular variables are passed by value, copying their content, but arrays decay to a pointer to their first element when passed to a function, so the function actually receives the address and can modify the original array's contents.",
     "kw": ["pass by value", "array decay", "pointer", "modify original"], "mw": 20},
    {"q": "What is recursion and what are the risks of using it without a proper base case?",
     "a": "Recursion is when a function calls itself to solve smaller instances of a problem. Without a proper base case, it never stops calling itself, leading to a stack overflow as each call consumes stack memory.",
     "kw": ["recursion", "base case", "stack overflow", "function call"], "mw": 20},
    {"q": "What is the difference between a header file and a source file in C?",
     "a": "A header file (.h) typically contains function declarations, macros, and type definitions shared across files, while a source file (.c) contains the actual implementation/definitions, and includes the corresponding header to access shared declarations.",
     "kw": ["header file", "source file", "declaration", "definition", "include"], "mw": 20},
    {"q": "What does the 'volatile' keyword mean in C?",
     "a": "'volatile' tells the compiler that a variable's value can change unexpectedly, such as by hardware or another thread, preventing the compiler from applying optimizations that assume the value stays constant between accesses.",
     "kw": ["volatile", "compiler optimization", "hardware", "unexpected change"], "mw": 15},
    {"q": "What is a dangling pointer and how does it occur?",
     "a": "A dangling pointer points to memory that has already been freed or gone out of scope, and using it can cause undefined behavior. It commonly occurs after calling free() on memory without setting the pointer to NULL afterward.",
     "kw": ["dangling pointer", "freed memory", "undefined behavior", "null"], "mw": 15},
    {"q": "What is the difference between a stack and a heap in the context of C program memory?",
     "a": "The stack stores local variables and function call information, automatically managed and freed when a function returns, while the heap is used for dynamically allocated memory via malloc/calloc that persists until explicitly freed.",
     "kw": ["stack", "heap", "local variable", "dynamic allocation", "function call"], "mw": 20},
    {"q": "What is a function pointer in C and why would you use one?",
     "a": "A function pointer stores the address of a function, allowing functions to be passed as arguments, stored in arrays, or used to implement callback mechanisms and simple polymorphism-like behavior in C.",
     "kw": ["function pointer", "callback", "address", "polymorphism"], "mw": 15},
    {"q": "What is typedef used for in C?",
     "a": "typedef creates an alias for an existing type, making complex declarations like struct types or function pointers easier to read and use throughout the code.",
     "kw": ["typedef", "alias", "type", "readability"], "mw": 15},
    {"q": "What is the difference between '++i' and 'i++'?",
     "a": "'++i' is pre-increment, which increases the value of i before it's used in the expression, while 'i++' is post-increment, which uses the current value of i in the expression first and increments it afterward.",
     "kw": ["pre-increment", "post-increment", "++i", "i++"], "mw": 15},
    {"q": "What is a NULL pointer and why should you check for it?",
     "a": "A NULL pointer doesn't point to any valid memory location. Checking for it before dereferencing prevents segmentation faults caused by accessing memory through a pointer that hasn't been properly initialized or was set to NULL intentionally.",
     "kw": ["null pointer", "dereference", "segmentation fault", "check"], "mw": 15},
    {"q": "What is the purpose of the 'sizeof' operator in C?",
     "a": "'sizeof' returns the size in bytes of a variable or data type, useful for dynamic memory allocation, iterating arrays correctly, and writing portable code that doesn't hard-code type sizes.",
     "kw": ["sizeof", "bytes", "memory allocation", "portable"], "mw": 15},
]

# ---------------------------------------------------------------------------
# PYTHON
# ---------------------------------------------------------------------------

PYTHON_CORE = [
    {"q": "What is the difference between a list and a tuple in Python?",
     "a": "A list is mutable and can be changed after creation, while a tuple is immutable, meaning once created its contents can't change, which also makes tuples usable as dictionary keys.",
     "kw": ["mutable", "immutable", "list", "tuple", "dictionary key"], "mw": 15},
    {"q": "What are Python decorators and give an example use case.",
     "a": "A decorator is a function that wraps another function to add behavior without modifying its source code, commonly used for logging, timing, caching, or access control before a function executes.",
     "kw": ["decorator", "wrap", "logging", "caching"], "mw": 15},
    {"q": "What is the difference between a shallow copy and a deep copy in Python?",
     "a": "A shallow copy creates a new object but references to nested objects are shared with the original, while a deep copy recursively copies all nested objects, so changes to nested data in the copy don't affect the original.",
     "kw": ["shallow copy", "deep copy", "nested object", "reference"], "mw": 20},
    {"q": "What are Python's *args and **kwargs used for?",
     "a": "*args allows a function to accept any number of positional arguments as a tuple, while **kwargs allows it to accept any number of keyword arguments as a dictionary, both giving flexibility when the number of inputs isn't fixed.",
     "kw": ["*args", "**kwargs", "positional argument", "keyword argument"], "mw": 20},
    {"q": "What is a generator in Python and how does it differ from a regular function?",
     "a": "A generator is a function that uses 'yield' instead of 'return', producing values lazily one at a time and pausing its state between calls, which is more memory-efficient than returning a full list for large or infinite sequences.",
     "kw": ["generator", "yield", "lazy", "memory-efficient"], "mw": 20},
    {"q": "What is the difference between a list comprehension and a regular for loop?",
     "a": "A list comprehension is a concise, single-line way to build a new list by applying an expression to each item in an iterable, often optionally filtered by a condition, while a regular for loop is more verbose but can handle more complex logic.",
     "kw": ["list comprehension", "for loop", "concise", "iterable"], "mw": 20},
    {"q": "What is the Global Interpreter Lock (GIL) in Python?",
     "a": "The GIL is a mutex in CPython that allows only one thread to execute Python bytecode at a time, which means CPU-bound multithreaded programs don't get true parallelism, though I/O-bound tasks can still benefit from threading.",
     "kw": ["gil", "mutex", "thread", "cpu-bound", "parallelism"], "mw": 20},
    {"q": "What is the difference between '__init__' and '__new__' in a Python class?",
     "a": "'__new__' is responsible for actually creating and returning a new instance of a class, while '__init__' initializes that already-created instance's attributes; '__new__' runs first, followed by '__init__'.",
     "kw": ["__init__", "__new__", "instance", "initialize"], "mw": 20},
    {"q": "What are Python dictionaries and how do they achieve fast lookups?",
     "a": "A dictionary stores key-value pairs and uses a hash table internally, computing a hash of the key to quickly locate the associated value, giving average constant-time lookups, insertions, and deletions.",
     "kw": ["dictionary", "hash table", "key-value", "lookup"], "mw": 15},
    {"q": "What is exception handling in Python and how do try/except/finally/else work?",
     "a": "try contains code that might raise an exception, except catches and handles specific exception types, else runs only if no exception occurred, and finally always runs regardless, typically used for cleanup like closing files.",
     "kw": ["try", "except", "finally", "else", "exception"], "mw": 20},
    {"q": "What is the difference between 'is' and '==' in Python?",
     "a": "'==' checks whether two objects have equal values, while 'is' checks whether two references point to the exact same object in memory, which matters especially when comparing None or checking object identity.",
     "kw": ["is", "==", "identity", "value equality", "memory"], "mw": 15},
    {"q": "What are Python's mutable and immutable data types?",
     "a": "Mutable types like lists, dictionaries, and sets can be changed after creation, while immutable types like integers, strings, and tuples cannot be changed; any 'modification' actually creates a new object.",
     "kw": ["mutable", "immutable", "list", "string", "tuple"], "mw": 15},
    {"q": "What is a Python virtual environment and why is it used?",
     "a": "A virtual environment is an isolated Python environment with its own installed packages, separate from the system-wide Python installation, used to avoid dependency conflicts between different projects.",
     "kw": ["virtual environment", "isolated", "dependency", "package"], "mw": 15},
    {"q": "What is the difference between a module and a package in Python?",
     "a": "A module is a single Python file containing functions, classes, or variables, while a package is a directory containing multiple modules along with an '__init__.py' file, organizing related modules together.",
     "kw": ["module", "package", "__init__.py", "directory"], "mw": 15},
    {"q": "What are Python's lambda functions and when would you use one?",
     "a": "A lambda is a small anonymous function defined in a single expression, typically used for short throwaway functions passed as arguments to functions like map(), filter(), or sorted() where defining a full function would be overkill.",
     "kw": ["lambda", "anonymous function", "map", "filter", "sorted"], "mw": 20},
    {"q": "How does Python manage memory, and what role does reference counting play?",
     "a": "Python primarily uses reference counting, tracking how many references point to each object and deallocating it once that count reaches zero, supplemented by a cyclic garbage collector that detects and cleans up reference cycles.",
     "kw": ["reference counting", "garbage collector", "memory", "cycle"], "mw": 20},
    {"q": "What is duck typing in Python?",
     "a": "Duck typing means an object's suitability is determined by whether it has the needed methods or behavior, rather than its actual type, summarized as 'if it walks like a duck and quacks like a duck, it's a duck.'",
     "kw": ["duck typing", "behavior", "type", "method"], "mw": 15},
    {"q": "What is the difference between deep learning libraries import styles, e.g. 'import pandas as pd' vs 'from pandas import DataFrame'?",
     "a": "'import pandas as pd' imports the whole module under an alias, requiring the pd prefix to access its members, while 'from pandas import DataFrame' imports a specific name directly into the current namespace, letting you use it without a prefix.",
     "kw": ["import", "namespace", "alias", "module"], "mw": 15},
    {"q": "What is a context manager in Python and what does the 'with' statement do?",
     "a": "A context manager defines setup and teardown logic via '__enter__' and '__exit__' methods, and the 'with' statement uses it to guarantee cleanup, such as automatically closing a file, even if an exception occurs inside the block.",
     "kw": ["context manager", "with statement", "__enter__", "__exit__", "cleanup"], "mw": 20},
    {"q": "What is the difference between multiprocessing and multithreading in Python?",
     "a": "Multithreading runs multiple threads within the same process sharing memory, but is limited by the GIL for CPU-bound work, while multiprocessing runs separate processes with their own memory space, achieving true parallelism for CPU-bound tasks at the cost of higher memory overhead.",
     "kw": ["multiprocessing", "multithreading", "gil", "parallelism", "process"], "mw": 20},
]


def _core_to_dicts(core_list, language, track):
    out = []
    for i, item in enumerate(core_list):
        out.append({
            "id": f"{language.lower()}_core_{i+1:03d}",
            "category": f"{language} - Core Concepts",
            "track": track,
            "level": "Fresher",
            "type": "technical",
            "question": item["q"],
            "ideal_answer": item["a"],
            "keywords": item["kw"],
            "min_words": item["mw"],
        })
    return out


# ---------------------------------------------------------------------------
# Templated output-prediction generators (this is what scales volume up)
# ---------------------------------------------------------------------------

def _java_loop_questions(n=40):
    out = []
    random.seed(42)
    pairs = set()
    while len(pairs) < n:
        start = random.randint(0, 5)
        end = random.randint(start + 2, start + 10)
        pairs.add((start, end))
    for i, (start, end) in enumerate(sorted(pairs)):
        values = list(range(start, end))
        out.append({
            "id": f"java_loop_{i+1:03d}",
            "category": "Java - Loops & Output",
            "track": "Java",
            "level": "Fresher",
            "type": "technical",
            "question": f"What does this Java code print?\n\nfor (int i = {start}; i < {end}; i++) {{ System.out.println(i); }}",
            "ideal_answer": f"This loop starts at {start} and prints each integer up to but not including {end}, so it prints {', '.join(map(str, values))}, incrementing i by 1 each time.",
            "keywords": [str(start), str(end), "loop", "increment", "print"],
            "min_words": 10,
        })
    return out


def _java_datatype_questions(n=15):
    scenarios = [
        ("int", "a 4-byte signed integer", "-2,147,483,648 to 2,147,483,647"),
        ("long", "an 8-byte signed integer", "a much larger range than int, used for bigger numbers"),
        ("double", "a 64-bit floating point number", "used for decimal values needing more precision"),
        ("float", "a 32-bit floating point number", "used for decimal values with less precision than double"),
        ("char", "a single 16-bit Unicode character", "holds one character, e.g. 'A'"),
        ("boolean", "a true/false value", "used for conditions and flags"),
        ("byte", "an 8-bit signed integer", "range -128 to 127, used to save memory in large arrays"),
        ("short", "a 16-bit signed integer", "range -32,768 to 32,767, between byte and int in size"),
    ]
    out = []
    for i, (dtype, desc, extra) in enumerate(scenarios[:n]):
        out.append({
            "id": f"java_dtype_{i+1:03d}",
            "category": "Java - Data Types",
            "track": "Java",
            "level": "Fresher",
            "type": "technical",
            "question": f"What is the Java data type '{dtype}' used for, and what is its size/range?",
            "ideal_answer": f"'{dtype}' is {desc}. {extra}.",
            "keywords": [dtype, "size", "range", "data type"],
            "min_words": 10,
        })
    return out


def generate_java_questions(loop_count=40, dtype_count=8):
    return (
        _core_to_dicts(JAVA_CORE, "Java", "Java")
        + _java_loop_questions(loop_count)
        + _java_datatype_questions(dtype_count)
    )


def _c_pointer_arith_questions(n=30):
    out = []
    random.seed(7)
    sizes = set()
    while len(sizes) < n:
        arr_len = random.randint(3, 10)
        idx = random.randint(0, arr_len - 1)
        sizes.add((arr_len, idx))
    for i, (arr_len, idx) in enumerate(sorted(sizes)):
        arr = [x * 10 for x in range(arr_len)]
        out.append({
            "id": f"c_ptr_{i+1:03d}",
            "category": "C - Pointers & Arrays",
            "track": "C",
            "level": "Fresher",
            "type": "technical",
            "question": (
                f"Given `int arr[{arr_len}] = {{{', '.join(map(str, arr))}}}; int *p = arr;` "
                f"what does `*(p + {idx})` evaluate to, and why?"
            ),
            "ideal_answer": (
                f"`*(p + {idx})` evaluates to {arr[idx]} because pointer arithmetic advances the pointer by "
                f"{idx} elements from the start of the array, and dereferencing it accesses the value stored "
                f"at that position, equivalent to arr[{idx}]."
            ),
            "keywords": [str(arr[idx]), "pointer arithmetic", "dereference", "array"],
            "min_words": 10,
        })
    return out


def _c_loop_output_questions(n=25):
    out = []
    random.seed(99)
    combos = set()
    while len(combos) < n:
        start = random.randint(1, 5)
        end = random.randint(start + 2, start + 8)
        combos.add((start, end))
    for i, (start, end) in enumerate(sorted(combos)):
        total = sum(range(start, end))
        out.append({
            "id": f"c_loop_{i+1:03d}",
            "category": "C - Loops & Output",
            "track": "C",
            "level": "Fresher",
            "type": "technical",
            "question": (
                f"What does this C code print?\n\nint sum = 0;\n"
                f"for (int i = {start}; i < {end}; i++) {{ sum += i; }}\n"
                f"printf(\"%d\", sum);"
            ),
            "ideal_answer": (
                f"It prints {total}, because the loop adds every integer from {start} up to but not including "
                f"{end} into sum, giving a total of {total}."
            ),
            "keywords": [str(total), "loop", "sum", "accumulate"],
            "min_words": 10,
        })
    return out


def generate_c_questions(ptr_count=30, loop_count=25):
    return (
        _core_to_dicts(C_CORE, "C", "C")
        + _c_pointer_arith_questions(ptr_count)
        + _c_loop_output_questions(loop_count)
    )


def _python_list_slicing_questions(n=35):
    out = []
    random.seed(21)
    combos = set()
    while len(combos) < n:
        length = random.randint(5, 10)
        start = random.randint(0, length - 2)
        end = random.randint(start + 1, length)
        combos.add((length, start, end))
    for i, (length, start, end) in enumerate(sorted(combos)):
        lst = list(range(length))
        sliced = lst[start:end]
        out.append({
            "id": f"py_slice_{i+1:03d}",
            "category": "Python - Lists & Slicing",
            "track": "Python",
            "level": "Fresher",
            "type": "technical",
            "question": f"Given `lst = {lst}`, what does `lst[{start}:{end}]` return, and why?",
            "ideal_answer": (
                f"`lst[{start}:{end}]` returns {sliced}, because slicing includes the element at index {start} "
                f"up to but not including index {end}."
            ),
            "keywords": [str(sliced), "slice", "index"],
            "min_words": 10,
        })
    return out


def _python_dict_questions(n=20):
    out = []
    random.seed(5)
    keys_pool = ["name", "age", "city", "score", "level", "role", "team", "status"]
    combos = set()
    while len(combos) < n:
        k1, k2 = random.sample(keys_pool, 2)
        v1, v2 = random.randint(1, 100), random.randint(1, 100)
        combos.add((k1, v1, k2, v2))
    for i, (k1, v1, k2, v2) in enumerate(sorted(combos)):
        out.append({
            "id": f"py_dict_{i+1:03d}",
            "category": "Python - Dictionaries",
            "track": "Python",
            "level": "Fresher",
            "type": "technical",
            "question": f"Given `d = {{'{k1}': {v1}, '{k2}': {v2}}}`, what does `d.get('{k1}')` return, and what would `d.get('missing_key', 'default')` return?",
            "ideal_answer": (
                f"`d.get('{k1}')` returns {v1}, the value associated with that key. `d.get('missing_key', 'default')` "
                f"returns 'default' because the key doesn't exist, and get() returns the provided fallback instead "
                f"of raising a KeyError."
            ),
            "keywords": [str(v1), "get", "default", "keyerror"],
            "min_words": 10,
        })
    return out


def generate_python_questions(slice_count=35, dict_count=20):
    return (
        _core_to_dicts(PYTHON_CORE, "Python", "Python")
        + _python_list_slicing_questions(slice_count)
        + _python_dict_questions(dict_count)
    )


def get_fresher_language_pool(language: str):
    language = language.strip().lower()
    if language == "java":
        return generate_java_questions()
    if language == "c":
        return generate_c_questions()
    if language == "python":
        return generate_python_questions()
    return []
