.. meta::
  :description: Beginner Python TDD tutorial — what is None? (the simplest object / singleton). Project ``none``: uv init, pytest-watcher, git. test_what_is_none keeps assertIs(None, None) beside assertIsNone(None); then red-green-refactor "is None a boolean / int / float / str / tuple / list / set / dict?" with assertIsNotNone, assertIsInstance, assertNotIsInstance. Shows None is not False, 0, 0.0, '', (), [], set(), or {}. Real AssertionError strings: "unexpectedly identical: None", "unexpectedly None", "False is not None", "0 is not None", "{} is not None", "None is not an instance of <class 'bool'>". Introduces assertIsNone / assertIsNotNone (parallel to assert x is None / is not None); reuses assertIsInstance / assertNotIsInstance; digression that {} is empty dict while set() is empty set. Builds on AssertionError (assertIs / assertIsNot) before booleans/truthiness. Part of Jacob Itegboje's Pumping Python series.
  :keywords: Jacob Itegboje, Pumping Python, what is None, python None, NoneType, simplest object python, None singleton, assertIsNone, assertIsNotNone, assertIs, assertIsNot, assertIsInstance, assertNotIsInstance, unexpectedly identical None, unexpectedly None, False is not None, 0 is not None, set() is not None, {} is not None, None is not False, None is not 0, None vs empty list, None vs empty dict, is None vs == None, empty set vs empty dict, set() vs {}, testing for None unittest, TDD None, red green refactor None, uv run pytest-watcher, remove the commented lines, test_what_is_none, test_is_none_a_boolean, test_is_none_a_dictionary, Python basic objects TDD

.. include:: ../../links.rst

.. _None: https://docs.python.org/3/library/constants.html?highlight=none#None
.. _assertIsNone: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertIsNone
.. _assertIsNone method: assertIsNone_
.. _assertIsNotNone: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertIsNotNone
.. _assertIsNotNone method: assertIsNotNone_
.. _unittest.TestCase.assertIsNone: assertIsNone_
.. _unittest.TestCase.assertIsNotNone: assertIsNotNone_

#################################################################################
what is None?
#################################################################################

----

None_ is used when there is no value. In Mathematics_ we use ``0`` for no quantity. In some languages or domains we use ``NULL``, in forms we use ``N/A`` when the options do not apply. In Python_ we can use None_, it is the simplest :ref:`object<what is an object?>`.

I used :ref:`assertIs<test_assertIs>` and :ref:`assertIsNot<test_assertIsNot>` in :ref:`test_assertion_error_w_none` in the :ref:`assertion_error project<what is an assertion?>`, where I saw that

* :ref:`False is NOT None<test_assertion_error_w_false>` and :ref:`False is NOT equal to None<test_assertion_error_w_equality>`
* :ref:`True is NOT None<test_assertion_error_w_true>` and :ref:`True is NOT equal to None<test_assertion_error_w_equality>`
* :ref:`None is None<test_assertion_error_w_none>` and :ref:`None is equal to None<test_assertion_error_w_equality>`

I want to use :ref:`assert methods<test_dir_unittest_testcase>` to compare :ref:`None<what is None?>` with the other :ref:`Python basic objects<basic objects>` to see what it is and what it is not.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/tests/test_none.py
  :caption: none/tests/test_none.py
  :language: python
  :linenos:
  :lines: 1-15

.. literalinclude:: ../../code/tests/test_none.py
  :caption: none/tests/test_none.py
  :language: python
  :lineno-start: 17
  :lines: 17-33

.. literalinclude:: ../../code/tests/test_none.py
  :caption: none/tests/test_none.py
  :language: python
  :lineno-start: 35
  :lines: 35-47

.. literalinclude:: ../../code/tests/test_none.py
  :caption: none/tests/test_none.py
  :language: python
  :lineno-start: 49
  :lines: 49-60

.. literalinclude:: ../../code/tests/test_none.py
  :caption: none/tests/test_none.py
  :language: python
  :lineno-start: 62
  :lines: 62-

*********************************************************************************
questions about None
*********************************************************************************

* :ref:`what is None?<test_what_is_none>`
* :ref:`Is None a boolean?<test_is_none_a_boolean>`
* :ref:`Is None an integer?<test_is_none_an_integer>`
* :ref:`Is None a float?<test_is_none_a_float>`
* :ref:`Is None a string?<test_is_none_a_string>`
* :ref:`Is None a tuple?<test_is_none_a_tuple>`
* :ref:`Is None a list?<test_is_none_a_list>`
* :ref:`Is None a set?<test_is_none_a_set>`
* :ref:`Is None a dictionary?<test_is_none_a_dictionary>`
* :ref:`how can I test if something is the same object as None?<another way to test if something is None>`
* :ref:`how can I test if something is NOT the same object as None?<another way to test if something is NOT None>`

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``none``
* I open a terminal_
* I `change directory`_ to the ``none`` folder_ in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd none

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    cd: no such file or directory: none

* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init none

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Initialized project `none`
    at `.../pumping_python/none`

* I `change directory`_ to ``none``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd none

* I `make a directory`_ for the tests

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    mkdir tests

* I make the ``tests`` directory_ a `Python package`_

  .. danger:: use 2 underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        touch tests/__init__.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/__init__.py

* I make an empty file_ for the tests in the ``tests`` folder_

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        touch tests/test_none.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_none.py

* I open ``test_none.py`` from the ``tests`` folder_

