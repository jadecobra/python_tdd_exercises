.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): how to make a person with f-strings. Use f-strings + one person function (instead of one function per person) that takes first_name, last_name, sex, year_of_birth and returns 'name, surname, X, YYYY'. Add say_hello using f-strings for 'Hello, my name is ... and I am N.'. Start in the person project; uv run pytest-watcher . --now. Progressively introduce f-strings in the return, required args then keyword arguments, extract assert_person_factory_works and assert_say_hello_works, move person and say_hello to src/person/__init__.py (AttributeError: module 'src.person' has no attribute 'person'), rewrite src/person/__init__.py from scratch (None, TypeError, identity return), use local variables in tests to remove repetition, remove commented lines. Ends with 4 tests calling src.person.person + src.person.say_hello + # Exceptions seen (AssertionError, NameError, TypeError, AttributeError). Shows why even with f-strings the 4 tests are repetitive. What is next: how to make a person with class (class). Code: person/tests/test_person.py (source/code/person/tests/test_person_w_fstrings.py) and person/src/person/__init__.py (source/code/person/src/person_w_fstrings.py).
  :keywords: Jacob Itegboje, Pumping Python, how to make a person with f-strings, python f-strings, f-string person function, one function instead of one per person, src.person, import src.person, AttributeError module 'src.person' has no attribute 'person', TypeError missing required positional argument, TypeError unexpected keyword argument, uv run pytest-watcher, red green refactor f-strings, variables remove repetition in tests, first_name last_name sex year_of_birth, say_hello f-string age 2027-year_of_birth, assert_person_factory_works, assert_say_hello_works, remove the commented lines, test_joe test_jane test_john test_mary, person factory with f-strings, separate tests and solution, what is next how to make a person with class

.. include:: ../../links.rst

#################################################################################
how to make a person with f-strings
#################################################################################

----

Since I can pass :ref:`objects<what is an object?>` to a string_ with :ref:`f-strings<what is string interpolation?>`, I can write one :ref:`function<what is a function?>` that makes a person instead of one :ref:`function<what is a function?>` for each person.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :linenos:
  :lines: 1-18

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 21
  :lines: 21-35

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 38
  :lines: 38-55

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 58
  :lines: 58-75

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 78
  :lines: 78-95

.. literalinclude:: ../../code/person/tests/test_person_w_fstrings.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 98
  :lines: 98-

*********************************************************************************
questions about making a person with f-strings
*********************************************************************************

* :ref:`how can I make one function that returns an f-string for any person?<extract person function>`
* :ref:`how can I move repetition in tests into a helper function?<extract assert_person_factory_works function>`
* :ref:`how can I separate tests and solutions into different files?<separate and equal person>`

-----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd person

  the terminal_ shows I am in the ``person`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/person

* I open ``test_person.py`` from the ``tests`` folder_

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ shows the tests from before are passing.

----

*********************************************************************************
extract person function
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add an :ref:`assertion<what is an assertion?>` to :ref:`test_joe` in ``tests/test_person.py``

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 17
  :emphasize-lines: 4-6

    def test_joe():
        assert joe() == 'joe, blow, M, 1996'

        reality = person()
        my_expectation = 'joe, blow, M, 1996'
        assert reality == my_expectation


    def test_jane():

the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

.. code-block:: python
  :caption: terminal

  NameError: name 'person' is not defined

because I have not defined ``person`` in ``tests/test_person.py``, yet.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add a :ref:`function definition<how to make a function that takes input>` for it

.. code-block:: python
  :caption: person/tests/test_person.py
  :linenos:
  :emphasize-lines: 1-2

  def person():
      return 'joe, blow, M, 1996'


  def joe():

the test passes.

.. code-block:: shell

  person() -> 'joe, blow, M, 1996'
  └── def person():
      └── return 'joe, blow, M, 1996'

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` with a :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 21
    :emphasize-lines: 12-14

    def test_joe():
        assert joe() == 'joe, blow, M, 1996'

        reality = person()
        my_expectation = 'joe, blow, M, 1996'
        assert reality == my_expectation


    def test_jane():
        assert jane() == 'jane, doe, F, 1991'

        reality = person()
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'joe, blow, M, 1996'
                        == 'jane, doe, F, 1991'

  because the :ref:`person function<extract person function>` always returns ``joe, blow, M, 1996`` when it is called. I want it to return a string_ based on the input it gets so I can use it to make more than one person.

* I make the :ref:`person function<extract person function>` take input for the first name

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 1-2

    # def person():
    def person(first_name):
        return 'joe, blow, M, 1996'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() missing
              1 required positional argument:
              'first_name'

  because

  - I called the :ref:`person function<extract person function>` with zero inputs.
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``person`` has one required argument (``first_name``).
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* I add ``'jane'`` to the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 30
    :emphasize-lines: 4-5

    def test_jane():
        assert jane() == 'jane, doe, F, 1991'

        # reality = person()
        reality = person('jane')
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'joe, blow, M, 1996'
                      == 'jane, doe, F, 1991'

* I change :ref:`the return statement` of the :ref:`person function<extract person function>` to an :ref:`f-string<what is string interpolation?>` to use ``first_name`` in the output

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 3-4

    # def person():
    def person(first_name):
        # return 'joe, blow, M, 1996'
        return f'{first_name}, blow, M, 1996'


    def joe():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'jane, blow, M, 1996'
                      == 'jane, doe, F, 1991'

  the first names match. Progress!

* I add ``last_name`` to :ref:`the return statement`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 4-8

    # def person():
    def person(first_name):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            ' M, 1996'
        )


    def joe():

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'last_name' is not defined

* I add the name to the parentheses to define it in the :ref:`person function<extract person function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 2-3

    # def person():
    # def person(first_name):
    def person(first_name, last_name):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            ' M, 1996'
        )


    def joe():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() missing
              1 required positional argument:
              'last_name'

  because

  - I called the :ref:`person function<extract person function>` with one input (``'jane'``).
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``person`` has two required arguments (``first_name`` and ``last_name``).
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* I add ``'doe'`` to the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 36
    :emphasize-lines: 5-6

    def test_jane():
        assert jane() == 'jane, doe, F, 1991'

        # reality = person()
        # reality = person('jane')
        reality = person('jane', 'doe')
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'jane, doe, M, 1996'
                        == 'jane, doe, F, 1991'

  the first and last names match. More progress.

* I change the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` to use :ref:`keyword arguments<test_keyword_arguments>`, then add a value for ``sex`` (since I have more than two arguments) in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 36
    :emphasize-lines: 6-11

    def test_jane():
        assert jane() == 'jane, doe, F, 1991'

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            first_name='jane',
            last_name='doe',
            sex='F',
        )
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() got an unexpected
               keyword argument 'sex'

  because

  - I called the :ref:`person function<extract person function>` with three :ref:`keyword arguments<test_keyword_arguments>` (``first_name``, ``last_name`` and ``sex``).
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``person`` has two required arguments (``first_name`` and ``last_name``).
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* I add ``sex`` in the parentheses of the ``person`` :ref:`function definition<how to make a function that takes input>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 3-4

    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    def person(first_name, last_name, sex):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            ' M, 1996'
        )


    def joe():

  the terminal_ still shows :ref:`AssertionError<what causes AssertionError?>`.

* I add ``sex`` to the :ref:`f-string<what is string interpolation?>` in the :ref:`person function<extract person function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 9-10

    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    def person(first_name, last_name, sex):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            # ' M, 1996'
            f' {sex}, 1996'
        )


    def joe():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'jane, doe, F, 1996'
                        == 'jane, doe, F, 1991'

  the first name, last name and sex match. Yes!

