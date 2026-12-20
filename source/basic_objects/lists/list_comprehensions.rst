.. meta::
  :description: Beginner Python TDD tutorial for list comprehensions by Jacob Itegboje (Pumping Python). Learn to create, filter, and transform lists with [x for x in ...] syntax, if conditions, and functions through red-green-refactor with unittest. TestCase.setUp resets instance attributes (self.a_list, self.an_iterable) to prevent shared mutation state. Compares list comprehensions with for loops, list(), extend(), filter(), map(), itertools.filterfalse, and lambdas. Real Python errors: AssertionError "True is not false", "Lists differ: [0, 1, 2, ...] != []", TypeError "takes 0 positional arguments but 1 was given", "list.extend() takes exactly one argument", AttributeError "has no attribute 'a_list'", and TypeError "'bool' object is not callable".
  :keywords: Jacob Itegboje, Pumping Python, python list comprehensions, list comprehension tutorial, python list comp TDD, TDD list comprehensions, python [x for x in], list comprehension beginners, testing list comprehensions, Python basic objects comprehensions, red green refactor list comp, list comprehension vs loop, list comprehension vs filter, list comprehension vs map, unittest setUp method, setUp reset object attributes, itertools filterfalse, lambda function, makePythonTdd, python list comp best practices, list comp unittest generator expression

.. include:: ../../links.rst

.. _list comprehension: https://docs.python.org/3/glossary.html#term-list-comprehension
.. _list comprehensions: https://docs.python.org/3/glossary.html#term-list-comprehension
.. _filter: https://docs.python.org/3/library/functions.html#filter
.. _filter object: filter_
.. _filter built-in function: filter_
.. _filterfalse: https://docs.python.org/3/library/itertools.html#itertools.filterfalse
.. _itertools.filterfalse: filterfalse_
.. _filterfalse method: filterfalse_
.. _map: https://docs.python.org/3/library/functions.html#map
.. _map object: map_
.. _map built-in function: map_
.. _tell the difference between test iterations: https://docs.python.org/3/library/unittest.html#distinguishing-test-iterations-using-subtests
.. _lambda function: https://docs.python.org/3/glossary.html#term-lambda
.. _setUp: https://docs.python.org/3/library/unittest.html#unittest.TestCase.setUp
.. _setUp method: setUp_
.. _generator expressions: https://docs.python.org/3/reference/expressions.html#generator-expressions

#################################################################################
what is a list comprehension?
#################################################################################

----

A `List Comprehension`_ is a simple way to make a :ref:`list<what is a list?>` from an :ref:`iterable<what is an iterable?>` with one line.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :linenos:
  :lines: 1-11

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :lineno-start: 14
  :lines: 14-28

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :lineno-start: 30
  :lines: 30-44

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :lineno-start: 46
  :lines: 46-86

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :lineno-start: 88
  :lines: 88-100

.. literalinclude:: ../../code/tests/test_list_comprehensions.py
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :language: python
  :lineno-start: 102
  :lines: 102-132

*********************************************************************************
questions about list comprehensions
*********************************************************************************

* :ref:`what is a list comprehension?`
* :ref:`what is a for loop?`
* :ref:`how can I make a list with the extend method?<test_making_a_list_w_extend>`
* :ref:`how can I make a list with a list comprehension?<test_making_a_list_w_a_list_comprehension>`
* :ref:`how can I make a list based on a condition?<test_making_a_list_w_conditions>`
* :ref:`how can I use the filter function?<another way to make a list based on a condition>`
* :ref:`how can I transform a list?<test_making_a_list_w_processes>`
* :ref:`how can I use the map function?<another way to process a list>`
* :ref:`how can I transform and filter a list?<test_making_a_list_w_processes_and_conditions>`
* :ref:`how can I make sure object attributes are reset for every test?<how to use the setUp method to reset object attributes for every test>`

----

*********************************************************************************
start the project
*********************************************************************************

* I open a terminal_
* I give ``list_comprehensions`` as the first argument to the :ref:`makePythonTdd program<makePythonTdd with variables>`

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        ./makePythonTdd.sh list_comprehensions

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        .\makePythonTdd.ps1 list_comprehensions

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 10
    :emphasize-text: tests/test_list_comprehensions.py:7

    ======================== FAILURES ==========================
    ______________ Testlist_comprehensions.test_failure _________________

    self = <tests.test_list_comprehensions.Testlist_comprehensions testMethod=test_failure>

        def test_failure(self):
    >       self.assertFalse(True)
    E       AssertionError: True is not false

    tests/test_list_comprehensions.py:7: AssertionError
    ================== short test summary info ==================
    FAILED tests/test_list_comprehensions.py::Testlist_comprehensions::test_failure - AssertionError: True is not false
    ===================== 1 failed in X.YZs =====================

* I open ``tests/test_list_comprehensions.py`` from the ``tests`` folder_
* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 4
    :emphasize-lines: 4

    class Testlist_comprehensions(unittest.TestCase):

        def test_failure(self):
            self.assertTrue(True)


    # Exceptions seen

  the test passes.

* I change ``Testlist_comprehensions`` to ``TestListComprehensions`` to match :ref:`Python convention<conventions>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :linenos:
    :emphasize-lines: 4

    import unittest


    class TestListComprehensions(unittest.TestCase):

        def test_failure(self):

* I open a new terminal_ then `change directory`_ to ``list_comprehensions``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd list_comprehensions

* I add the new files_ and folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'setup project'

----

*********************************************************************************
test_making_a_list_w_a_for_loop
*********************************************************************************

I can make a :ref:`list<what is a list?>` with the :ref:`list constructor<test_making_a_list>` or with square brackets (``[]``). I can also add items to a :ref:`list<what is a list?>` one at a time with the :ref:`append method<test_append_adds_item_to_end_of_a_list>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I change :ref:`test_failure` to :ref:`test_making_a_list_w_a_for_loop` to show what happens when I use the :ref:`append method<test_append_adds_item_to_end_of_a_list>` with more than one item

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 4
  :emphasize-lines: 4-15

  class TestListComprehensions(unittest.TestCase):

      def test_making_a_list_w_a_for_loop(self):
          a_list = []
          a_list.append(0)
          a_list.append(1)
          a_list.append(2)
          a_list.append(3)
          a_list.append(4)
          a_list.append(5)
          a_list.append(6)
          a_list.append(7)
          a_list.append(8)
          a_list.append(9)
          self.assertEqual(a_list, [])


  # Exceptions seen
  # AssertionError

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                             != []

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the expectation to match

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 16
  :emphasize-lines: 3-6

          a_list.append(8)
          a_list.append(9)
          self.assertEqual(
              a_list,
              [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
          )


  # Exceptions seen
  # AssertionError


the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

*********************************************************************************
what is a for loop?
*********************************************************************************

I just called the :ref:`append method<test_append_adds_item_to_end_of_a_list>` 10 times in a row, the only things that changed were the numbers I added to the :ref:`list<what is a list?>`, there is a better way. I can use a `for loop`_.

A `for loop`_ is a way to repeat the same command over an :ref:`iterable<what is an iterable?>` (a collection of items), it is written like this

.. code-block:: python

  for item in collection:
      do something

``do something`` will run as many times as there are items in the collection.

----

* I add a `for loop`_ to :ref:`test_making_a_list_w_a_for_loop`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 3-12, 14-15

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            # a_list.append(0)
            # a_list.append(1)
            # a_list.append(2)
            # a_list.append(3)
            # a_list.append(4)
            # a_list.append(5)
            # a_list.append(6)
            # a_list.append(7)
            # a_list.append(8)
            # a_list.append(9)

            for number in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):
                a_list.append(number)

            self.assertEqual(
                a_list,
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )

  the test is still green.