* I add :ref:`the first failing test<test_failure>` to ``test_none.py``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :linenos:
    :emphasize-lines: 1, 4, 6-7

    import unittest


    class TestNone(unittest.TestCase):

        def test_failure(self):
            self.assertEqual(False, True)

* I go back to the terminal_

.. tab-set::
  :sync-group: os

  .. tab-item:: WSL/Linux/Mac
    :sync: unix

    * I use echo_ to add pytest_ to ``requirements.txt``

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        echo "pytest" > requirements.txt

    * I add `pytest-watcher`_ to the requirements file_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        echo "pytest-watcher" >> requirements.txt

      the terminal_ goes back to the command line.

    * I add `watchdog`_ to the requirements file_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        echo "watchdog==6.0.0" >> requirements.txt

      the terminal_ goes back to the command line.

  .. tab-item:: no WSL
    :sync: no_wsl

    * I use `Out-File`_ to add pytest_ to ``requirements.txt``

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        "pytest" | Out-File requirements.txt -Encoding UTF8

    * I add `pytest-watcher`_ to the requirements file_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        "pytest-watcher" >> requirements.txt

    * I add `watchdog`_ to the requirements file_

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        "watchdog==6.0.0" >> requirements.txt

* I use uv_ to install `pytest-watcher`_ with the requirements file_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv add --requirement requirements.txt

  the terminal_ shows that it installed `pytest-watcher`_ and its dependencies.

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

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 8, 10

    ======================== FAILURES ========================
    _________________ TestNone.test_failure __________________

    self = <tests.test_none.TestNone testMethod=test_failure>

        def test_failure(self):
    >       self.assertEqual(False, True)
    E       AssertionError: False != True

    tests/test_none.py:7: AssertionError
    ================ short test summary info =================
    FAILED tests/test_none.py::TestNone::test_failure - AssertionError: False != True
    =================== 1 failed in X.YZs ====================

  because :ref:`True is NOT equal to False<test_assertion_error_w_equality>`.

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``test_none.py``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 4
    :emphasize-lines: 7-8
    :emphasize-text: AssertionError

    class TestNone(unittest.TestCase):

        def test_failure(self):
            self.assertEqual(False, True)


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 4
    :emphasize-lines: 4-5

    class TestNone(unittest.TestCase):

        def test_failure(self):
            # self.assertEqual(False, True)
            self.assertEqual(False, False)


    # Exceptions seen
    # AssertionError

  the test passes.

----

*********************************************************************************
test_what_is_none
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I remove :ref:`test_failure`

* I add :ref:`test_what_is_none` with a :ref:`call<how to call a function with input>` to the :ref:`assertIsNot method<test_assertIsNot>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 4
    :emphasize-lines: 3-4
    :emphasize-text: Not

    class TestNone(unittest.TestCase):

        def test_what_is_none(self):
            self.assertIsNot(None, None)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNot<test_assertIsNot>` to :ref:`assertIs<test_assertIs>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 6
  :emphasize-lines: 2-3

      def test_what_is_none(self):
          # self.assertIsNot(None, None)
          self.assertIs(None, None)


  # Exceptions seen

the test passes.

----

*********************************************************************************
another way to test if something is NOT None
*********************************************************************************

I can also use another :ref:`assert method<test_dir_unittest_testcase>` from the :ref:`unittest.TestCase class<test_dir_unittest_testcase>` to test if something is NOT the same :ref:`object<what is an object?>` as :ref:`None<what is None?>` - the `assertIsNotNone method`_.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add an :ref:`assertion<what is an assertion?>` with the `assertIsNotNone method`_

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 6
  :emphasize-lines: 4

      def test_what_is_none(self):
          # self.assertIsNot(None, None)
          self.assertIs(None, None)
          self.assertIsNotNone(None)


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

- because :ref:`assertIsNotNone<another way to test if something is NOT None>` raises :ref:`AssertionError<what causes AssertionError?>` if the :ref:`object<what is an object?>` given in parentheses is :ref:`None<what is None?>`.
- ``assertIsNot(something, None)`` and ``assertIsNotNone(something)`` are the same.

----

*********************************************************************************
another way to test if something is None
*********************************************************************************

I can use the `assertIsNone method`_ from the :ref:`unittest.TestCase class<test_dir_unittest_testcase>` to test if something is the same :ref:`object<what is an object?>` as :ref:`None<what is None?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to the `assertIsNone method`_

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 6
  :emphasize-lines: 4-5

      def test_what_is_none(self):
          # self.assertIsNot(None, None)
          self.assertIs(None, None)
          # self.assertIsNotNone(None)
          self.assertIsNone(None)


  # Exceptions seen

- the test passes because :ref:`None is None<what is None?>` and :ref:`assertIsNone<another way to test if something is None>` raises :ref:`AssertionError<what causes AssertionError?>` if the :ref:`object<what is an object?>` given in parentheses is NOT :ref:`None<what is None?>`.
- ``assertIs(something, None)`` and ``assertIsNone(something)`` are the same.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 4

    class TestNone(unittest.TestCase):

        def test_what_is_none(self):
            self.assertIs(None, None)
            self.assertIsNone(None)


    # Exceptions seen

* I add comments

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 4
    :emphasize-lines: 8-9

    class TestNone(unittest.TestCase):

        def test_what_is_none(self):
            self.assertIs(None, None)
            self.assertIsNone(None)


    # NOTES
    # None is None


    # Exceptions seen
    # AssertionError

* I open a new terminal_ then change directories to ``none``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd none

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_what_is_none'


:ref:`None is None<test_what_is_none>`.

I know two new :ref:`assert methods<test_dir_unittest_testcase>`