* I add ``year_of_birth`` to :ref:`the return statement`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 10-11

    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    def person(first_name, last_name, sex):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            # ' M, 1996'
            # f' {sex}, 1996'
            f' {sex}, {year_of_birth}'
        )


    def joe():

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'year_of_birth' is not defined

* I add ``year_of_birth`` to the parentheses to define it in the :ref:`person function<extract person function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 4-8

    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # return 'joe, blow, M, 1996'
        # return f'{first_name}, blow, M, 1996'
        return (
            f'{first_name}, {last_name},'
            # ' M, 1996'
            # f' {sex}, 1996'
            f' {sex}, {year_of_birth}'
        )


    def joe():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() missing
               1 required positional argument:
               'year_of_birth'

  because

  - I called the :ref:`person function<extract person function>` with three :ref:`keyword arguments<test_keyword_arguments>` (``first_name``, ``last_name`` and ``sex``).
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``person`` now has four required arguments (``first_name``, ``last_name``, ``sex`` and ``year_of_birth``).
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* I add ``year_of_birth=1991`` to the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 43
    :emphasize-lines: 11

    def test_jane():
        assert jane() == 'jane, doe, F, 1991'

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            first_name='jane',
            last_name='doe',
            sex='F',
            year_of_birth=1991,
        )
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() missing
               4 required positional arguments:
               'first_name', 'last_name', 'sex',
               and 'year_of_birth'

  because

  - I called the :ref:`person function<extract person function>` from :ref:`test_joe` with zero arguments.
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``person`` has four required arguments (``first_name``, ``last_name``, ``sex`` and ``year_of_birth``).
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* Since there are more than two arguments, I add :ref:`keyword arguments<test_keyword_arguments>` to the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 35
    :emphasize-lines: 4-10

    def test_joe():
        assert joe() == 'joe, blow, M, 1996'

        # reality = person()
        reality = person(
            first_name='joe',
            last_name='blow',
            sex='M',
            year_of_birth=1996,
        )
        my_expectation = 'joe, blow, M, 1996'
        assert reality == my_expectation


    def test_jane():

  the test passes. I have one :ref:`function<what is a function?>` that I can use to make any number of people.

  .. code-block:: shell

    person(
        first_name='joe', last_name='blow',
        sex='M', year_of_birth=1996,
    ) -> 'joe, blow, M, 1996'
    └── def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        ├── first_name    = 'joe'
        ├── last_name     = 'blow'
        ├── sex           = 'M'
        ├── year_of_birth = 1996
        └── return (
                f'{first_name}, {last_name},'
                f' {sex}, {year_of_birth}'
            )
            return 'joe, blow, M, 1996'

  .. code-block:: shell

    person(
        first_name='jane', last_name='doe',
        sex='F', year_of_birth=1991,
    ) -> 'jane, doe, F, 1991'
    └── def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        ├── first_name    = 'jane'
        ├── last_name     = 'doe'
        ├── sex           = 'F'
        ├── year_of_birth = 1991
        └── return (
                f'{first_name}, {last_name},'
                f' {sex}, {year_of_birth}'
            )
            return 'jane, doe, F, 1991'

----

* I remove the commented lines from the :ref:`person function<extract person function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:

    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )


    def joe():

* I comment out the :ref:`call<how to call a function with input>` to ``joe`` in :ref:`test_joe` because I no longer need it since the :ref:`person function<extract person function>` does the same thing

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 2

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'

        # reality = person()

* I add a :ref:`variable<what is a variable?>` for ``'joe'`` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 3

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'joe'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 7-8, 13-16

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'

        # reality = person()
        reality = person(
            # first_name='joe',
            first_name=first_name,
            last_name='blow',
            sex='M',
            year_of_birth=1996,
        )
        # my_expectation = 'joe, blow, M, 1996'
        my_expectation = (
            f'{first_name}, blow, M, 1996'
        )
        assert reality == my_expectation


    def test_jane():

  the test is still green.

* I add a :ref:`variable<what is a variable?>` for ``'blow'`` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 4

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'blow'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 10-11, 17-19

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'

        # reality = person()
        reality = person(
            # first_name='joe',
            first_name=first_name,
            # last_name='blow',
            last_name=last_name,
            sex='M',
            year_of_birth=1996,
        )
        # my_expectation = 'joe, blow, M, 1996'
        my_expectation = (
            # f'{first_name}, blow, M, 1996'
            f'{first_name}, {last_name},'
            ' M, 1996'
        )
        assert reality == my_expectation


    def test_jane():

  still green.

* I add a :ref:`variable<what is a variable?>` for ``'M'`` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 5

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'M'`` from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 13-14, 21-22

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'

        # reality = person()
        reality = person(
            # first_name='joe',
            first_name=first_name,
            # last_name='blow',
            last_name=last_name,
            # sex='M',
            sex=sex,
            year_of_birth=1996,
        )
        # my_expectation = 'joe, blow, M, 1996'
        my_expectation = (
            # f'{first_name}, blow, M, 1996'
            f'{first_name}, {last_name},'
            # ' M, 1996'
            f' {sex}, 1996'
        )
        assert reality == my_expectation


    def test_jane():

  green.