* I remove the commented lines

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            for number in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):
                a_list.append(number)

            self.assertEqual(
                a_list,
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )


    # Exceptions seen

  - ``for number in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):`` goes over every number in the tuple_
  - ``a_list.append(number)`` adds each number from the tuple_ to ``a_list``

  This `for loop`_ removed 10 lines of code and I can use it for any number of items, the other way gets busy very quickly once I have to add more numbers.

* I add :ref:`the range object` for ``(0, 1, 2, 3, 4, 5, 6, 7, 8, 9)``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 3-4

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            # for number in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9):
            for number in range(10):
                a_list.append(number)

  the test is still green.

* I remove the commented line

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            for number in range(10):
                a_list.append(number)

  ``range(10)`` makes a :ref:`range object<the range object>` that goes from the ``0`` to the given number minus ``1``, in this case it goes from ``0`` to ``9``.

* The `for loop`_ is simpler than calling the :ref:`append method<test_append_adds_item_to_end_of_a_list>` for each item I want to add to a :ref:`list<what is a list?>`, and there is an easier way. I can do the same thing with the :ref:`list constructor<test_making_a_list>` since it takes an :ref:`iterable<what is an iterable?>` as input

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 11
    :emphasize-lines: 5

            self.assertEqual(
                a_list,
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )
            self.assertEqual(list(), a_list)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: []
                               != [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

* I add :ref:`the range object` as input to the :ref:`list constructor<test_making_a_list>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 15
    :emphasize-lines: 1

            self.assertEqual(list(range(0, 10)), a_list)

  the test passes.

* I add a :ref:`variable<what is a variable?>` for ``range(10)``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 3

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            numbers = range(10)

            for number in range(10):

* I use the :ref:`variable<what is a variable?>` for ``range(10)`` and ``range(0, 10)`` since they are the same

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 5, 9

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            numbers = range(10)

            for number in numbers:
                a_list.append(number)

            self.assertEqual(
                a_list,
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )
            self.assertEqual(list(numbers), a_list)


    # Exceptions seen

  the test is still green.

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 17
    :emphasize-lines: 2-5

            self.assertEqual(list(numbers), a_list)
            self.assertEqual(
                src.list_comprehensions.a_for_loop(numbers),
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'src' is not defined

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 24
    :emphasize-lines: 3

    # Exceptions seen
    # AssertionError
    # NameError

* I add an `import statement`_ at the top of the file

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :linenos:
    :emphasize-lines: 1

    import src.list_comprehensions
    import unittest

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.list_comprehensions'
                    has no attribute 'a_for_loop'

* I add :ref:`AttributeError<what causes AttributeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 25
    :emphasize-lines: 4

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError

* I open ``__init__.py`` from the ``list_comprehensions`` folder_ in the ``src`` folder_

* I change the text in ``src/list_comprehensions/__init__.py`` to a :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    def a_for_loop():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: a_for_loop() takes 0 positional arguments
               but 1 was given

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 25
    :emphasize-lines: 5

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # TypeError

* I add a name for the argument in ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :linenos:
    :emphasize-lines: 1

    def a_for_loop(an_iterable):
        return None

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

* I change :ref:`the return statement` to match

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :linenos:
    :emphasize-lines: 2

    def a_for_loop(an_iterable):
        return [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

  the test passes. The problem with this solution is that it will fail when I have a range of numbers that is different. I want a solution that can take any :ref:`iterable<what is an iterable?>` and return the right :ref:`list<what is a list?>`

----

*********************************************************************************
how to use random numbers
*********************************************************************************

I want to add randomness to the test to make sure the :ref:`function<what is a function?>` can handle any :ref:`iterable<what is an iterable?>` I give as input.

I can do that with the `random module`_ from `The Python Standard Library`_ which is used to make fake random numbers.

* I import the `random module`_ to use random numbers in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :linenos:
    :emphasize-lines: 1

    import random
    import src.list_comprehensions
    import unittest

* I change the second value in the parentheses for :ref:`the range object` to a random number

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 8
    :emphasize-lines: 3

        def test_making_a_list_w_a_for_loop(self):
            a_list = []
            numbers = range(random.randint(2, 1000))

            for number in numbers:

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 1, 2, 3, ...]
                               != [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

  - ``random.randint(2, 1000)`` gives me a random integer_ between the first number in parentheses and the second number (both included), in this case the number can be anything from ``2`` to ``1000``
  - this :ref:`range object<the range object>` now goes from ``0`` to anywhere between ``1`` and ``999`` because it goes from ``0`` to the given number minus ``1``, and the given number in this case is a random integer_ that can be anything from ``2`` to ``1000``

* I hit :kbd:`ctrl+s` a few times on the keyboard to run the tests and the values change every time the test runs

* I change the expectation in the first :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 12
    :emphasize-lines: 4

            for number in numbers:
                a_list.append(number)

            self.assertEqual(a_list, list(numbers))
            self.assertEqual(list(numbers), a_list)
            self.assertEqual(
                src.list_comprehensions.a_for_loop(numbers),
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )

  the test passes.

* I remove the second :ref:`assertion<what is an assertion?>` because it is now a repetition

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 15

            self.assertEqual(a_list, list(numbers))
            self.assertEqual(
                src.list_comprehensions.a_for_loop(numbers),
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            )


    # Exceptions seen

* I change the expectation of the second :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 15
    :emphasize-lines: 4

            self.assertEqual(a_list, list(numbers))
            self.assertEqual(
                src.list_comprehensions.a_for_loop(numbers),
                a_list
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
                               != [0, 1, 2, 3, ...]

* I change the :ref:`function<what is a function?>` in ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :linenos:
    :emphasize-lines: 2-5

    def a_for_loop(an_iterable):
        result = []
        for stuff in an_iterable:
            result.append(stuff)
        return result
        return [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

  the test passes.

* I remove the second :ref:`return statement<the return statement>`

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_a_for_loop'

:ref:`I know how to make a list with a for loop<test_making_a_list_w_a_for_loop>`. Why did I use a `for loop`_ when I can use the :ref:`list constructor<test_making_a_list>` to do the same thing with less characters? :ref:`Sometimes one is better than the other<test_making_a_list_w_conditions>`

----

****************************************************************************************
test_making_a_list_w_extend
****************************************************************************************

I can also use the :ref:`extend method<test_extend_adds_items_from_an_iterable_to_end_of_a_list>` to make a :ref:`list<what is a list?>` from an :ref:`iterable<what is an iterable?>`

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a test for making a :ref:`list<what is a list?>` with the :ref:`extend method<test_extend_adds_items_from_an_iterable_to_end_of_a_list>`

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 16
  :emphasize-lines: 6-9

          self.assertEqual(
              src.list_comprehensions.a_for_loop(numbers),
              a_list
          )

      def test_making_a_list_w_extend(self):
          a_list = []
          a_range = range(0, random.randint(2, 1000))
          self.assertIsNone(a_list.extend())


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

.. code-block:: python
  :caption: terminal

  TypeError: list.extend() takes exactly
             one argument (0 given)

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add the :ref:`iterable<what is an iterable?>`

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 24
  :emphasize-lines: 1

          self.assertIsNone(a_list.extend(a_range))

the test is green again because the :ref:`extend method<test_extend_adds_items_from_an_iterable_to_end_of_a_list>` returns :ref:`None<what is None?>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>` to see what changed in the :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 21
    :emphasize-lines: 5

        def test_making_a_list_w_extend(self):
            a_list = []
            a_range = range(0, random.randint(2, 1000))
            self.assertIsNone(a_list.extend(a_range))
            self.assertEqual(a_list, list())


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 1, 2, 3, ...] != []

* I change the expectation

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 24
    :emphasize-lines: 2

            self.assertIsNone(a_list.extend(a_range))
            self.assertEqual(a_list, list(a_range))


    # Exceptions seen

  the test passes. :ref:`extend<test_extend_adds_items_from_an_iterable_to_end_of_a_list>` uses less lines than the `for loop`_ and is not better than the :ref:`list constructor<test_making_a_list>`.

* I made the same :ref:`variables<what is a variable?>` twice, one for the empty :ref:`list<what is a list?>` and one for the :ref:`iterable<what is an iterable?>`, I add :ref:`object attributes<what is an object attribute?>` to remove the repetition

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 3-4

    class TestListComprehensions(unittest.TestCase):

        a_list = []
        an_iterable = range(0, random.randint(2, 1000))

        def test_making_a_list_w_a_for_loop(self):

* I use the new :ref:`object attributes<what is an object attribute?>` in :ref:`test_making_a_list_w_a_for_loop`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 11
    :emphasize-lines: 2-3, 5-8, 10-11, 13-16

        def test_making_a_list_w_a_for_loop(self):
            # a_list = []
            # numbers = range(random.randint(2, 1000))

            # for number in numbers:
            for number in self.an_iterable:
                # a_list.append(number)
                self.a_list.append(number)

            # self.assertEqual(a_list, list(numbers))
            self.assertEqual(self.a_list, list(self.an_iterable))
            self.assertEqual(
                # src.list_comprehensions.a_for_loop(numbers),
                src.list_comprehensions.a_for_loop(self.an_iterable),
                # a_list
                self.a_list
            )

        def test_making_a_list_w_extend(self):

  the test is still green.

* I remove the commented lines from :ref:`test_making_a_list_w_a_for_loop`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 11

        def test_making_a_list_w_a_for_loop(self):
            for number in self.an_iterable:
                self.a_list.append(number)

            self.assertEqual(self.a_list, list(self.an_iterable))
            self.assertEqual(
                src.list_comprehensions.a_for_loop(self.an_iterable),
                self.a_list
            )

        def test_making_a_list_w_extend(self):

* I use the :ref:`object attributes<what is an object attribute?>` in :ref:`test_making_a_list_w_extend`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 21
    :emphasize-lines: 2-7

        def test_making_a_list_w_extend(self):
            # a_list = []
            # a_range = range(0, random.randint(2, 1000))
            # self.assertIsNone(a_list.extend(a_range))
            self.assertIsNone(self.a_list.extend(self.an_iterable))
            # self.assertEqual(a_list, list(a_range))
            self.assertEqual(self.a_list, list(self.an_iterable))


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 1, 2, 3, ... XYZ, 0, 1, 2, 3, ...XYZ] != [0, 1, 2, 3, ...XYZ]

  the values in ``a_list`` are double what the :ref:`assertion<what is an assertion?>` expects. I broke something by using the :ref:`object attributes<what is an object attribute?>`

* I change ``a_list`` back

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 21
    :emphasize-lines: 2, 5, 7

        def test_making_a_list_w_extend(self):
            a_list = []
            # a_range = range(0, random.randint(2, 1000))
            # self.assertIsNone(a_list.extend(a_range))
            self.assertIsNone(a_list.extend(self.an_iterable))
            # self.assertEqual(a_list, list(a_range))
            self.assertEqual(a_list, list(self.an_iterable))


    # Exceptions seen

  the test is green again.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_extend'

----

****************************************************************************************
how to use the setUp method to reset object attributes for every test
****************************************************************************************

The problem is that both tests :ref:`append<test_append_adds_item_to_end_of_a_list>` to ``self.a_list``. I was making an empty :ref:`list<what is a list?>` for each test before.

The :ref:`unittest.TestCase class<test_dir_unittest_testcase>` has a :ref:`method<what is a method?>` I can use to make sure the :ref:`object attributes<what is an object attribute?>` are always reset at the beginning of the test, so that the values are new for each test.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add the `setUp method`_ to the ``TestListComprehensions`` :ref:`object<what is an object?>` and move the :ref:`object attributes<what is an object attribute?>` into it

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 3-5

    class TestListComprehensions(unittest.TestCase):

        def setUp(self):
            a_list = []
            an_iterable = range(0, random.randint(2, 1000))

        def test_making_a_list_w_a_for_loop(self):

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    FAILED ...test_making_a_list_w_a_for_loop -
        AttributeError: 'TestListComprehensions' object
                        has no attribute 'an_iterable'
    FAILED ...test_making_a_list_w_extend -
        AttributeError: 'TestListComprehensions' object
                        has no attribute 'an_iterable'

  because the other :ref:`methods<what is a method?>` can not reach the ``an_iterable`` :ref:`variable<what is a variable?>` from outside the `setUp method`_. I have to make it an :ref:`object attribute<what is an object attribute?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add ``self.`` to ``an_iterable`` in the `setUp method`_ to make it an :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 8
    :emphasize-lines: 3

        def setUp(self):
            a_list = []
            self.an_iterable = range(0, random.randint(2, 1000))

        def test_making_a_list_w_a_for_loop(self):

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'TestListComprehensions' object
                    has no attribute 'a_list'

  because the other :ref:`methods<what is a method?>` can not reach the ``a_list`` :ref:`variable<what is a variable?>` from outside the `setUp method`_. I have to make it an :ref:`object attribute<what is an object attribute?>`.

* I add ``self.`` to ``a_list``  in the `setUp method`_ to make it an :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 8
    :emphasize-lines: 2

        def setUp(self):
            self.a_list = []
            self.an_iterable = range(0, random.randint(2, 1000))

  the test is green again.

  The `unittest.TestCase.setUp method`_ runs before every test, in this case it sets these :ref:`object attributes (variables)<what is an object attribute?>`

  - ``self.a_list`` to an :ref:`empty list<test_making_a_list>`
  - ``self.an_iterable`` to a :ref:`range object<the range object>` that goes from ``0`` to random number between ``1`` and ``999``

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I try to use ``self.a_list`` again in :ref:`test_making_a_list_w_extend`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 22
    :emphasize-lines: 2, 5-6, 8-9

        def test_making_a_list_w_extend(self):
            # a_list = []
            # a_range = range(0, random.randint(2, 1000))
            # self.assertIsNone(a_list.extend(a_range))
            # self.assertIsNone(a_list.extend(self.an_iterable))
            self.assertIsNone(self.a_list.extend(self.an_iterable))
            # self.assertEqual(a_list, list(a_range))
            # self.assertEqual(a_list, list(self.an_iterable))
            self.assertEqual(self.a_list, list(self.an_iterable))


    # Exceptions seen

  the test is still green.

* I remove the commented lines from :ref:`test_making_a_list_w_extend`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 22

        def test_making_a_list_w_extend(self):
            self.assertIsNone(self.a_list.extend(self.an_iterable))
            self.assertEqual(self.a_list, list(self.an_iterable))


    # Exceptions seen

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add setUp method'

:ref:`I know how to make a list with the extend method<test_making_a_list_w_extend>`.

----

****************************************************************************************
test_making_a_list_w_a_list_comprehension
****************************************************************************************

I can use a `list comprehension`_ to make a :ref:`list<what is a list?>` from an :ref:`iterable<what is an iterable?>` with one line.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a failing test

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 24
  :emphasize-lines: 3-7

          self.assertEqual(self.a_list, list(self.an_iterable))

      def test_making_a_list_w_a_list_comprehension(self):
          self.assertEqual(
              list(self.an_iterable),
              []
          )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ: [0, 1, 2, 3, ...] != []

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add a `list comprehension`_ as the expectation

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 26
  :emphasize-lines: 4

      def test_making_a_list_w_a_list_comprehension(self):
          self.assertEqual(
              list(self.an_iterable),
              [item for item in self.an_iterable]
          )


  # Exceptions seen

the test passes.

.. note::

  A `list comprehension`_ is like a `for loop`_ without the :ref:`append<test_append_adds_item_to_end_of_a_list>` line, for example

  .. code-block:: python
    :emphasize-text: for item

    a_list = []
    for item in iterable:
        a_list.append(item)

  is the same as this `list comprehension`_

  .. code-block:: python
    :emphasize-text: for

    a_list = [item for item in iterable]

  ``item`` comes before ``for item`` in the `list comprehension`_

  .. code-block:: python

    a_list = []             vs a_list = [
    for item in iterable:   vs item
        a_list.append(item) vs for item in iterable]

  and it is NOT

  .. code-block:: python
    :emphasize-text: a_list

    a_list = [a_list.append(item) for item in iterable]

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>` for practice

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 27
    :emphasize-lines: 5-8

            self.assertEqual(
                list(self.an_iterable),
                [item for item in self.an_iterable]
            )
            self.assertEqual(
                src.list_comprehensions.a_list_comprehension(self.an_iterable),
                [item for item in self.an_iterable]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.list_comprehensions'
                    has no attribute 'a_list_comprehension'

* I add the :ref:`function<what is a function?>` to ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :linenos:
    :emphasize-lines: 8-9

    def a_for_loop(an_iterable):
        result = []
        for stuff in an_iterable:
            result.append(stuff)
        return result


    def a_list_comprehension(a_collection):
        return [element for element in a_collection]

  the test passes.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_a_list_comprehension'

I made 2 :ref:`functions<what is a function?>` that do the same thing - one uses a `for loop`_ and the other uses a `list comprehension`_

.. code-block:: python

    result = []
    for stuff in an_iterable:
        result.append(stuff)

and

.. code-block:: python

    [element for element in a_collection]

the difference between them is that in the first case I have to

* make a :ref:`list<what is a list?>`
* loop through the :ref:`iterable<what is an iterable?>`
* do the operation I want on every item of the :ref:`iterable<what is an iterable?>`

with the `list comprehension`_, I do all the steps in one line.

So far none of the other ways are better than using the :ref:`list constructor<test_making_a_list>`, yet.

:ref:`I know how to use a list comprehension to make a list<test_making_a_list_w_a_list_comprehension>`

----

****************************************************************************************
test_making_a_list_w_conditions
****************************************************************************************

What if I had to make a :ref:`list<what is a list?>` from an :ref:`iterable<what is an iterable?>` based on a condition?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a failing test to ``tests/test_list_comprehensions.py``

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 31
  :emphasize-lines: 8-12, 14-17

          self.assertEqual(
              src.list_comprehensions.a_list_comprehension(
                  self.an_iterable
              ),
              [item for item in self.an_iterable]
          )

      def test_making_a_list_w_conditions(self):
          even_numbers = []
          for item in self.an_iterable:
              if item % 2 == 0:
                  even_numbers.append(item)

          self.assertEqual(
              even_numbers,
              list(self.an_iterable)
          )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ: [0, 2, 4, 6, 8, ...]
                             != [0, 1, 2, 3, 4, 5, 6, 7, 8...]

the numbers on the left are even numbers from the :ref:`iterable<what is an iterable?>`, and the numbers on the right are every number in the :ref:`iterable<what is an iterable?>`

* ``if item % 2 == 0:`` checks if the number in ``self.an_iterable`` leaves a remainder of ``0`` when it is divided by ``2`` (the rule for even numbers).
* ``%`` is the modulo_ operator, which divides the number on the left by the number on the right and returns a remainder, there is a test for it in :ref:`test_the_modulo_operation`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* How can I make the ``even_numbers`` :ref:`list<what is a list?>` with the :ref:`list constructor<test_making_a_list>` without changing the :ref:`iterable<what is an iterable?>`? Since I can make the :ref:`list<what is a list?>` with a `for loop`_, I can do it with a `list comprehension`_. I change the expectation

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 44
    :emphasize-lines: 3

            self.assertEqual(
                even_numbers,
                [item for item in self.an_iterable]
            )


    # Exceptions seen

  the terminal_ still shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 2, 4, 6, 8, ...]
                               != [0, 1, 2, 3, 4, 5, 6, 7, 8...]

* I add the :ref:`if statement<if statements>` to the `list comprehension`_

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 44
    :emphasize-lines: 3-6

            self.assertEqual(
                even_numbers,
                [
                    item for item in self.an_iterable
                          if item % 2 == 0
                ]
            )


    # Exceptions seen

  the test passes. This is a case where a `list comprehension`_ or a `for loop`_ is better than using the :ref:`list constructor<test_making_a_list>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>` to practice

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 44
    :emphasize-lines: 8-16

            self.assertEqual(
                even_numbers,
                [
                    item for item in self.an_iterable
                          if item % 2 == 0
                ]
            )
            self.assertEqual(
                src.list_comprehensions.get_even_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          if item % 2 == 0
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.list_comprehensions'
                    has no attribute 'get_even_numbers'

* I add a :ref:`function<what is a function?>` to ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 8
    :emphasize-lines: 5-9

    def a_list_comprehension(a_collection):
        return [element for element in a_collection]


    def get_even_numbers(numbers):
        return [
            number for number in numbers
            if number % 2 == 0
        ]

  the test passes.

* I wrote the same :ref:`condition<if statements>` in the test three times. I have to make the same change everywhere I wrote it if I want to change it. Let us say the new :ref:`condition<if statements>` is that the number should be divisible by ``3``. I make the change in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 38
    :emphasize-lines: 4

        def test_making_a_list_w_conditions(self):
            even_numbers = []
            for item in self.an_iterable:
                if item % 3 == 0:
                    even_numbers.append(item)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 3, 6, 9, ...]
                               != [0, 2, 4, 6, ...]

* I change the :ref:`condition<if statements>` in the `list comprehension`_ of the first :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 44
    :emphasize-lines: 5

            self.assertEqual(
                even_numbers,
                [
                    item for item in self.an_iterable
                          if item % 3 == 0
                ]
            )

  the test is green again

* I change the :ref:`condition<if statements>` in the `list comprehension`_ of the second :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 51
    :emphasize-lines: 7

            self.assertEqual(
                src.list_comprehensions.get_even_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          if item % 3 == 0
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 2, 4, 6, ...]
                               != [0, 3, 6, 9, ...]

* I change the :ref:`condition<if statements>` in the ``get_even_numbers`` :ref:`function<what is a function?>` in ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 12
    :emphasize-lines: 4

    def get_even_numbers(numbers):
        return [
            number for number in numbers
                    if number % 3 == 0
        ]

  the test passes.

* I add a :ref:`function<what is a function?>` to remove the repetition, in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :linenos:
    :emphasize-lines: 6-7

    import random
    import src.list_comprehensions
    import unittest


    def condition(number):
        return number % 3 == 0


    class TestListComprehensions(unittest.TestCase):

* I change the :ref:`if statement<if statements>` in :ref:`test_making_a_list_w_conditions` to :ref:`call<how to call a function with input>` the new :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 42
    :emphasize-lines: 4-5

        def test_making_a_list_w_conditions(self):
            even_numbers = []
            for item in self.an_iterable:
                # if item % 3 == 0:
                if condition(item):
                    even_numbers.append(item)

  the test is still green.

* I remove the commented line and use the new :ref:`function<what is a function?>` in the first :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 42
    :emphasize-lines: 11-12

        def test_making_a_list_w_conditions(self):
            even_numbers = []
            for item in self.an_iterable:
                if condition(item):
                    even_numbers.append(item)

            self.assertEqual(
                even_numbers,
                [
                    item for item in self.an_iterable
                          # if item % 3 == 0
                          if condition(item)
                ]
            )

  still green.

* I remove the commented line and use the new :ref:`function<what is a function?>` in the next :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 48
    :emphasize-lines: 14-15

            self.assertEqual(
                even_numbers,
                [
                    item for item in self.an_iterable
                          if condition(item)
                ]
            )
            self.assertEqual(
                src.list_comprehensions.get_even_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          # if item % 3 == 0
                          if condition(item)
                ]
            )

  green.

* I remove the commented line

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 55

            self.assertEqual(
                src.list_comprehensions.get_even_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          if condition(item)
                ]
            )


    # Exceptions seen

  .. note:: ``condition`` is NOT a good name for a :ref:`function<what is a function?>` because it is too general, it does not tell what it does. I use it to show that I think of a `list comprehension`_ as

    .. code-block:: python

      [item for item in iterable if condition]