* :ref:`assertIsNotNone to test if something is NOT None<another way to test if something is NOT None>`.
* :ref:`assertIsNone to test if something is None<another way to test if something is None>`.

----

*********************************************************************************
test_is_none_a_boolean
*********************************************************************************

Is :ref:`None<what is None?>` a :ref:`boolean<what are booleans?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test to see if :ref:`None<what is None?>` is a :ref:`boolean<what are booleans?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 6
    :emphasize-lines: 5-6

        def test_what_is_none(self):
            self.assertIs(None, None)
            self.assertIsNone(None)

        def test_is_none_a_boolean(self):
            self.assertIsNone(False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNone<another way to test if something is None>` to the :ref:`assertIsNotNone method<another way to test if something is NOT None>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 10
  :emphasize-lines: 2-3

      def test_is_none_a_boolean(self):
          # self.assertIsNone(False)
          self.assertIsNotNone(False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 15
    :emphasize-lines: 2

    # NOTES
    # False is NOT None
    # None is None


    # Exceptions seen
    # AssertionError

  another comment from the :ref:`assertion_error project<what is an assertion?>`.

* I add an :ref:`assertion<what is an assertion?>` for the other :ref:`boolean<what are booleans?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 4
    :emphasize-text: True

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            self.assertIsNone(True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not None

* I change :ref:`assertIsNone<another way to test if something is None>` to :ref:`assertIsNotNone<another way to test if something is NOT None>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 4-5
    :emphasize-text: Not

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 2

    # NOTES
    # True is NOT None
    # False is NOT None
    # None is None

* I add a :ref:`call<how to call a function with input>` to the :ref:`assertNotIsInstance method<test_assertNotIsInstance>` to test if :ref:`False<test_what_is_false>` is :ref:`an instance<how to test if something is an instance>` of the :ref:`bool class<what are booleans?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 6
    :emphasize-text: assertNotIsInstance

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            self.assertNotIsInstance(False, bool)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is an instance of <class 'bool'>

  because :ref:`False is an instance of the bool class<test_what_is_false>`.

* I change :ref:`assertNotIsInstance<test_assertNotIsInstance>` to the :ref:`assertIsInstance method<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 6-7

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)


    # NOTES

  the test passes.

* I add a failing line for the other :ref:`boolean<what are booleans?>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 8
    :emphasize-text: assertNotIsInstance

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            self.assertNotIsInstance(True, bool)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: True is an instance of <class 'bool'>

  because :ref:`True is an instance of the bool class<test_what_is_true>`.

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 8-9

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(True, bool)
            self.assertIsInstance(True, bool)


    # NOTES

  the test passes.

* I add :ref:`assertIsInstance<test_assertIs_instance>` to test if :ref:`None<what is None?>` is :ref:`an instance (a copy)<how to test if something is an instance>` of the :ref:`bool class<what are booleans?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 10

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(True, bool)
            self.assertIsInstance(True, bool)
            self.assertIsInstance(None, bool)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'bool'>

  because :ref:`None is NOT a boolean<test_is_none_a_boolean>`.

* I make the line :ref:`True<test_what_is_true>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10
    :emphasize-lines: 10-11

        def test_is_none_a_boolean(self):
            # self.assertIsNone(False)
            self.assertIsNotNone(False)
            # self.assertIsNone(True)
            self.assertIsNotNone(True)
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(True, bool)
            self.assertIsInstance(True, bool)
            # self.assertIsInstance(None, bool)
            self.assertNotIsInstance(None, bool)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_boolean`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 10

        def test_is_none_a_boolean(self):
            self.assertIsNotNone(False)
            self.assertIsNotNone(True)
            self.assertIsInstance(False, bool)
            self.assertIsInstance(True, bool)
            self.assertNotIsInstance(None, bool)


    # NOTES

* I change the last 2 comments I added (``True is NOT None`` and ``False is NOT None``), since this is about :ref:`None<what is None?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 18
    :emphasize-lines: 2

    # NOTES
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_boolean'

:ref:`None is NOT a boolean<test_is_none_a_boolean>`.

The names of the :ref:`assert methods<test_dir_unittest_testcase>` can be confusing,

* there is ``assertIsNotNone`` where ``Not`` comes after ``Is``
* there is ``assertNotIsInstance`` where ``Is`` comes after ``Not``

Would ``assertIsNotInstance`` be better than ``assertNotIsInstance``, since ``assertNotIsNone`` does not sound better than ``assertIsNotNone``?

Not in this case, because the names of the :ref:`assert methods<test_dir_unittest_testcase>` match the assert statements they replace

* ``assertIsNotNone(x)`` for ``assert x is not None``
* ``assertNotIsInstance(x, y)`` for ``assert not isinstance(x, y)``

----

*********************************************************************************
test_is_none_an_integer
*********************************************************************************

Is :ref:`None<what is None?>` an integer_?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test to see if :ref:`None<what is None?>` is an integer_ (a whole number without decimals)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 15
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, bool)

        def test_is_none_an_integer(self):
            self.assertIsNone(-1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 17
  :emphasize-lines: 2-3

      def test_is_none_an_integer(self):
          # self.assertIsNone(-1)
          self.assertIsNotNone(-1)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a new failing line with :ref:`assertIsNone<another way to test if something is None>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 4

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            self.assertIsNone(0)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 is not None

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 4-5

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``1``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 6

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            self.assertIsNone(1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 is not None

* I change the line to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 6-7

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)


    # NOTES

  the test passes.

* I add a new failing line with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 8

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            self.assertNotIsInstance(-1, int)


    # NOTES

  - int_ is the :ref:`object<what is an object?>` for integers_
  - the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

    .. code-block:: shell
      :caption: terminal

      AssertionError: -1 is an instance of <class 'int'>

  - because ``-1`` is an integer_.
  - I use ``-1`` for all the integers_ (whole numbers) that are smaller than ``0``.

* I make the line :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 8-9

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)


    # NOTES

  the test passes.