* I add a :ref:`variable<what is a variable?>` for ``1996`` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 6

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``1996`` from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 16-17, 24-25

    def test_joe():
        # assert joe() == 'joe, blow, M, 1996'
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        # reality = person()
        reality = person(
            # first_name='joe',
            first_name=first_name,
            # last_name='blow',
            last_name=last_name,
            # sex='M',
            sex=sex,
            # year_of_birth=1996,
            year_of_birth=year_of_birth,
        )
        # my_expectation = 'joe, blow, M, 1996'
        my_expectation = (
            # f'{first_name}, blow, M, 1996'
            f'{first_name}, {last_name},'
            # ' M, 1996'
            # f' {sex}, 1996'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_jane():

  still green.

* I remove the commented lines from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_jane():

----

* I comment out the :ref:`call<how to call a function with input>` to ``jane`` in :ref:`test_jane` because I no longer need it since the :ref:`person function<extract person function>` does the same thing

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 2

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'

        # reality = person()

* I add a :ref:`variable<what is a variable?>` for ``'jane'`` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 3

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'jane'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 9-10, 15-19

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            # first_name='jane',
            first_name=first_name,
            last_name='doe',
            sex='F',
            year_of_birth=1991,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = (
            f'{first_name}, doe,'
            ' F, 1991'
        )
        assert reality == my_expectation


    def test_john():

  the test is still green.

* I add a :ref:`variable<what is a variable?>` for ``'doe'`` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 4

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'doe'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 12-13, 19-20

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            # first_name='jane',
            first_name=first_name,
            # last_name='doe',
            last_name=last_name,
            sex='F',
            year_of_birth=1991,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = (
            # f'{first_name}, doe,'
            f'{first_name}, {last_name},'
            ' F, 1991'
        )
        assert reality == my_expectation


    def test_john():

  still green.

* I add a :ref:`variable<what is a variable?>` for ``'F'`` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 5

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'F'`` from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 15-16, 23-24

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            # first_name='jane',
            first_name=first_name,
            # last_name='doe',
            last_name=last_name,
            # sex='F',
            sex=sex,
            year_of_birth=1991,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = (
            # f'{first_name}, doe,'
            f'{first_name}, {last_name},'
            # ' F, 1991'
            f' {sex}, 1991'
        )
        assert reality == my_expectation


    def test_john():

  green.

* I add a :ref:`variable<what is a variable?>` for ``1991`` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 6

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        # reality = person()

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``1991``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46
    :emphasize-lines: 18-19, 26-27

    def test_jane():
        # assert jane() == 'jane, doe, F, 1991'
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        # reality = person()
        # reality = person('jane')
        # reality = person('jane', 'doe')
        reality = person(
            # first_name='jane',
            first_name=first_name,
            # last_name='doe',
            last_name=last_name,
            # sex='F',
            sex=sex,
            # year_of_birth=1991,
            year_of_birth=year_of_birth,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = (
            # f'{first_name}, doe,'
            f'{first_name}, {last_name},'
            # ' F, 1991'
            # f' {sex}, 1991'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_john():

  still green.

* I remove the commented lines from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 46

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_john():

----

* I change the :ref:`call<how to call a function with input>` in :ref:`test_john` to a :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 2-10

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        reality = person(
            first_name='john',
            last_name='smith',
            sex='M',
            year_of_birth=1580,
        )
        my_expectation = 'jane, doe, F, 1991'
        assert reality == my_expectation


    def test_mary():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

      AssertionError: assert 'john, smith, M, 1580'
                          == 'jane, doe, F, 1991'

* I change ``my_expectation`` to match ``reality``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 9-10

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        reality = person(
            first_name='john',
            last_name='smith',
            sex='M',
            year_of_birth=1580,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = 'john, smith, M, 1580'
        assert reality == my_expectation


    def test_mary():

  the test passes.

  .. code-block:: shell

    person(
        first_name='john', last_name='smith',
        sex='M', year_of_birth=1580,
    ) -> 'john, smith, M, 1580'
    └── def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        ├── first_name    = 'john'
        ├── last_name     = 'smith'
        ├── sex           = 'M'
        ├── year_of_birth = 1580
        └── return (
                f'{first_name}, {last_name},'
                f' {sex}, {year_of_birth}'
            )
            return 'john, smith, M, 1580'

* I add a :ref:`variable<what is a variable?>` for ``'john'`` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 3

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'

        reality = person(
            first_name='john',
            last_name='smith',
            sex='M',
            year_of_birth=1580,
        )
        # my_expectation = 'jane, doe, F, 1991'
        my_expectation = 'john, smith, M, 1580'
        assert reality == my_expectation


    def test_mary():

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'john'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 6-7, 13-17

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'

        reality = person(
            # first_name='john',
            first_name=first_name,
            last_name='smith',
            sex='M',
            year_of_birth=1580,
        )
        # my_expectation = 'jane, doe, F, 1991'
        # my_expectation = 'john, smith, M, 1580'
        my_expectation = (
            f'{first_name}, smith,'
            ' M, 1580'
        )
        assert reality == my_expectation


    def test_mary():

  the test is still green.

* I add a :ref:`variable<what is a variable?>` for ``'smith'`` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 4

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'smith'``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 9-10, 17-18

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'

        reality = person(
            # first_name='john',
            first_name=first_name,
            # last_name='smith',
            last_name=last_name,
            sex='M',
            year_of_birth=1580,
        )
        # my_expectation = 'jane, doe, F, 1991'
        # my_expectation = 'john, smith, M, 1580'
        my_expectation = (
            # f'{first_name}, smith,'
            f'{first_name}, {last_name},'
            ' M, 1580'
        )
        assert reality == my_expectation


    def test_mary():

  still green.

* I add a :ref:`variable<what is a variable?>` for ``'M'`` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 5

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'M'`` from :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 12-13, 21-22

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'

        reality = person(
            # first_name='john',
            first_name=first_name,
            # last_name='smith',
            last_name=last_name,
            # sex='M',
            sex=sex,
            year_of_birth=1580,
        )
        # my_expectation = 'jane, doe, F, 1991'
        # my_expectation = 'john, smith, M, 1580'
        my_expectation = (
            # f'{first_name}, smith,'
            f'{first_name}, {last_name},'
            # ' M, 1580'
            f' {sex}, 1580'
        )
        assert reality == my_expectation


    def test_mary():

  green.

* I add a :ref:`variable<what is a variable?>` for ``1580`` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 6

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``1580``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65
    :emphasize-lines: 15-16, 24-25

    def test_john():
        # assert john() == 'john, smith, M, 1580'
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        reality = person(
            # first_name='john',
            first_name=first_name,
            # last_name='smith',
            last_name=last_name,
            # sex='M',
            sex=sex,
            # year_of_birth=1580,
            year_of_birth=year_of_birth,
        )
        # my_expectation = 'jane, doe, F, 1991'
        # my_expectation = 'john, smith, M, 1580'
        my_expectation = (
            # f'{first_name}, smith,'
            f'{first_name}, {last_name},'
            # ' M, 1580'
            # f' {sex}, 1580'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_mary():

  still green.

* I remove the commented lines from :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 65

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_mary():

* I make the same change to :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 84
    :emphasize-lines: 3-6, 8-18

    def test_mary():
        # assert mary() == 'mary, public, F, 2000'
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality != my_expectation


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'mary, public, F, 2000'
                        != 'mary, public, F, 2000'

* I change the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 97
    :emphasize-lines: 5-6

        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        # assert reality != my_expectation
        assert reality == my_expectation


    # Exceptions seen

  the test passes.

  .. code-block:: shell

    person(
        first_name='mary', last_name='public',
        sex='F', year_of_birth=2000,
    ) -> 'mary, public, F, 2000'
    └── def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        ├── first_name    = 'mary'
        ├── last_name     = 'public'
        ├── sex           = 'F'
        ├── year_of_birth = 2000
        └── return (
                f'{first_name}, {last_name},'
                f' {sex}, {year_of_birth}'
            )
            return 'mary, public, F, 2000'

* I remove the commented lines from :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 84

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    # Exceptions seen

* I remove the ``joe``, ``jane``, ``john`` and ``mary`` :ref:`functions<what is a function?>` because they are no longer used

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:

    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )


    def test_joe():

  the :ref:`person function<extract person function>` can make a string_ for any person I want when I give it the first name, last name, sex and year of birth.

* I open a new terminal_ then change directories to ``person``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd person

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'extract person function'

----

*********************************************************************************
extract assert_person_factory_works function
*********************************************************************************

:ref:`test_joe`, :ref:`test_jane`, :ref:`test_john` and :ref:`test_mary` are the same process, they

- make :ref:`variables<what is a variable?>` for ``first_name``, ``last_name``, ``sex`` and ``year_of_birth``
- :ref:`call<how to call a function with input>` the :ref:`person function<extract person function>` with the :ref:`variables<what is a variable?>`
- make a string_ with the values of the :ref:`variables<what is a variable?>`
- :ref:`assert<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` with the :ref:`variables<what is a variable?>` is equal to the string_

.. code-block:: python

  reality = person(
      first_name=first_name,
      last_name=last_name,
      sex=sex,
      year_of_birth=year_of_birth,
  )
  my_expectation = (
      f'{first_name}, {last_name},'
      f' {sex}, {year_of_birth}'
  )
  assert reality == my_expectation

I can make a :ref:`function<what is a function?>` that takes in ``first_name``, ``last_name``, ``sex`` and ``year_of_birth`` then :ref:`asserts<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` with the :ref:`variables<what is a variable?>` is equal to the string_ with the values of the given parameters.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a new :ref:`function<what is a function?>` to :ref:`assert<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` with the :ref:`variables<what is a variable?>` is equal to the string_ with the values of the given parameters

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 11-25

    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):
        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality != my_expectation


    def test_joe():

* I use the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 28
    :emphasize-lines: 7-23

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        # reality = person(
        #     first_name=first_name,
        #     last_name=last_name,
        #     sex=sex,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'{first_name}, {last_name},'
        #     f' {sex}, {year_of_birth}'
        # )
        # assert reality == my_expectation
        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    def test_jane():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'joe, blow, M, 1996'
                        != 'joe, blow, M, 1996'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertion<what is an assertion?>` in the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 11
  :emphasize-lines: 15-16

  def assert_person_factory_works(
          first_name, last_name,
          sex, year_of_birth,
      ):
      reality = person(
          first_name=first_name,
          last_name=last_name,
          sex=sex,
          year_of_birth=year_of_birth,
      )
      my_expectation = (
          f'{first_name}, {last_name},'
          f' {sex}, {year_of_birth}'
      )
      # assert reality != my_expectation
      assert reality == my_expectation


  def test_joe():

the test passes.

.. code-block:: shell

  assert_person_factory_works(
      first_name=first_name, last_name=last_name,
      sex=sex, year_of_birth=year_of_birth,
  ) -> None
  └── def assert_person_factory_works(
          first_name, last_name,
          sex, year_of_birth,
      ):
      ├── reality = person(
      │       first_name=first_name,
      │       last_name=last_name,
      │       sex=sex,
      │       year_of_birth=year_of_birth,
      │   )
      │   └── def person(
      │           first_name, last_name,
      │           sex, year_of_birth,
      │       ):
      │       └── return (
      │               f'{first_name}, {last_name},'
      │               f' {sex}, {year_of_birth}'
      │           )
      ├── my_expectation = (
      │       f'{first_name}, {last_name},'
      │       f' {sex}, {year_of_birth}'
      │   )
      └── assert reality == my_expectation

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----


* I remove the commented line from :ref:`assert_person_factory_works<extract assert_person_factory_works function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 11

    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):
        reality = person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_joe():

* I remove the commented lines from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 28

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    def test_jane():

* I use the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 42
    :emphasize-lines: 7-23

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        # reality = person(
        #     first_name=first_name,
        #     last_name=last_name,
        #     sex=sex,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'{first_name}, {last_name},'
        #     f' {sex}, {year_of_birth}'
        # )
        # assert reality == my_expectation
        assert_person_factory_works(
            first_name,
            last_name,
            sex,
            year_of_birth,
        )


    def test_john():

  the test is still green.

* I remove the commented lines from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 42

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        assert_person_factory_works(
            first_name,
            last_name,
            sex,
            year_of_birth,
        )


    def test_john():

* I use the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 56
    :emphasize-lines: 7-23

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        # reality = person(
        #     first_name=first_name,
        #     last_name=last_name,
        #     sex=sex,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'{first_name}, {last_name},'
        #     f' {sex}, {year_of_birth}'
        # )
        # assert reality == my_expectation
        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    def test_mary():

  still green.

* I remove the commented lines from :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 56

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    def test_mary():

* I use the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>` in :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 70
    :emphasize-lines: 7-23

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        # reality = person(
        #     first_name=first_name,
        #     last_name=last_name,
        #     sex=sex,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'{first_name}, {last_name},'
        #     f' {sex}, {year_of_birth}'
        # )
        # assert reality == my_expectation
        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    # Exceptions seen

  green.

* I remove the commented lines from :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 70

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'extract assert_person_factory_works function'

----

*********************************************************************************
separate and equal person
*********************************************************************************

I want to move the :ref:`person function<extract person function>` to separate it from the tests.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I change ``reality`` in the :ref:`assert_person_factory_works function<extract assert_person_factory_works function>` to be the result of a :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` of the ``person`` :ref:`module<what is a module?>` in the ``src`` folder_ instead of a :ref:`call<how to call a function with input>` to the :ref:`person function<extract person function>` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 11
    :emphasize-lines: 5-6

    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # reality = person(
        reality = src.person.person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_joe():

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'src' is not defined

  because ``src`` is not defined in ``tests/test_person.py``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add an `import statement`_ at the top of ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 1

    import src.person


    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.person'
                    has no attribute 'person'

  because there is nothing named ``person`` in the ``person`` :ref:`module<what is a module?>` in the ``src`` folder_.

* I add :ref:`AttributeError<what causes AttributeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 88
    :emphasize-lines: 5
    :emphasize-text: AttributeError

    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

* I open ``__init__.py`` from the ``person`` folder_ in the ``src`` folder_
* I delete all the text in the file_ then add a copy of the :ref:`person function<extract person function>` to ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 1-8

    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )

  all the tests are green again because

  - when ``import src.person`` runs Python_ brings in an :ref:`object<what is an object?>` for the ``__init__.py`` file_ from the ``person`` folder_ in the ``src`` folder_ so I can use it in ``tests/test_person.py`` as ``src.person``.
  - Python_ calls the :ref:`person function<extract person function>` from the :ref:`object<what is an object?>` it imported for the ``src/person/__init__.py`` file_ (``src.person``) when ``src.person.person`` is called.

  I think of ``src.person.person`` like an address

  - ``person`` is something in ``__init__.py`` in the ``person`` folder_, in this case it is a :ref:`function<what is a function?>` in ``person``
  - ``person`` is something in the ``src`` folder_, in this case it is a folder_  in the ``src`` folder_
  - ``src`` is something Python_ can import (a :ref:`module<what is a module?>`, `Python package`_ or folder_)

    .. code-block:: shell

      src.person.person
      └── src/
          └── person/
              └── __init__.py
                  └── def person(
                          first_name, last_name,
                          sex, year_of_birth,
                      ):
                      └── return (
                              f'{first_name}, {last_name},'
                              f' {sex}, {year_of_birth}'
                          )

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented line from :ref:`assert_person_factory_works<extract assert_person_factory_works function>` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 14

    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):
        reality = src.person.person(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )
        assert reality == my_expectation


    def test_joe():

* I remove the :ref:`person function<extract person function>` from ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:

    import src.person


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

  all the tests are still green

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'move person function to src'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can write solutions in a different module than the tests<separate and equal>`.

----

*********************************************************************************
test say_hello function
*********************************************************************************

I want the person I make to say hello. I can make a :ref:`function<what is a function?>` that takes input for a person and returns a message.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to :ref:`test_joe` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 21
    :emphasize-lines: 14-24

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        reality = say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def test_jane():

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'say_hello' is not defined

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add a :ref:`function definition<how to make a function that takes input>` for :ref:`say_hello<test say_hello function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 4-5

    import src.person


    def say_hello():
        return None


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: say_hello() got an
               unexpected keyword argument
               'first_name'

  because

  - I called the :ref:`say_hello function<test say_hello function>` with three :ref:`keyword arguments<test_keyword_arguments>` (``first_name``, ``last_name`` and ``year_of_birth``).
  - The :ref:`function definition (signature)<how to make a function that takes input>` of ``say_hello`` allows zero input, because the parentheses are empty.
  - :ref:`The call to a function must match its signature (definition)<what causes TypeError?>`.

* I add ``first_name`` in parentheses

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 1-2

    # def say_hello():
    def say_hello(first_name):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: say_hello()
               got an unexpected keyword argument 'last_name'.
               Did you mean 'first_name'?

* I add ``last_name`` in parentheses

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 2-3

    # def say_hello():
    # def say_hello(first_name):
    def say_hello(first_name, last_name):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: say_hello()
               got an unexpected keyword argument
               'year_of_birth'

  because the :ref:`function definition (signature)<how to make a function that takes input>` of ``say_hello`` only allows two arguments (``first_name``, ``last_name``).

* I add ``year_of_birth`` in parentheses

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 3-7

    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert None
        == 'Hello, my name is joe blow and I am 31.'

* I change :ref:`the return statement` to give the test what it wants

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 8-9

    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        # return None
        return 'Hello, my name is joe blow and I am 31.'


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

  the test passes.

  .. code-block:: shell

    ├── first_name = 'joe'
    ├── last_name = 'blow'
    ├── year_of_birth = 1996
    └── say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        ) -> 'Hello, my name is joe blow and I am 31.'
        └── def say_hello(
                first_name, last_name,
                year_of_birth,
            ):
            └── return 'Hello, my name is joe blow and I am 31.'

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for the :ref:`say_hello function<test say_hello function>` to :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 58
    :emphasize-lines: 14-24

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        reality = say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def test_john():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ... and I am 31.'
                        == 'Hello, my name ... and I am 36.'

  - because the :ref:`say_hello function<test say_hello function>` always returns ``'Hello, my name is joe blow and I am 31.'`` when it is :ref:`called<how to call a function with input>`. It has to return a string_ based on the input it gets for me to be able to use it to make messages based on the person.
  - :ref:`I need better error messages<another way to write tests>`.

* I change :ref:`the return statement` of the :ref:`say_hello function<test say_hello function>` to an :ref:`f-string<what is string interpolation?>` to use ``first_name`` in the output

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 9-13

    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        # return None
        # return 'Hello, my name is joe blow and I am 31.'
        return (
            f'Hello, my name is {first_name}'
            ' blow and I am 31.'
        )

  the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ... and I am 31.'
                        == 'Hello, my name ... and I am 36.'

  the first names now match and :ref:`I still need better error messages<another way to write tests>`.

* I add ``last_name`` to :ref:`the return statement`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 12-13

    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        # return None
        # return 'Hello, my name is joe blow and I am 31.'
        return (
            f'Hello, my name is {first_name}'
            # ' blow and I am 31.'
            f' {last_name} and I am 31.'
        )

  the terminal shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ... and I am 31.'
                        == 'Hello, my name ... and I am 36.'

  the ages are different.

* I add the age calculation to :ref:`the return statement`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 10, 15-16

    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        # return None
        # return 'Hello, my name is joe blow and I am 31.'
        age = 2027 - year_of_birth

        return (
            f'Hello, my name is {first_name}'
            # ' blow and I am 31.'
            # f' {last_name} and I am 31.'
            f' {last_name} and I am {age}.'
        )

  the test passes.

  .. code-block:: shell

    ├── first_name = 'jane'
    ├── last_name = 'doe'
    ├── year_of_birth = 1991
    └── say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        ) -> 'Hello, my name is jane doe and I am 36.'
        └── def say_hello(
                first_name, last_name,
                year_of_birth,
            ):
            ├── first_name    = 'jane'
            ├── last_name     = 'doe'
            ├── year_of_birth = 1991
            ├── age           = 2027 - year_of_birth
            │                 = 36
            └── return (
                    f'Hello, my name is {first_name}'
                    f' {last_name} and I am {age}.'
                )
                return 'Hello, my name is jane doe and I am 36.'

* I remove the commented lines from the :ref:`say_hello function<test say_hello function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:

    import src.person


    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        age = 2027 - year_of_birth

        return (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am {age}.'
        )


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

* I add an :ref:`assertion<what is an assertion?>` for the :ref:`say_hello function<test say_hello function>` to :ref:`test_john` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 79
    :emphasize-lines: 14-24

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        reality = say_hello(
            first_name,
            last_name,
            year_of_birth,
        )
        my_expectation = (
            'Hello, my name is jane'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def test_mary():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ...and I am 447.'
                        == 'Hello, my name ...and I am 447.'

  - The first names are different.
  - :ref:`I want more detail in the error messages<another way to write tests>`.

* I change ``my_expectation`` to match ``reality`` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 97
    :emphasize-lines: 2-3

        my_expectation = (
            # 'Hello, my name is jane'
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def test_mary():

  the test passes.

  .. code-block:: shell

    ├── first_name = 'john'
    ├── last_name = 'smith'
    ├── year_of_birth = 1580
    └── say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        ) -> 'Hello, my name is john smith and I am 447.'
        └── def say_hello(
                first_name, last_name,
                year_of_birth,
            ):
            ├── first_name    = 'john'
            ├── last_name     = 'smith'
            ├── year_of_birth = 1580
            ├── age           = 2027 - year_of_birth
            │                 = 447
            └── return (
                    f'Hello, my name is {first_name}'
                    f' {last_name} and I am {age}.'
                )
                return 'Hello, my name is john smith and I am 447.'

* I add an :ref:`assertion<what is an assertion?>` for the :ref:`say_hello function<test say_hello function>` to :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 106
    :emphasize-lines: 14-24

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        reality = say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            ' smith and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ... and I am 27.'
                        == 'Hello, my name ... and I am 27.'

  - The last names are different.
  - I want better messages that show all of the differences in the summary.

* I change ``my_expectation`` to match ``reality`` in :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 124
    :emphasize-lines: 3-4

        my_expectation = (
            f'Hello, my name is {first_name}'
            # ' smith and I am'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    # Exceptions seen

  the test passes.

  .. code-block:: shell

    ├── first_name = 'mary'
    ├── last_name = 'public'
    ├── year_of_birth = 2000
    └── say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        ) -> 'Hello, my name is mary public and I am 27.'
        └── def say_hello(
                first_name, last_name,
                year_of_birth,
            ):
            ├── first_name    = 'mary'
            ├── last_name     = 'public'
            ├── year_of_birth = 2000
            ├── age           = 2027 - year_of_birth
            │                 = 27
            └── return (
                    f'Hello, my name is {first_name}'
                    f' {last_name} and I am {age}.'
                )
                return 'Hello, my name is mary public and I am 27.'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'test say_hello function'

----

*********************************************************************************
extract assert_say_hello_works function
*********************************************************************************

:ref:`test_joe`, :ref:`test_jane`, :ref:`test_john` and :ref:`test_mary` use the same process to test the :ref:`say_hello function<test say_hello function>`, they

- :ref:`call<how to call a function with input>` the :ref:`say_hello function<test say_hello function>` with values for ``first_name``, ``last_name`` and ``year_of_birth``
- make a string_ with the values of ``first_name``, ``last_name`` and ``year_of_birth``
- :ref:`assert<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`say_hello function<test say_hello function>` with ``first_name``, ``last_name`` and ``year_of_birth`` is equal to the string_

.. code-block:: python

  reality = say_hello(
      first_name=first_name,
      last_name=last_name,
      year_of_birth=year_of_birth,
  )
  my_expectation = (
      f'Hello, my name is {first_name}'
      f' {last_name} and I am'
      f' {2027-year_of_birth}.'
  )
  assert reality == my_expectation

I can make a :ref:`function<what is a function?>` that takes in ``first_name``, ``last_name`` and ``year_of_birth`` then :ref:`asserts<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`say_hello function<test say_hello function>` with the values is equal to the string_ with the values of the given parameters.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a new :ref:`function<what is a function?>` to :ref:`assert<what is an assertion?>` that the result of the :ref:`call<how to call a function with input>` to the :ref:`say_hello function<test say_hello function>` with the :ref:`variables<what is a variable?>` is equal to the string_ with the values of the given parameters

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 4
    :emphasize-lines: 13-27

    def say_hello(
            first_name, last_name,
            year_of_birth,
        ):
        age = 2027 - year_of_birth

        return (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am {age}.'
        )


    def assert_say_hello_works(
            first_name, last_name,
            year_of_birth,
        ):
        reality = say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality != my_expectation


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

* I use the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>` in :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 50
    :emphasize-lines: 14-29

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        # reality = say_hello(
        #     first_name=first_name,
        #     last_name=last_name,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'Hello, my name is {first_name}'
        #     f' {last_name} and I am'
        #     f' {2027-year_of_birth}.'
        # )
        # assert reality == my_expectation
        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    def test_jane():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name is joe blow and I am 31.'
                        != 'Hello, my name is joe blow and I am 31.'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertion<what is an assertion?>` in the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 16
  :emphasize-lines: 15-16

  def assert_say_hello_works(
          first_name, last_name,
          year_of_birth,
      ):
      reality = say_hello(
          first_name=first_name,
          last_name=last_name,
          year_of_birth=year_of_birth,
      )
      my_expectation = (
          f'Hello, my name is {first_name}'
          f' {last_name} and I am'
          f' {2027-year_of_birth}.'
      )
      # assert reality != my_expectation
      assert reality == my_expectation


  def assert_person_factory_works(
          first_name, last_name,
          sex, year_of_birth,
      ):

the test passes.

.. code-block:: shell

  assert_say_hello_works(
      first_name=first_name,
      last_name=last_name,
      year_of_birth=year_of_birth,
  ) -> None
  └── def assert_say_hello_works(
          first_name, last_name,
          year_of_birth,
      ):
      ├── reality = say_hello(
      │       first_name=first_name,
      │       last_name=last_name,
      │       year_of_birth=year_of_birth,
      │   )
      │   └── def say_hello(
      │           first_name, last_name,
      │           year_of_birth,
      │       ):
      │       ├── age = 2027 - year_of_birth
      │       └── return (
      │               f'Hello, my name is {first_name}'
      │               f' {last_name} and I am {age}.'
      │           )
      ├── my_expectation = (
      │       f'Hello, my name is {first_name}'
      │       f' {last_name} and I am'
      │       f' {2027-year_of_birth}.'
      │   )
      └── assert reality == my_expectation

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----


* I remove the commented line from :ref:`assert_say_hello_works<extract assert_say_hello_works function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 16

    def assert_say_hello_works(
            first_name, last_name,
            year_of_birth,
        ):
        reality = say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

* I remove the commented lines from :ref:`test_joe`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 50

    def test_joe():
        first_name = 'joe'
        last_name = 'blow'
        sex = 'M'
        year_of_birth = 1996

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    def test_jane():

* I use the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>` in :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 70
    :emphasize-lines: 14-29

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        # reality = say_hello(
        #     first_name=first_name,
        #     last_name=last_name,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'Hello, my name is {first_name}'
        #     f' {last_name} and I am'
        #     f' {2027-year_of_birth}.'
        # )
        # assert reality == my_expectation
        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    def test_john():

  the test is still green.

* I remove the commented lines from :ref:`test_jane`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 70

    def test_jane():
        first_name = 'jane'
        last_name = 'doe'
        sex = 'F'
        year_of_birth = 1991

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    def test_john():

* I use the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>` in :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 90
    :emphasize-lines: 14-30

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        # reality = say_hello(
        #     first_name,
        #     last_name,
        #     year_of_birth,
        # )
        # my_expectation = (
        #     # f'Hello, my name is jane'
        #     f'Hello, my name is {first_name}'
        #     f' {last_name} and I am'
        #     f' {2027-year_of_birth}.'
        # )
        # assert reality == my_expectation
        assert_say_hello_works(
            first_name,
            last_name,
            year_of_birth,
        )


    def test_mary():

  still green.

* I remove the commented lines from :ref:`test_john`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 90

    def test_john():
        first_name = 'john'
        last_name = 'smith'
        sex = 'M'
        year_of_birth = 1580

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        assert_say_hello_works(
            first_name,
            last_name,
            year_of_birth,
        )


    def test_mary():

* I use the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>` in :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 110
    :emphasize-lines: 14-30

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        # reality = say_hello(
        #     first_name=first_name,
        #     last_name=last_name,
        #     year_of_birth=year_of_birth,
        # )
        # my_expectation = (
        #     f'Hello, my name is {first_name}'
        #     # ' smith and I am'
        #     f' {last_name} and I am'
        #     f' {2027-year_of_birth}.'
        # )
        # assert reality == my_expectation
        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    # Exceptions seen

  green.

* I remove the commented lines from :ref:`test_mary`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 110

    def test_mary():
        first_name = 'mary'
        last_name = 'public'
        sex = 'F'
        year_of_birth = 2000

        assert_person_factory_works(
            first_name=first_name,
            last_name=last_name,
            sex=sex,
            year_of_birth=year_of_birth,
        )

        assert_say_hello_works(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'extract assert_say_hello_works function'

----

*********************************************************************************
separate and equal say_hello
*********************************************************************************

I want to move the :ref:`say_hello function<test say_hello function>` to separate it from the tests.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I change ``reality`` in the :ref:`assert_say_hello_works function<extract assert_say_hello_works function>` to be the result of a :ref:`call<how to call a function with input>` to the :ref:`say_hello function<test say_hello function>` of the ``person`` :ref:`module<what is a module?>` in the ``src`` folder_ instead of a :ref:`call<how to call a function with input>` to the :ref:`say_hello function<test say_hello function>` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 16
    :emphasize-lines: 5-6

    def assert_say_hello_works(
            first_name, last_name,
            year_of_birth,
        ):
        # reality = say_hello(
        reality = src.person.say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.person'
                    has no attribute 'say_hello'

  because there is nothing named ``say_hello`` in ``src/person/__init__.py``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add a copy of the :ref:`say_hello function<test say_hello function>` to ``src/person/__init__.py``

.. code-block:: python
  :caption: person/src/person/__init__.py
  :linenos:
  :emphasize-lines: 11-20

  def person(
      first_name, last_name,
      sex, year_of_birth,
  ):
      return (
          f'{first_name}, {last_name},'
          f' {sex}, {year_of_birth}'
      )


  def say_hello(
          first_name, last_name,
          year_of_birth,
      ):
      age = 2027 - year_of_birth

      return (
          f'Hello, my name is {first_name}'
          f' {last_name} and I am {age}.'
      )

the test passes.

.. code-block:: shell

  src.person.say_hello
  └── src/
      └── person/
          └── __init__.py
              └── def say_hello(
                      first_name, last_name,
                      year_of_birth,
                  ):
                  ├── age = 2027 - year_of_birth
                  └── return (
                          f'Hello, my name is {first_name}'
                          f' {last_name} and I am {age}.'
                      )

* I remove the commented line from :ref:`assert_say_hello_works<extract assert_say_hello_works function>` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 16

    def assert_say_hello_works(
            first_name, last_name,
            year_of_birth,
        ):
        reality = src.person.say_hello(
            first_name=first_name,
            last_name=last_name,
            year_of_birth=year_of_birth,
        )
        my_expectation = (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )
        assert reality == my_expectation


    def assert_person_factory_works(
            first_name, last_name,
            sex, year_of_birth,
        ):

* I remove the :ref:`say_hello function<test say_hello function>` from ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:

    import src.person


    def assert_say_hello_works(
            first_name, last_name,
            year_of_birth,
        ):


  all the tests are still green.

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'move say_hello function to src'

  the terminal_ shows a summary of the changes then goes back to the command line.

----

*********************************************************************************
test_person
*********************************************************************************

Since the solutions are separate from the tests, I can write the programs_ that make the tests pass without looking at ``tests/test_person.py``.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I close ``tests/test_person.py``

* I delete all the text in ``src/person/__init__.py`` and the terminal_ shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.person'
                    has no attribute 'person'

  Can you make the tests pass without looking at how I solve it below? You can come back to compare solutions when you are done or if you get stuck.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add the name to ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 1

    person

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'person' is not defined

* I point ``person`` to :ref:`None (the simplest object)<what is None?>` to define it

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    # person
    person = None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because ``person`` points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I change ``person`` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 2-4

    # person
    # person = None
    def person():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() got
               an unexpected keyword argument
               'first_name'

  because this :ref:`function definition<how to make a function that takes input>` does not allow any inputs, the parentheses are empty.

* I add ``first_name`` in the parentheses so the :ref:`function<what is a function?>` can take input

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 3-4

    # person
    # person = None
    # def person():
    def person(first_name):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: person() got
               an unexpected keyword argument 'last_name'.
               Did you mean 'first_name'?

  because the :ref:`function definition<how to make a function that takes input>` now only allows one input (``first_name``) and it was called with a :ref:`keyword argument<test_keyword_arguments>` (``last_name``).

* I add ``last_name`` to the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 4-5

    # person
    # person = None
    # def person():
    # def person(first_name):
    def person(first_name, last_name):
        return None


  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() got
               an unexpected keyword argument 'sex'

  because the :ref:`function definition<how to make a function that takes input>` only allows two inputs (``first_name`` and ``last_name``) and it was called with a :ref:`keyword argument<test_keyword_arguments>` (``sex``).

* I add ``sex`` to the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 5-6

    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    def person(first_name, last_name, sex):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: person() got
               an unexpected keyword argument
               'year_of_birth'

  because the :ref:`function definition<how to make a function that takes input>` only allows three inputs (``first_name``, ``last_name``, ``sex``) and it was called with a :ref:`keyword argument<test_keyword_arguments>` (``year_of_birth``).

* I add ``year_of_birth`` to the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 6-10

    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert None == 'mary, public, F, 2000'

* I change :ref:`the return statement` to match the expectation of the test

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 11-12

    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # return None
        return 'mary, public, F, 2000'

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.person'
                    has no attribute 'say_hello'

* I add the name

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 1

    say_hello


    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # return None
        return 'mary, public, F, 2000'

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'say_hello' is not defined

* I point it to :ref:`None<what is None?>` to define it

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    # say_hello
    say_hello = None


    # person

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because ``say_hello`` points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I make ``say_hello`` a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 2-4

    # say_hello
    # say_hello = None
    def say_hello():
        return None


    # person

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: say_hello() got
               an unexpected keyword argument
               'first_name'

  because this :ref:`function definition<how to make a function that takes input>` does not allow any inputs, the parentheses are empty.

* I add ``first_name`` in the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 3-4

    # say_hello
    # say_hello = None
    # def say_hello():
    def say_hello(first_name):
        return None


    # person

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: say_hello() got
               an unexpected keyword argument 'last_name'.
               Did you mean 'first_name'?

  because the :ref:`function definition<how to make a function that takes input>` now only allows one input (``first_name``) and it was called with a :ref:`keyword argument<test_keyword_arguments>` (``last_name``).

* I add ``last_name`` to the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 4-5

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    def say_hello(first_name, last_name):
        return None


    # person

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: say_hello() got
               an unexpected keyword argument
               'year_of_birth'

  because the :ref:`function definition<how to make a function that takes input>` only allows two inputs (``first_name`` and ``last_name``) and it was called with a :ref:`keyword argument<test_keyword_arguments>` (``year_of_birth``).

* I add ``year_of_birth`` to the parentheses

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 5-8

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        return None


    # person

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert None
        == 'Hello, my name is mary public and I am 27.'

* I use :kbd:`ctrl/command+c` (Windows_ & Linux_/MacOS_) on the keyboard to copy the string_ from the terminal and :kbd:`ctrl/command+v` to paste it to replace :ref:`None<what is None?>` in :ref:`the return statement`

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 9-10

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        # return None
        return 'Hello, my name is mary public and I am 27.'


    # person

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'mary, public, F, 2000'
                        == 'john, smith, M, 1580'

  because the :ref:`person function<extract person function>` always returns ``'mary, public, F, 2000'`` and this test expects ``'john, smith, M, 1580'``.

* I change :ref:`the return statement` of the :ref:`person function<extract person function>` to see the difference between the input and the expected output (remember :ref:`the identity function?<test_identity_function>`)

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 13
    :emphasize-lines: 12-13

    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # return None
        # return 'mary, public, F, 2000'
        return first_name, last_name, sex, year_of_birth,

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert ('mary', 'public', 'F', 2000)
                         == 'mary, public, F, 2000'

  the ``first_name``, ``last_name``, ``sex`` and ``year_of_birth`` are part of the output.

* I change :ref:`the return statement` to an :ref:`f-string<what is string interpolation?>` with those values

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 13
    :emphasize-lines: 13-17

    # person
    # person = None
    # def person():
    # def person(first_name):
    # def person(first_name, last_name):
    # def person(first_name, last_name, sex):
    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        # return None
        # return 'mary, public, F, 2000'
        # return first_name, last_name, sex, year_of_birth,
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ... and I am 27.'
                        == 'Hello, my name ...and I am 447.'

  because the :ref:`say_hello function<test say_hello function>` always returns ``'Hello, my name is mary public and I am 27.'`` and this test expects ``'Hello, my name is john smith and I am 447.'``.

* I change :ref:`the return statement` of the :ref:`say_hello function<test say_hello function>` to see the difference between the input and the expected output

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 10-11

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        # return None
        # return 'Hello, my name is mary public and I am 27.'
        return first_name, last_name, year_of_birth,


    # person

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert ('mary', 'public', 2000)
        == 'Hello, my name is mary public and I am 27.'

  the ``first_name`` and ``last_name`` are part of the output.

* I change :ref:`the return statement` to an :ref:`f-string<what is string interpolation?>` with the input values

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 11-15

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        # return None
        # return 'Hello, my name is mary public and I am 27.'
        # return first_name, last_name, year_of_birth,
        return (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am {year_of_birth}.'
        )


    # person

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'Hello, my name ...nd I am 2000.'
                        == 'Hello, my name ... and I am 27.'

  It looks like ``27`` is the age.

* I change the ``year_of_birth`` value to a calculation of the age

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:
    :emphasize-lines: 14-16

    # say_hello
    # say_hello = None
    # def say_hello():
    # def say_hello(first_name):
    # def say_hello(first_name, last_name):
    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        # return None
        # return 'Hello, my name is mary public and I am 27.'
        # return first_name, last_name, year_of_birth,
        return (
            f'Hello, my name is {first_name}'
            # f' {last_name} and I am {year_of_birth}.'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )


    # person

  all the tests are green!

* I remove the commented lines from ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :linenos:

    def say_hello(
            first_name, last_name, year_of_birth,
        ):
        return (
            f'Hello, my name is {first_name}'
            f' {last_name} and I am'
            f' {2027-year_of_birth}.'
        )


    def person(
            first_name, last_name,
            sex, year_of_birth,
        ):
        return (
            f'{first_name}, {last_name},'
            f' {sex}, {year_of_birth}'
        )

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'test person with f-strings'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``src/person/__init__.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``person``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

  the terminal_ shows

  .. code-block:: python

    .../pumping_python

  I am back in the ``pumping_python`` directory_.

----

*************************************************************************************
review
*************************************************************************************

* I ran tests to write one :ref:`function<what is a function?>` that makes an :ref:`f-string<what is string interpolation?>` for a person when given ``first_name``, ``last_name``, ``sex`` and ``year_of_birth`` so I do not have to make one :ref:`function<what is a function?>` for each person.
* I also ran tests to make another :ref:`function<what is a function?>` that makes an :ref:`f-string<what is string interpolation?>` for the person saying hello when I give it ``first_name``, ``last_name``, and ``year_of_birth``.

* My tests and solutions have a few problems,

  - Each test is the same two tests, :ref:`there has to be a way that I can use one test for all the people<how to make a person with loops>`.
  - The :ref:`person factory<extract person function>` and :ref:`say_hello functions<test say_hello function>` use three of the same inputs

    * ``first_name``
    * ``last_name``
    * ``year_of_birth``

    There has to be :ref:`a better way<how to make a person with class>`, where I can give those values once, and get a representation for a person when I :ref:`call<how to call a function with input>` the :ref:`person function<extract person function>` and a message when I call the :ref:`say_hello function<test say_hello function>`.

:ref:`How many questions can you answer after going through this chapter?<questions about making a person with f-strings>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<how to make a person with f-strings: tests and solution>`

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

:ref:`Would you like to test making a person with a class?<how to make a person with class>`

----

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