* I change the :ref:`condition<if statements>` in the new :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 6
    :emphasize-lines: 2

    def condition(number):
        return number % 2 == 0


    class TestListComprehensions(unittest.TestCase):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 3, 6, 9, ...]
                               != [0, 2, 4, 6, ...]

* I change the :ref:`condition<if statements>` in ``get_even_numbers`` in ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 12
    :emphasize-lines: 4

    def get_even_numbers(numbers):
        return [
            number for number in numbers
                    if number % 2 == 0
        ]

  the test passes.

  * The addition of the ``condition`` :ref:`function<what is a function?>` adds extra lines to the test file.
  * It also makes it easier to manage the code because I now only have to make a change in one place in the test when I need.

* I add a new empty :ref:`list<what is a list?>` to test another :ref:`condition<if statements>` in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 42
    :emphasize-lines: 2

        def test_making_a_list_w_conditions(self):
            even_numbers, odd_numbers = [], []
            for item in self.an_iterable:

  ``even_numbers, odd_numbers = [], []`` makes 2 empty :ref:`lists` and names them

* I add an `else clause`_ to the :ref:`if statement<if statements>` in the `for loop`_

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 42
    :emphasize-lines: 6-7

        def test_making_a_list_w_conditions(self):
            even_numbers, odd_numbers = [], []
            for item in self.an_iterable:
                if condition(item):
                    even_numbers.append(item)
                else:
                    odd_numbers.append(item)

            self.assertEqual(
                even_numbers,

* I add an :ref:`assertion<what is an assertion?>` for the new :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 57
    :emphasize-lines: 11-16

            self.assertEqual(
                src.list_comprehensions.get_even_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          if condition(item)
                ]
            )

            self.assertEqual(
                odd_numbers,
                [
                    item for item in self.an_iterable
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [1, 3, 5, 7, ...]
                               != [0, 1, 2, 3, 4, 5, 6, 7, 8, ...]

  the numbers on the left are odd numbers from the :ref:`iterable<what is an iterable?>`, and the numbers on the right are every number in the :ref:`iterable<what is an iterable?>`.

* I add the :ref:`if statement<if statements>` to the :ref:`assertion<what is an assertion?>` and :ref:`negate<test_logical_negation>` the result of a :ref:`call<how to call a function with input>` to the ``condition`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 67
    :emphasize-lines: 5

            self.assertEqual(
                odd_numbers,
                [
                    item for item in self.an_iterable
                          if not condition(item)
                ]
            )


    # Exceptions seen

  the test passes.

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 67
    :emphasize-lines: 8-16

            self.assertEqual(
                odd_numbers,
                [
                    item for item in self.an_iterable
                          if not condition(item)
                ]
            )
            self.assertEqual(
                src.list_comprehensions.get_odd_numbers(
                    self.an_iterable
                ),
                [
                    item for item in self.an_iterable
                          if not condition(item)
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.list_comprehensions'
                    has no attribute 'get_odd_numbers'.
                    Did you mean: 'get_even_numbers'?

* I add the :ref:`function<what is a function?>` to ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 12
    :emphasize-lines: 8-12

    def get_even_numbers(numbers):
        return [
            number for number in numbers
                    if number % 2 == 0
        ]


    def get_odd_numbers(numbers):
        return [
            number for number in numbers
                    if number % 2 != 0
        ]

  the test passes.

* These two conditions are similar

  .. code-block:: python

    if number % 2 == 0
    if number % 2 != 0

  the difference is the equality symbols ``==`` and ``!=``

  I add a :ref:`function<what is a function?>` to remove the repetition

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 8
    :emphasize-lines: 5-6

    def a_list_comprehension(a_collection):
        return [element for element in a_collection]


    def is_even(number):
        return number % 2 == 0


    def get_even_numbers(numbers):

* I call the :ref:`function<what is a function?>` in the ``get_even_numbers`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 16
    :emphasize-lines: 4

    def get_even_numbers(numbers):
        return [
            number for number in numbers
                    if is_even(number)
        ]


    def get_odd_numbers(numbers):

  the test is still green.

* I :ref:`negate<test_logical_negation>` the result of the :ref:`call<how to call a function with input>` to the new :ref:`function<what is a function?>` from the ``get_odd_numbers`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 23
    :emphasize-lines: 4

    def get_odd_numbers(numbers):
        return [
            number for number in numbers
                    if not is_even(number)
        ]

  still green.

----

*********************************************************************************
another way to make a list based on a condition
*********************************************************************************

There is a `Python Built-in Function`_ I can use to do the same thing as this `list comprehension`_, it is called filter_, which is a way to say "make a list based on a condition" or "give me only the things that meet this condition".


* I add a :ref:`call<how to call a function with input>` to the `filter built-in function`_ in the ``get_even_numbers`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 16
    :emphasize-lines: 2

    def get_even_numbers(numbers):
        return filter(is_even, numbers)
        return [
            number for number in numbers
                    if is_even(number)
        ]

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: <filter object at 0xffffab1c23d4>
                 != [0, 2, ...]

  I have to make the `filter object`_ a :ref:`list<what is a list?>`.

* I put it in the :ref:`list constructor<test_making_a_list>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 16
    :emphasize-lines: 2

    def get_even_numbers(numbers):
        return list(filter(is_even, numbers))
        return [
            number for number in numbers
                    if is_even(number)
        ]

  the test passes. Which do you like better: `filter`_ or the `list comprehension`_?

* filter_ takes a :ref:`function<what is a function?>` as input, which means I would have to make one for odd numbers like ``is_even`` because I cannot pass it ``not is_even`` as input

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 24
    :emphasize-lines: 2

    def get_odd_numbers(numbers):
        return list(filter(not is_even, numbers))
        return [
            number for number in numbers
                    if not is_even(number)
        ]

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'bool' object is not callable

* I do not want to write a new :ref:`function<what is a function?>`. I can use a `lambda function`_ which is a :ref:`function<what is a function?>` with no name to make it work

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 24
    :emphasize-lines: 2-7

    def get_odd_numbers(numbers):
        return list(
            filter(
                lambda number: not is_even(number),
                numbers
            )
        )
        return [
            number for number in numbers
                    if not is_even(number)
        ]

  the test passes. This is not sexy.

* another option is to use the `filterfalse method`_ from the `itertools library`_, it is part of `The Python Standard Library`_ and needs an `import statement`_

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 24
    :emphasize-lines: 2-3

    def get_odd_numbers(numbers):
        import itertools
        return list(itertools.filterfalse(is_even, numbers))
        return list(
            filter(
                lambda number: not is_even(number),
                numbers
            )
        )
        return [
            number for number in numbers
                    if not is_even(number)
        ]

  the test is still green. filterfalse_ returns the items from the :ref:`iterable<what is an iterable?>` that do not meet the :ref:`condition<if statements>` of the :ref:`function<what is a function?>`

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_conditions'

Which of the options shown so far do you like? Which is simpler and easier to understand or remember?

* :ref:`for loop<what is a for loop?>`
* `list comprehension`_
* filter_
* `itertools.filterfalse`_
* `lambda function`_

:ref:`I know how to make a list with conditions (filter a list)<test_making_a_list_w_conditions>`.

----

*********************************************************************************
test_making_a_list_w_processes
*********************************************************************************

:ref:`append<test_append_adds_item_to_end_of_a_list>` is not the only operation I can do with a `list comprehension`_.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a failing test to ``tests/test_list_comprehensions.py``

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 74
  :emphasize-lines: 11-14, 16-19

          self.assertEqual(
              src.list_comprehensions.get_odd_numbers(
                  self.an_iterable
              ),
              [
                  item for item in self.an_iterable
                        if not condition(item)
              ]
          )

      def test_making_a_list_w_processes(self):
          square_club = []
          for item in self.an_iterable:
              square_club.append(item*item)

          self.assertEqual(
              square_club,
              [item for item in self.an_iterable]
          )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ: [0, 1, 4, 9, ...]
                             != [0, 1, 2, 3, ...]

the numbers on the left are squares of the numbers on the right.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add the calculation to the `list comprehension`_

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 89
  :emphasize-lines: 3

          self.assertEqual(
              square_club,
              [item*item for item in self.an_iterable]
          )


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 89
    :emphasize-lines: 5-8

            self.assertEqual(
                square_club,
                [item*item for item in self.an_iterable]
            )
            self.assertEqual(
                src.list_comprehensions.square(self.an_iterable),
                [item*item for item in self.an_iterable]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.list_comprehensions'
                    has no attribute 'square'

* I add the :ref:`function<what is a function?>` to ``src/list_comprehensions/__init__.py``

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 33
    :emphasize-lines: 7-8

        return [
            number for number in numbers
                    if not is_even(number)
        ]


    def square(numbers):
        return [number**2 for number in numbers]

  the test passes.

  ``x**y`` is how to write ``x`` raised to the power of ``y``

  .. math::

    x ^ y

----

*********************************************************************************
another way to process a list
*********************************************************************************

There is a `Python Built-in Function`_ that I can use to process a :ref:`list<what is a list?>`, just like filter_, this one is called map_

* I add a :ref:`call<how to call a function with input>` to the `map built-in function`_ in the ``square`` :ref:`function<what is a function?>` with a `lambda function`_

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 39
    :emphasize-lines: 2

    def square(numbers):
        return map(lambda number: number**2, numbers)
        return [number**2 for number in numbers]

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: <map object at 0xffffa1b234c5>
                 != [0, 1, 4, 9, ...]

  I have to change the `map object`_ to a :ref:`list<what is a list?>`.

* I add the :ref:`list constructor<test_making_a_list>` to the ``square`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/src/list_comprehensions/__init__.py
    :lineno-start: 39
    :emphasize-lines: 2

    def square(numbers):
        return list(map(lambda number: number**2, numbers))
        return [number**2 for number in numbers]

  the test passes. map_ takes in a :ref:`function<what is a function?>` as input. I still like the `list comprehension`_ better, it is simpler and easier to read

* I add a :ref:`function<what is a function?>` for the calculation I just did three times in ``tests/test_list_comprehensions.py``

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 3
    :emphasize-lines: 4-5

    import unittest


    def process(number):
        return number ** 2


    def condition(number):

* I call the new :ref:`function<what is a function?>` in the `for loop`_ in :ref:`test_making_a_list_w_processes`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 88
    :emphasize-lines: 4-5

        def test_making_a_list_w_processes(self):
            square_club = []
            for item in self.an_iterable:
                # square_club.append(item*item)
                square_club.append(process(item))

            self.assertEqual(
                square_club,
                [item*item for item in self.an_iterable]
            )

  the test is still green.

* I remove the commented line then :ref:`call<how to call a function with input>` the new :ref:`function<what is a function?>` in the first :ref:`assertion<what is an assertion?>` of :ref:`test_making_a_list_w_processes`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 88
    :emphasize-lines: 8-9

        def test_making_a_list_w_processes(self):
            square_club = []
            for item in self.an_iterable:
                square_club.append(process(item))

            self.assertEqual(
                square_club,
                # [item*item for item in self.an_iterable]
                [process(item) for item in self.an_iterable]
            )

  still green.

* I remove the commented line then :ref:`call<how to call a function with input>` the new :ref:`function<what is a function?>` in the second :ref:`assertion<what is an assertion?>` of :ref:`test_making_a_list_w_processes`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 93
    :emphasize-lines: 7-8

            self.assertEqual(
                square_club,
                [process(item) for item in self.an_iterable]
            )
            self.assertEqual(
                src.list_comprehensions.square(self.an_iterable),
                # [item*item for item in self.an_iterable]
                [process(item) for item in self.an_iterable]
            )


    # Exceptions seen

  green.

* I remove the commented line

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 97

            self.assertEqual(
                src.list_comprehensions.square(self.an_iterable),
                [process(item) for item in self.an_iterable]
            )


    # Exceptions seen

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_processes'

  .. note:: ``process`` is NOT a good name for a :ref:`function<what is a function?>` because it is general, it does not tell what it does. I use it to show that I think of a `list comprehension`_ as

    .. code-block:: python

      [process(item) for item in iterable]

:ref:`I know how to process (transform) a list with list comprehensions<test_making_a_list_w_processes>`.

----

*********************************************************************************
test_making_a_list_w_processes_and_conditions
*********************************************************************************

I can use both :ref:`processes<test_making_a_list_w_processes>` and :ref:`conditions<test_making_a_list_w_conditions>` in a `list comprehension`_

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a failing test

.. code-block:: python
  :caption: list_comprehensions/tests/test_list_comprehensions.py
  :lineno-start: 97
  :emphasize-lines: 6-12, 14-17

          self.assertEqual(
              src.list_comprehensions.square(self.an_iterable),
              [process(item) for item in self.an_iterable]
          )

      def test_making_a_list_w_processes_and_conditions(self):
          even_squares, odd_squares = [], []
          for item in self.an_iterable:
              if condition(item):
                  even_squares.append(process(item))
              else:
                  odd_squares.append(process(item))

          self.assertEqual(
              even_squares,
              [item for item in self.an_iterable]
          )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ: [0, 4, 16, ...]
                             != [0, 1, 2, 3, 4, ...]

the numbers on the left are the squares of the even numbers on the right.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to the ``condition`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 110
    :emphasize-lines: 3

            self.assertEqual(
                even_squares,
                [item for item in self.an_iterable if condition(item)]
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [0, 4, 16, 36, ...]
    != [0, 2, 4, 6, ...]

  the numbers on the left are squares of the numbers on the right

* I add a :ref:`call<how to call a function with input>` to the ``process`` :ref:`function<what is a function?>`, in :ref:`test_making_a_list_w_processes_and_conditions`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 110
    :emphasize-lines: 3-7

            self.assertEqual(
                even_squares,
                [
                    process(item)
                    for item in self.an_iterable
                    if condition(item)
                ]
            )


    # Exceptions seen

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 110
    :emphasize-lines: 9-14

            self.assertEqual(
                even_squares,
                [
                    process(item)
                    for item in self.an_iterable
                    if condition(item)
                ]
            )
            self.assertEqual(
                odd_squares,
                [
                    item for item in self.an_iterable
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [1, 9, 25, 49, ...]
                               != [0, 1, 2, 3, 4, 5, 6, 7, ...]

  the numbers on the left are the squares of the odd numbers from the right.

* I add a :ref:`call<how to call a function with input>` to the ``condition`` :ref:`function<what is a function?>` and :ref:`negate<test_logical_negation>` the result

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 118
    :emphasize-lines: 5

            self.assertEqual(
                odd_squares,
                [
                    item for item in self.an_iterable
                          if not condition(item)
                ]
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: Lists differ: [1, 9, 25, 49, ...]
                               != [1, 3, 5, 7, ...]

  the numbers on the left are squares of the numbers on the right.

* I add a :ref:`call<how to call a function with input>` to the ``process`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: list_comprehensions/tests/test_list_comprehensions.py
    :lineno-start: 118
    :emphasize-lines: 4-6

            self.assertEqual(
                odd_squares,
                [
                    process(item)
                    for item in self.an_iterable
                    if not condition(item)
                ]
            )


    # Exceptions seen

  the test passes.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_a_list_w_processes_and_conditions'

:ref:`I know how to use list comprehensions to make a list based on conditions (filter) with processes (transform)<test_making_a_list_w_processes_and_conditions>`.

I can use :ref:`functions<what is a function?>` and :ref:`conditions<test_making_a_list_w_conditions>` with `list comprehensions`_ to make a :ref:`list<what is a list?>` with one line. I think of it as

.. code-block:: python

  [
      process(item)
      for item in iterable
      if condition/not condition
  ]

----

*********************************************************************************
dict comprehensions
*********************************************************************************

I can also do this with :ref:`dictionaries<what is a dictionary?>`, they are called dict comprehensions and the syntax is

.. code-block:: python

  {
      a_process(key): another_process(value)
      for key/value in iterable
      if condition/not condition
  }

----

*********************************************************************************
generator expressions
*********************************************************************************

There are also `generator expressions`_, they are the same syntax as `list comprehensions`_ but with parentheses (``()``)  instead of brackets (``[]``)

.. code-block:: python

  (
      process(item)
      for item in iterable
      if condition/not condition
  )

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_list_comprehensions.py`` and ``src/list_comprehensions/__init__.py``
* I click in the terminal_, then use :kbd:`q` on the keyboard to leave the tests
* I `change directory`_ to the parent of ``list_comprehensions``

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    cd ..

----

*********************************************************************************
review
*********************************************************************************

I ran tests to show I can make a :ref:`list<what is a list?>` from an :ref:`iterable<what is an iterable?>` with

* :ref:`the list constructor (list())<test_making_a_list>`
* :ref:`a for loop<test_making_a_list_w_a_for_loop>`
* :ref:`the extend method<test_making_a_list_w_extend>`
* :ref:`list comprehensions<test_making_a_list_w_a_list_comprehension>` where I can

  - :ref:`filter the list based on a condition<test_making_a_list_w_conditions>`
  - :ref:`transform the list with a process<test_making_a_list_w_processes>`
  - :ref:`transform and filter the list<test_making_a_list_w_processes_and_conditions>`

----

:ref:`How many questions can you answer after going through this chapter?<questions about list comprehensions>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<data structures: list comprehensions: tests and solutions>`

----

*************************************************************************************
what is next?
*************************************************************************************

* :ref:`I know how to make a Python Test Driven Development environment manually<how to make a Python Test Driven Development environment manually>`.
* :ref:`I know what a Python module is<what is a module?>`.
* :ref:`I know how to run tests automatically<how to run tests automatically>`.
* :ref:`I know what an assertion is<what is an assertion?>`.
* :ref:`I know how to make functions<what is a function?>`.
* :ref:`I know how to make a person with strings<how to make a person with strings>`.
* :ref:`I know how to make functions that take input<functions that take input>`.
* :ref:`I know what causes TypeError<what causes TypeError?>`.
* :ref:`I know how to place values in strings<telephone>`.
* :ref:`I know how to make a person say hello with f-strings<how to make a person with f-strings>`.
* :ref:`I know how to separate tests from solutions<separate and equal>`.
* :ref:`I know what causes AttributeError<what causes AttributeError?>`.
* :ref:`I know how to make a person with class<how to make a person with class>`.
* :ref:`I know that everything in Python is an object<what is an object?>`.
* :ref:`I know how to use the unittest library<another way to write tests>`.
* :ref:`I know how to use the datetime library<test person with datetime>`.
* :ref:`I know what None is<what is None?>`.
* :ref:`I know how to make a person with conditions<how to make a person with conditions>`.
* :ref:`I know how Python groups objects into False or True<what are booleans?>`.
* :ref:`I know how to make a Python Test Driven Development environment automatically<how to make a Python Test Driven Development environment automatically>`.
* :ref:`I know how to write programs that make decisions<truth table>`.
* :ref:`I know how to make a Python Test Driven Development environment automatically with variables<how to make a Python Test Driven Development environment automatically with variables>`.
* :ref:`I know how to make a person with Exceptions<how to make a person with Exceptions>`.
* :ref:`I know how to test that an Exception is raised<how to test that an Exception is raised>`.
* :ref:`I know how to use Exception handlers in programs<how to handle Exceptions in programs>`.
* :ref:`I know how to make a person with loops<how to make a person with loops>`.
* :ref:`I know how to use lists<what is a list?>`.
* :ref:`I know how to use list comprehensions<what is a list comprehension?>`.

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../../exceptions/AssertionError/AssertionError_w_generators
  ../../truth_table/projects/atm/atm_w_generators
  ../../truth_table/projects/car/car_w_generators
  ../../truth_table/projects/elevator/elevator_w_generators
  ../../functions/functions_w_generators
  ../../truth_table/projects/microwave/microwave_w_generators
  ../../how_to/make_person/make_person_w_generators
  ../../truth_table/projects/traffic_light/traffic_light_w_generators
  ../../truth_table/binary_operations/binary_operations_w_generators

:ref:`Would you like to test AssertionError with generators?<test AssertionError with generators>`

-----

*********************************************************************************
rate pumping python
*********************************************************************************

If this has been a 7 star experience for you, please `CLICK HERE to leave a 5 star review of pumping python`_. It helps other people get into the book too.

----

.. raw:: html

  <!-- TrustBox widget - Review Collector -->
  <div class="trustpilot-widget" data-locale="en-US" data-template-id="56278e9abfbbba0bdcd568bc" data-businessunit-id="69141d0f0902d6a2a1b2436b" data-style-height="52px" data-style-width="100%" data-token="5db17dde-bcdc-460f-81f3-d8ab689b6e4d">
    <a href="https://www.trustpilot.com/review/pumpingpython.com" target="_blank" rel="noopener">CLICK HERE to leave a 5 star review of pumping python, if this has been a 7 star experience for you</a>
  </div>
  <!-- End TrustBox widget -->