* I add a failing :ref:`assertion<what is an assertion?>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 10

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            self.assertNotIsInstance(0, int)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 0 is an instance of <class 'int'>

  because ``0`` is an integer_.

* I change the statement to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 10-11

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            # self.assertNotIsInstance(0, int)
            self.assertIsInstance(0, int)


    # NOTES

  the test passes.

* I add a failing :ref:`assertion<what is an assertion?>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 12

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            # self.assertNotIsInstance(0, int)
            self.assertIsInstance(0, int)
            self.assertNotIsInstance(1, int)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 1 is an instance of <class 'int'>

  - because ``1`` is an integer_.
  - I use ``1`` for all the integers_ (whole numbers) that are bigger than ``0``.

* I make the failing line :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 12-13

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            # self.assertNotIsInstance(0, int)
            self.assertIsInstance(0, int)
            # self.assertNotIsInstance(1, int)
            self.assertIsInstance(1, int)


    # NOTES

  the test passes.

* I add one more failing line to test if :ref:`None<what is None?>` is an integer_ with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 14

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            # self.assertNotIsInstance(0, int)
            self.assertIsInstance(0, int)
            # self.assertNotIsInstance(1, int)
            self.assertIsInstance(1, int)
            self.assertIsInstance(None, int)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'int'>

  because :ref:`None is NOT an integer<test_is_none_an_integer>`.

* I make the line :ref:`True<test_what_is_true>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17
    :emphasize-lines: 14-15

        def test_is_none_an_integer(self):
            # self.assertIsNone(-1)
            self.assertIsNotNone(-1)
            # self.assertIsNone(0)
            self.assertIsNotNone(0)
            # self.assertIsNone(1)
            self.assertIsNotNone(1)
            # self.assertNotIsInstance(-1, int)
            self.assertIsInstance(-1, int)
            # self.assertNotIsInstance(0, int)
            self.assertIsInstance(0, int)
            # self.assertNotIsInstance(1, int)
            self.assertIsInstance(1, int)
            # self.assertIsInstance(None, int)
            self.assertNotIsInstance(None, int)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_an_integer`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 17

        def test_is_none_an_integer(self):
            self.assertIsNotNone(-1)
            self.assertIsNotNone(0)
            self.assertIsNotNone(1)
            self.assertIsInstance(-1, int)
            self.assertIsInstance(0, int)
            self.assertIsInstance(1, int)
            self.assertNotIsInstance(None, int)


    # NOTES

* I add a new comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 27
    :emphasize-lines: 2

    # NOTES
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_an_integer'

:ref:`None is NOT an integer<test_is_none_an_integer>`.

----

*********************************************************************************
test_is_none_a_float
*********************************************************************************

Is :ref:`None<what is None?>` a float_?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test to see if :ref:`None<what is None?>` is a float_ (binary floating point decimal number)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 24
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, int)

        def test_is_none_a_float(self):
            self.assertIsNone(-0.1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 26
  :emphasize-lines: 2-3

      def test_is_none_a_float(self):
          # self.assertIsNone(-0.1)
          self.assertIsNotNone(-0.1)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNone<another way to test if something is None>` for ``0.0``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 4

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            self.assertIsNone(0.0)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 is not None

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 4-5

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)


    # NOTES

  the test passes.

* I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNone<another way to test if something is None>` for ``0.1``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 6

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            self.assertIsNone(0.1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 is not None

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 6-7

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)


    # NOTES

  the test passes. Time for :ref:`instance tests<how to test if something is an instance>`.

* I add a failing line with :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``-0.1``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 8

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            self.assertNotIsInstance(-0.1, float)


    # NOTES

  float_ is the :ref:`object<what is an object?>` for binary floating point numbers. The terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: -0.1 is an instance of <class 'float'>

  - because ``-0.1`` is a float_.
  - I use ``-0.1`` for all the binary floating point numbers that are smaller than ``0.0``.

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 8-9

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)


    # NOTES

  the test passes.

* I add the next :ref:`instance test<how to test if something is an instance>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``0.0``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 10

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            self.assertNotIsInstance(0.0, float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 0.0 is an instance of <class 'float'>

  because ``0.0`` is a float_.

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 10-11

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            # self.assertNotIsInstance(0.0, float)
            self.assertIsInstance(0.0, float)


    # NOTES

  the test passes.

* I add a failing line with :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``0.1``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 12

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            # self.assertNotIsInstance(0.0, float)
            self.assertIsInstance(0.0, float)
            self.assertNotIsInstance(0.1, float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 0.1 is an instance of <class 'float'>

  - because ``0.1`` is a float_.
  - I use ``0.1`` for all the binary floating point numbers that are bigger than ``0.0``.

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 12-13

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            # self.assertNotIsInstance(0.0, float)
            self.assertIsInstance(0.0, float)
            # self.assertNotIsInstance(0.1, float)
            self.assertIsInstance(0.1, float)


    # NOTES

  the test passes.

* I add one more failing line with the :ref:`assertIsInstance method<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 14

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            # self.assertNotIsInstance(0.0, float)
            self.assertIsInstance(0.0, float)
            # self.assertNotIsInstance(0.1, float)
            self.assertIsInstance(0.1, float)
            self.assertIsInstance(None, float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'float'>

  because :ref:`None is NOT a float<test_is_none_a_float>`.

* I make the statement :ref:`True<test_what_is_true>` with the :ref:`assertNotIsInstance method<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26
    :emphasize-lines: 14-15

        def test_is_none_a_float(self):
            # self.assertIsNone(-0.1)
            self.assertIsNotNone(-0.1)
            # self.assertIsNone(0.0)
            self.assertIsNotNone(0.0)
            # self.assertIsNone(0.1)
            self.assertIsNotNone(0.1)
            # self.assertNotIsInstance(-0.1, float)
            self.assertIsInstance(-0.1, float)
            # self.assertNotIsInstance(0.0, float)
            self.assertIsInstance(0.0, float)
            # self.assertNotIsInstance(0.1, float)
            self.assertIsInstance(0.1, float)
            # self.assertIsInstance(None, float)
            self.assertNotIsInstance(None, float)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_float`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 26

        def test_is_none_a_float(self):
            self.assertIsNotNone(-0.1)
            self.assertIsNotNone(0.0)
            self.assertIsNotNone(0.1)
            self.assertIsInstance(-0.1, float)
            self.assertIsInstance(0.0, float)
            self.assertIsInstance(0.1, float)
            self.assertNotIsInstance(None, float)


    # NOTES

* I add a new comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 36
    :emphasize-lines: 2

    # NOTES
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_float'

:ref:`None is NOT a float<test_is_none_a_float>`.

----

*********************************************************************************
test_is_none_a_string
*********************************************************************************

Is :ref:`None<what is None?>` a string_?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test to see if :ref:`None<what is None?>` is a string_ (anything inside :ref:`quotes`)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 33
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, float)

        def test_is_none_a_string(self):
            self.assertIsNone('')


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' is not None

  because the empty string_ (``''``) is NOT :ref:`None<what is None?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>` with :ref:`assertIsNotNone<another way to test if something is NOT None>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 35
  :emphasize-lines: 2-3

      def test_is_none_a_string(self):
          # self.assertIsNone('')
          self.assertIsNotNone('')


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNone<another way to test if something is None>` for a string_ that is not empty

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 4

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            self.assertIsNone("characters")


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'characters' is not None

* I change the :ref:`assert method<test_dir_unittest_testcase>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 4-5

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")


    # NOTES

  the test passes.

* I add a failing line with :ref:`assertNotIsInstance<test_assertNotIsInstance>` for the empty string (``""``)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 6

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            self.assertNotIsInstance("", str)


    # NOTES

  - str_ is the :ref:`object<what is an object?>` for strings_
  - the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

    .. code-block:: shell
      :caption: terminal

      AssertionError: '' is an instance of <class 'str'>

    because anything in :ref:`quotes` is a string_.

* I change the :ref:`assert method<test_dir_unittest_testcase>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 6-7

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            # self.assertNotIsInstance("", str)
            self.assertIsInstance("", str)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``'characters'``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 8

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            # self.assertNotIsInstance("", str)
            self.assertIsInstance("", str)
            self.assertNotIsInstance('characters', str)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 'characters' is an instance of <class 'str'>

  because anything in :ref:`quotes` is a string_.

* I change the :ref:`assert method<test_dir_unittest_testcase>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 8-9

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            # self.assertNotIsInstance("", str)
            self.assertIsInstance("", str)
            # self.assertNotIsInstance('characters', str)
            self.assertIsInstance('characters', str)


    # NOTES

  the test passes.

* I add a failing :ref:`assertion<what is an assertion?>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 10

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            # self.assertNotIsInstance("", str)
            self.assertIsInstance("", str)
            # self.assertNotIsInstance('characters', str)
            self.assertIsInstance('characters', str)
            self.assertIsInstance(None, str)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'str'>

  because :ref:`None is NOT a string<test_is_none_a_string>`.

* I change the :ref:`assert method<test_dir_unittest_testcase>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35
    :emphasize-lines: 10-11

        def test_is_none_a_string(self):
            # self.assertIsNone('')
            self.assertIsNotNone('')
            # self.assertIsNone("characters")
            self.assertIsNotNone("characters")
            # self.assertNotIsInstance("", str)
            self.assertIsInstance("", str)
            # self.assertNotIsInstance('characters', str)
            self.assertIsInstance('characters', str)
            # self.assertIsInstance(None, str)
            self.assertNotIsInstance(None, str)


    # NOTES

  the test passes because :ref:`None<what is None?>` is not a string_.

* I remove the commented lines from :ref:`test_is_none_a_string`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 35

        def test_is_none_a_string(self):
            self.assertIsNotNone('')
            self.assertIsNotNone("characters")
            self.assertIsInstance("", str)
            self.assertIsInstance('characters', str)
            self.assertNotIsInstance(None, str)


    # NOTES

* I add a comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 43
    :emphasize-lines: 2

    # NOTES
    # None is NOT a string
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_string'

:ref:`None is NOT a string<test_is_none_a_string>`.

----

*********************************************************************************
test_is_none_a_tuple
*********************************************************************************

Is :ref:`None<what is None?>` a tuple_?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test to see if :ref:`None<what is None?>` is a tuple_ (anything in parentheses (``( )``) separated by commas)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 40
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, str)

        def test_is_none_a_tuple(self):
            self.assertIsNone(())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 42
  :emphasize-lines: 2-3
  :emphasize-text: Not

      def test_is_none_a_tuple(self):
          # self.assertIsNone(())
          self.assertIsNotNone(())


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a failing :ref:`assertion<what is an assertion?>` for ``(0, 1, 2, 'n')``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 4

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            self.assertIsNone((0, 1, 2, 'n'))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') is not None

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 4-5
    :emphasize-text: Not

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))


    # NOTES

  the test passes.

* I add a failing line with :ref:`assertNotIsInstance<test_assertNotIsInstance>` for the empty tuple_

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 6

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            self.assertNotIsInstance((), tuple)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: () is an instance of <class 'tuple'>

  because in Python_ empty parentheses (``( )``) is a tuple_.

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 6-7

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            # self.assertNotIsInstance((), tuple)
            self.assertIsInstance((), tuple)


    # NOTES

  the test passes.

* I add a failing :ref:`assertion<what is an assertion?>` for ``(0, 1, 2, 'n')``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 8

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            # self.assertNotIsInstance((), tuple)
            self.assertIsInstance((), tuple)
            self.assertNotIsInstance((0, 1, 2, 'n'), tuple)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: (0, 1, 2, 'n')
        is an instance of <class 'tuple'>

  because in Python_ anything in parentheses (``( )``) separated by commas is a tuple_.

* I change the :ref:`assert method<test_dir_unittest_testcase>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 8-9

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            # self.assertNotIsInstance((), tuple)
            self.assertIsInstance((), tuple)
            # self.assertNotIsInstance((0, 1, 2, 'n'), tuple)
            self.assertIsInstance((0, 1, 2, 'n'), tuple)


    # NOTES

  the test passes.

* I add one more :ref:`instance test<how to test if something is an instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 10

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            # self.assertNotIsInstance((), tuple)
            self.assertIsInstance((), tuple)
            # self.assertNotIsInstance((0, 1, 2, 'n'), tuple)
            self.assertIsInstance((0, 1, 2, 'n'), tuple)
            self.assertIsInstance(None, tuple)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'tuple'>

  because :ref:`None is NOT a tuple<test_is_none_a_tuple>`.

* I change the statement to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42
    :emphasize-lines: 10-11

        def test_is_none_a_tuple(self):
            # self.assertIsNone(())
            self.assertIsNotNone(())
            # self.assertIsNone((0, 1, 2, 'n'))
            self.assertIsNotNone((0, 1, 2, 'n'))
            # self.assertNotIsInstance((), tuple)
            self.assertIsInstance((), tuple)
            # self.assertNotIsInstance((0, 1, 2, 'n'), tuple)
            self.assertIsInstance((0, 1, 2, 'n'), tuple)
            # self.assertIsInstance(None, tuple)
            self.assertNotIsInstance(None, tuple)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_tuple`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 42

        def test_is_none_a_tuple(self):
            self.assertIsNotNone(())
            self.assertIsNotNone((0, 1, 2, 'n'))
            self.assertIsInstance((), tuple)
            self.assertIsInstance((0, 1, 2, 'n'), tuple)
            self.assertNotIsInstance(None, tuple)


    # NOTES

* I add a comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 50
    :emphasize-lines: 2

    # NOTES
    # None is NOT a tuple
    # None is NOT a string
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

  it looks like :ref:`None is None<what is None?>` and not anything else.

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_tuple'


:ref:`None is NOT a tuple<test_is_none_a_tuple>`.

----

*********************************************************************************
test_is_none_a_list
*********************************************************************************

Is :ref:`None<what is None?>` a :ref:`list<what is a list?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a new test to see if :ref:`None<what is None?>` is a :ref:`list<what is a list?>` (anything in square brackets (``[ ]``))

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 47
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, tuple)

        def test_is_none_a_list(self):
            self.assertIsNone([])


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 49
  :emphasize-lines: 2-3
  :emphasize-text: Not

      def test_is_none_a_list(self):
          # self.assertIsNone([])
          self.assertIsNotNone([])


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a failing :ref:`assertion<what is an assertion?>` for ``[0, 1, 2, 'n']``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 4

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            self.assertIsNone([0, 1, 2, 'n'])


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] is not None

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 4-5
    :emphasize-text: Not

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])


    # NOTES

  the test passes.

* I add a failing :ref:`instance test<how to test if something is an instance>` for the empty :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 6

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            self.assertNotIsInstance([], list)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: [] is an instance of <class 'list'>

  because in Python_ anything in square brackets (``[ ]``) is a :ref:`list<what is a list?>`.

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 6-7

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            # self.assertNotIsInstance([], list)
            self.assertIsInstance([], list)


    # NOTES

  the test passes.

* I add a failing :ref:`assertion<what is an assertion?>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 8

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            # self.assertNotIsInstance([], list)
            self.assertIsInstance([], list)
            self.assertNotIsInstance([0, 1, 2, 'n'], list)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: [0, 1, 2, 'n']
        is an instance of <class 'list'>

  because in Python_ anything in square brackets (``[ ]``) is a :ref:`list<what is a list?>`.

* I change the :ref:`assert method<test_dir_unittest_testcase>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 8-9

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            # self.assertNotIsInstance([], list)
            self.assertIsInstance([], list)
            # self.assertNotIsInstance([0, 1, 2, 'n'], list)
            self.assertIsInstance([0, 1, 2, 'n'], list)


    # NOTES

  the test passes.

* I add one more failing line with the :ref:`assertIsInstance method<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 10

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            # self.assertNotIsInstance([], list)
            self.assertIsInstance([], list)
            # self.assertNotIsInstance([0, 1, 2, 'n'], list)
            self.assertIsInstance([0, 1, 2, 'n'], list)
            self.assertIsInstance(None, list)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'list'>

  because :ref:`None is NOT a list<test_is_none_a_list>`.

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49
    :emphasize-lines: 10-11

        def test_is_none_a_list(self):
            # self.assertIsNone([])
            self.assertIsNotNone([])
            # self.assertIsNone([0, 1, 2, 'n'])
            self.assertIsNotNone([0, 1, 2, 'n'])
            # self.assertNotIsInstance([], list)
            self.assertIsInstance([], list)
            # self.assertNotIsInstance([0, 1, 2, 'n'], list)
            self.assertIsInstance([0, 1, 2, 'n'], list)
            # self.assertIsInstance(None, list)
            self.assertNotIsInstance(None, list)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_list`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 49

        def test_is_none_a_list(self):
            self.assertIsNotNone([])
            self.assertIsNotNone([0, 1, 2, 'n'])
            self.assertIsInstance([], list)
            self.assertIsInstance([0, 1, 2, 'n'], list)
            self.assertNotIsInstance(None, list)


    # NOTES

* I add a new comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 57
    :emphasize-lines: 2

    # NOTES
    # None is NOT a list
    # None is NOT a tuple
    # None is NOT a string
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_list'

:ref:`None is NOT a list<test_is_none_a_list>`.

----

*********************************************************************************
test_is_none_a_set
*********************************************************************************

Is :ref:`None<what is None?>` a set_?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I want to test if :ref:`None<what is None?>` is a set_ (anything in curly braces ``{ }``, not :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`)

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 54
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, list)

        def test_is_none_a_set(self):
            self.assertIsNone(set())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() is not None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 56
  :emphasize-lines: 2-3
  :emphasize-text: Not

      def test_is_none_a_set(self):
          # self.assertIsNone(set())
          self.assertIsNotNone(set())


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for ``{0, 1, 2, 'n'}``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 4

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            self.assertIsNone({0, 1, 2, 'n'})


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} is not None

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 4-5
    :emphasize-text: Not

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            # self.assertIsNone({0, 1, 2, 'n'})
            self.assertIsNotNone({0, 1, 2, 'n'})


    # NOTES

  the test passes.

* I add an :ref:`instance test<how to test if something is an instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 6

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            # self.assertIsNone({0, 1, 2, 'n'})
            self.assertIsNotNone({0, 1, 2, 'n'})
            self.assertNotIsInstance({0, 1, 2, 'n'}, set)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'}
        is an instance of <class 'set'>

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 6-7

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            # self.assertIsNone({0, 1, 2, 'n'})
            self.assertIsNotNone({0, 1, 2, 'n'})
            # self.assertNotIsInstance({0, 1, 2, 'n'}, set)
            self.assertIsInstance({0, 1, 2, 'n'}, set)


    # NOTES

  the test passes.

* I add another :ref:`instance test<how to test if something is an instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 8

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            # self.assertIsNone({0, 1, 2, 'n'})
            self.assertIsNotNone({0, 1, 2, 'n'})
            # self.assertNotIsInstance({0, 1, 2, 'n'}, set)
            self.assertIsInstance({0, 1, 2, 'n'}, set)
            self.assertIsInstance(None, set)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'set'>

  because :ref:`None is NOT a set<test_is_none_a_set>`.

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56
    :emphasize-lines: 8-9

        def test_is_none_a_set(self):
            # self.assertIsNone(set())
            self.assertIsNotNone(set())
            # self.assertIsNone({0, 1, 2, 'n'})
            self.assertIsNotNone({0, 1, 2, 'n'})
            # self.assertNotIsInstance({0, 1, 2, 'n'}, set)
            self.assertIsInstance({0, 1, 2, 'n'}, set)
            # self.assertIsInstance(None, set)
            self.assertNotIsInstance(None, set)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_set`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 56

        def test_is_none_a_set(self):
            self.assertIsNotNone(set())
            self.assertIsNotNone({0, 1, 2, 'n'})
            self.assertIsInstance({0, 1, 2, 'n'}, set)
            self.assertNotIsInstance(None, set)


    # NOTES

* I add a comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 63
    :emphasize-lines: 2

    # NOTES
    # None is NOT a set
    # None is NOT a list
    # None is NOT a tuple
    # None is NOT a string
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_is_none_a_set'


:ref:`None is NOT a set<test_is_none_a_set>`.

----

*********************************************************************************
test_is_none_a_dictionary
*********************************************************************************

Is :ref:`None<what is None?>` a :ref:`dictionary<what is a dictionary?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* One last test, this one for if :ref:`None<what is None?>` is a :ref:`dictionary (key-value pairs in curly braces '{ }' separated by commas)<what is a dictionary?>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 60
    :emphasize-lines: 3-4

            self.assertNotIsInstance(None, set)

        def test_is_none_a_dictionary(self):
            self.assertIsNone(dict())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} is not None

  wait a minute! Python_ uses ``{}`` for sets_. It also uses them for :ref:`dictionaries<what is a dictionary?>` with a difference.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I make the statement :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: none/tests/test_none.py
  :lineno-start: 62
  :emphasize-lines: 2-3
  :emphasize-text: Not

      def test_is_none_a_dictionary(self):
          # self.assertIsNone(dict())
          self.assertIsNotNone(dict())


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for ``{'key': 'value'}``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 4

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            self.assertIsNone({'key': 'value'})


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} is not None

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 4-5
    :emphasize-text: Not

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})


    # NOTES

  the test passes.

* I add a failing :ref:`instance test<how to test if something is an instance>` for ``{}``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 6

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            self.assertNotIsInstance({}, dict)


    # NOTES

  - :ref:`dict<what is a dictionary?>` is the :ref:`object<what is an object?>` for :ref:`dictionaries<what is a dictionary?>`
  - the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

    .. code-block:: shell
      :caption: terminal

      AssertionError: {} is an instance of <class 'dict'>

  - ``{}`` is the empty :ref:`dictionary<what is a dictionary?>`
  - ``set()`` is the empty set_

* I change the :ref:`assert method<test_dir_unittest_testcase>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 6-7

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            # self.assertNotIsInstance({}, dict)
            self.assertIsInstance({}, dict)


    # NOTES

  the test passes.

* I add an :ref:`instance test<how to test if something is an instance>` for ``{'key': 'value'}``

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 8-10

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            # self.assertNotIsInstance({}, dict)
            self.assertIsInstance({}, dict)
            self.assertNotIsInstance(
                {'key': 'value'}, dict
            )


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        {'key': 'value'} is an instance of <class 'dict'>

* I make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 8-9

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            # self.assertNotIsInstance({}, dict)
            self.assertIsInstance({}, dict)
            # self.assertNotIsInstance(
            self.assertIsInstance(
                {'key': 'value'}, dict
            )


    # NOTES

  the test passes.

* I add the last failing :ref:`instance test<how to test if something is an instance>` with :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 12

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            # self.assertNotIsInstance({}, dict)
            self.assertIsInstance({}, dict)
            # self.assertNotIsInstance(
            self.assertIsInstance(
                {'key': 'value'}, dict
            )
            self.assertIsInstance(None, dict)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: None is not an instance of <class 'dict'>

  because :ref:`None is NOT a dictionary<test_is_none_a_dictionary>`.

* I make the statement :ref:`True<test_what_is_true>` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62
    :emphasize-lines: 12-13

        def test_is_none_a_dictionary(self):
            # self.assertIsNone(dict())
            self.assertIsNotNone(dict())
            # self.assertIsNone({'key': 'value'})
            self.assertIsNotNone({'key': 'value'})
            # self.assertNotIsInstance({}, dict)
            self.assertIsInstance({}, dict)
            # self.assertNotIsInstance(
            self.assertIsInstance(
                {'key': 'value'}, dict
            )
            # self.assertIsInstance(None, dict)
            self.assertNotIsInstance(None, dict)


    # NOTES

  the test passes.

* I remove the commented lines from :ref:`test_is_none_a_dictionary`

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 62

        def test_is_none_a_dictionary(self):
            self.assertIsNotNone(dict())
            self.assertIsNotNone({'key': 'value'})
            self.assertIsInstance({}, dict)
            self.assertIsInstance(
                {'key': 'value'}, dict
            )
            self.assertNotIsInstance(None, dict)


    # NOTES

* I add the last comment

  .. code-block:: python
    :caption: none/tests/test_none.py
    :lineno-start: 72
    :emphasize-lines: 2

    # NOTES
    # None is NOT a dictionary
    # None is NOT a set
    # None is NOT a list
    # None is NOT a tuple
    # None is NOT a string
    # None is NOT a float
    # None is NOT an integer
    # None is NOT a boolean
    # None is None


    # Exceptions seen
    # AssertionError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_is_none_a_dictionary'

:ref:`None is NOT a dictionary<test_is_none_a_dictionary>`.

----

*********************************************************************************
sets vs dictionaries
*********************************************************************************

``{'key': 'value'}`` is a :ref:`dictionary<what is a dictionary?>` with ``:`` separating the :ref:`key<test_keys_of_a_dictionary>` on the left from the :ref:`value<test_values_of_a_dictionary>` on the right.

I can add more :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>` separating them with commas, for example

.. code-block:: python

  {
      'key': 'value',
      'another_key': 'another value',
      'one_more_key': 'one more value',
      'magic_key': 'magic value',
      'keyN': [0, 1, 2, 'n'],
  }

sets_ do NOT have key-value pairs.

.. code-block:: python

  {
      0, 1, 2, 'n',
      'value',
      'another value',
      'one more value',
      'magic value',
  }

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_none.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``none``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    .../pumping_python

  I am back in the ``pumping_python`` directory_.

----

*********************************************************************************
review
*********************************************************************************

* I used :ref:`assertIsInstance<test_assertIs_instance>` and :ref:`assertNotIsInstance<test_assertNotIsInstance>` to show that :ref:`None<what is None?>` is not an :ref:`instance<how to test if something is an instance>` of the other :ref:`basic types<basic objects>`.

* I used two new :ref:`assert methods<test_dir_unittest_testcase>` for :ref:`None<what is None?>`:

  * :ref:`assertIsNotNone<another way to test if something is NOT None>` which raises :ref:`AssertionError<what causes AssertionError?>` if the thing in parentheses is :ref:`None<what is None?>`.
  * :ref:`assertIsNone<another way to test if something is None>` which raises :ref:`AssertionError<what causes AssertionError?>` if the thing in parentheses is NOT :ref:`None<what is None?>`.

:ref:`How many questions can you answer after going through this chapter?<questions about None>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<None (the simplest object): tests>`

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

----

Would you like to use :ref:`assertIsNotNone<another way to test if something is NOT None>` and :ref:`assertIsNone<another way to test if something is None>` to test these projects?

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../../exceptions/AssertionError/AssertionError_w_none
  ../../functions/functions_w_none

:ref:`Would you like to use the assertIsNotNone and assertIsNone methods with the assertion_error project?<test AssertionError with None>`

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
