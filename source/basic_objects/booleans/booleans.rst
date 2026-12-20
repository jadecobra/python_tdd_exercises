.. meta::
  :description: What are booleans in Python? Beginner TDD chapter (project booleans, uv init, pytest-watcher) that divides basic objects into False and True groups with unittest. Builds test_what_is_false and test_what_is_true (bool and int instances; not float/tuple/str/list/set/dict; assertIs identity; bool() then assertFalse/assertTrue). Tests falsiness and truthiness for None, integers (-1, 0, 1), floats (-0.1, 0.0, 0.1), strings, tuples, lists, sets, and dictionaries — discovering 0 == False, 0.0 == False, and 1 == True while none of them is the False or True object (assertIsNot). Refactors repeated checks into assert_is_falsy, assert_is_truthy, and assert_is_not_the_same_as_false_or_true. Introduces assertFalse and assertTrue raise-by-negation. Real errors: AssertionError False != True, unexpectedly identical: False, True is not false, False is not true, 0 == False, 1 == True. Next: makePythonTdd automatically and truth table. Part of Jacob Itegboje's Pumping Python series.
  :keywords: Jacob Itegboje, Pumping Python, what are booleans, python True False, bool built-in, python truthiness, python falsiness, assertTrue, assertFalse, assertIs, assertIsNot, assertIsInstance, assertNotIsInstance, bool and int, False value is 0, True value is 1, 0 is not False, 0.0 is not False, 1 is not True, None falsy, empty string falsy, empty dict falsy, assert_is_falsy, assert_is_truthy, assert_is_not_the_same_as_false_or_true, TDD booleans, red green refactor, uv run pytest-watcher, test_what_is_false, test_what_is_true, test_is_none_falsy_or_truthy, Pumping Python basic objects

.. include:: ../../links.rst

.. _bool: https://docs.python.org/3/library/functions.html#bool
.. _bool class: bool_
.. _bool built-in function: bool_
.. _booleans: bool_
.. _assertFalse: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertFalse
.. _assertFalse method: assertFalse_
.. _assertTrue: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertTrue
.. _assertTrue method: assertTrue_
.. _unittest.TestCase.assertFalse: assertFalse_
.. _unittest.TestCase.assertTrue: assertTrue_
.. _True: https://docs.python.org/3/library/constants.html?highlight=true#True
.. _False: https://docs.python.org/3/library/constants.html?highlight=true#False

#################################################################################
what are booleans?
#################################################################################

----

Imagine we divide the universe in two and the options are things that are the True_ group and the False_ group. These are the booleans_: True_ and False_.

I used :ref:`assertIs<test_assertIs>` and :ref:`assertIsNot<test_assertIsNot>` in :ref:`test_assertion_error_w_false` and :ref:`test_assertion_error_w_true` in the :ref:`assertion_error project<what is an assertion?>`, where I saw that

* :ref:`False is NOT None<test_assertion_error_w_false>` and :ref:`False is NOT equal to None<test_assertion_error_w_equality>`
* :ref:`True is NOT None<test_assertion_error_w_true>` and :ref:`True is NOT equal to None<test_assertion_error_w_equality>`
* :ref:`None is None<test_assertion_error_w_none>` and :ref:`None is equal to None<test_assertion_error_w_equality>`

I want to test what groups Python_ places the :ref:`objects<what is an object?>` seen so far (:ref:`None<what is None?>`, integers_, floats_, strings_, tuples_, :ref:`lists<what is a list?>`, sets_ and :ref:`dictionaries<what is a dictionary?>`). Which do you think will be in the :ref:`False<test_what_is_false>` group or the :ref:`True<test_what_is_true>` group?

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :linenos:
  :lines: 1-18

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 20
  :lines: 20-32

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 34
  :lines: 34-43

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 45
  :lines: 45-51

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 53
  :lines: 53-69

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 71
  :lines: 71-81

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 83
  :lines: 83-89

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 91
  :lines: 91-101

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 104
  :lines: 104-116

.. literalinclude:: ../../code/booleans/test_booleans.py
  :caption: booleans/tests/test_booleans.py
  :language: python
  :lineno-start: 117
  :lines: 117-

*********************************************************************************
questions about Booleans
*********************************************************************************

Questions to think about as we divide :ref:`Python's basic objects<basic objects>` into :ref:`False<test_what_is_false>` and :ref:`True<test_what_is_true>`

* :ref:`what is False?<test_what_is_false>`
* :ref:`what is True?<test_what_is_true>`
* :ref:`Is None grouped as False or True?<test_is_none_falsy_or_truthy>`
* :ref:`Is an integer grouped as False or True?<test_is_an_integer_falsy_or_truthy>`
* :ref:`Is a float grouped as False or True?<test_is_a_float_falsy_or_truthy>`
* :ref:`Is a string grouped as False or True?<test_is_a_string_falsy_or_truthy>`
* :ref:`Is a tuple grouped as False or True?<test_is_a_tuple_falsy_or_truthy>`
* :ref:`Is a list grouped as False or True?<test_is_a_list_falsy_or_truthy>`
* :ref:`Is a set grouped as False or True?<test_is_a_set_falsy_or_truthy>`
* :ref:`Is a dictionary grouped as False or True?<test_is_a_dictionary_falsy_or_truthy>`

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``booleans``
* I open a terminal_
* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init booleans

* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd booleans

* I `make a directory`_ for the tests

  .. code-block:: shell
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

        touch tests/test_booleans.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_booleans.py

* I open ``test_booleans.py``

* I add :ref:`the first failing test<test_failure>` to ``test_booleans.py``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :linenos:
    :emphasize-lines: 1, 4, 6-7

    import unittest


    class TestBooleans(unittest.TestCase):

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

* I add the new files_ and folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'setup project'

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
    _______________ TestBooleans.test_failure ________________

    self = <tests.test_booleans.TestBooleans testMethod=test_failure>

        def test_failure(self):
    >       self.assertEqual(False, True)
    E       AssertionError: False != True

    tests/test_booleans.py:7: AssertionError
    ================ short test summary info =================
    FAILED tests/test_booleans.py::TestBooleans::test_failure - AssertionError: False != True
    =================== 1 failed in X.YZs ====================

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``test_booleans.py``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 4
    :emphasize-lines: 7-8
    :emphasize-text: AssertionError

    class TestBooleans(unittest.TestCase):

        def test_failure(self):
            self.assertEqual(False, True)


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 2-3

        def test_failure(self):
            # self.assertEqual(False, True)
            self.assertEqual(False, False)


    # Exceptions seen

  the test passes.

----

*********************************************************************************
test_what_is_false
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I remove :ref:`test_failure`
* I add :ref:`test_what_is_false` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 4
    :emphasize-lines: 3-4

    class TestBooleans(unittest.TestCase):

        def test_what_is_false(self):
            self.assertNotIsInstance(False, bool)


    # Exceptions seen
    # AssertionError

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is an instance
                    of <class 'bool'>

  this was also in :ref:`test_is_none_a_boolean`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertNotIsInstance<test_assertNotIsInstance>` to the :ref:`assertIsInstance method<test_assertIs_instance>`

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 6
  :emphasize-lines: 2-3

      def test_what_is_false(self):
          # self.assertNotIsInstance(False, bool)
          self.assertIsInstance(False, bool)


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 6-7

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)


    # NOTES
    # False is a boolean


    # Exceptions seen
    # AssertionError

  also from :ref:`test_is_none_a_boolean`.

* :ref:`test_when_year_of_birth_is_not_an_integer` showed me that :ref:`False<test_what_is_false>` is an integer_. I add an :ref:`assertion<what is an assertion?>` for it

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 4

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            self.assertNotIsInstance(False, int)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False
        is an instance of <class 'int'>

  in Python_, False_ is a :ref:`boolean<what are booleans?>` and an integer_.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 12
    :emphasize-lines: 2

    # NOTES
    # False is an integer
    # False is a boolean


    # Exceptions seen
    # AssertionError

* I change :ref:`assertNotIsInstance<test_assertNotIsInstance>` to :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 4-5

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(False, int)
            self.assertIsInstance(False, int)


    # NOTES

  the test passes.

----

*********************************************************************************
how to test if something is an instance of more than one object
*********************************************************************************

The :ref:`instance methods<how to test if something is an instance>` can take a tuple_ of :ref:`objects<what is an object?>`.

* I put :ref:`bool<what are booleans?>` and int_ together

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 6

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(False, int)
            self.assertIsInstance(False, int)
            self.assertNotIsInstance(False, (bool, int))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is an instance
                    of <class 'bool'>

* I change :ref:`assertNotIsInstance<test_assertNotIsInstance>` to :ref:`assertIsInstance<test_assertIs_instance>` for ``(False, (bool, int))``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 6-7

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(False, int)
            self.assertIsInstance(False, int)
            # self.assertNotIsInstance(False, (bool, int))
            self.assertIsInstance(False, (bool, int))


    # NOTES

  the test passes.

* I comment out the first :ref:`assertions<what is an assertion?>` since they are covered by the new one

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 6
    :emphasize-lines: 3, 5

        def test_what_is_false(self):
            # self.assertNotIsInstance(False, bool)
            # self.assertIsInstance(False, bool)
            # self.assertNotIsInstance(False, int)
            # self.assertIsInstance(False, int)
            # self.assertNotIsInstance(False, (bool, int))
            self.assertIsInstance(False, (bool, int))


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a float_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 11
    :emphasize-lines: 3

            # self.assertNotIsInstance(False, (bool, int))
            self.assertIsInstance(False, (bool, int))
            self.assertIsInstance(False, float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an
                    instance of <class 'float'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, float)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 11
    :emphasize-lines: 3-4

            # self.assertNotIsInstance(False, (bool, int))
            self.assertIsInstance(False, (bool, int))
            # self.assertIsInstance(False, float)
            self.assertNotIsInstance(False, float)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a string_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 13
    :emphasize-lines: 3

            # self.assertIsInstance(False, float)
            self.assertNotIsInstance(False, float)
            self.assertIsInstance(False, str)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of <class 'str'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, str)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 13
    :emphasize-lines: 3-4

            # self.assertIsInstance(False, float)
            self.assertNotIsInstance(False, float)
            # self.assertIsInstance(False, str)
            self.assertNotIsInstance(False, str)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a tuple_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 15
    :emphasize-lines: 3

            # self.assertIsInstance(False, str)
            self.assertNotIsInstance(False, str)
            self.assertIsInstance(False, tuple)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of <class 'tuple'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, tuple)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 15
    :emphasize-lines: 3-4

            # self.assertIsInstance(False, str)
            self.assertNotIsInstance(False, str)
            # self.assertIsInstance(False, tuple)
            self.assertNotIsInstance(False, tuple)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 17
    :emphasize-lines: 3

            # self.assertIsInstance(False, tuple)
            self.assertNotIsInstance(False, tuple)
            self.assertIsInstance(False, list)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of <class 'list'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, list)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 17
    :emphasize-lines: 3-4

            # self.assertIsInstance(False, tuple)
            self.assertNotIsInstance(False, tuple)
            # self.assertIsInstance(False, list)
            self.assertNotIsInstance(False, list)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a set_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 19
    :emphasize-lines: 3

            # self.assertIsInstance(False, list)
            self.assertNotIsInstance(False, list)
            self.assertIsInstance(False, set)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of <class 'set'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, set)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 19
    :emphasize-lines: 3-4

            # self.assertIsInstance(False, list)
            self.assertNotIsInstance(False, list)
            # self.assertIsInstance(False, set)
            self.assertNotIsInstance(False, set)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if :ref:`False<test_what_is_false>` is a :ref:`dictionary<what is a dictionary?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 21
    :emphasize-lines: 3

            # self.assertIsInstance(False, set)
            self.assertNotIsInstance(False, set)
            self.assertIsInstance(False, dict)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of <class 'dict'>

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>` for ``(False, dict)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 21
    :emphasize-lines: 3-4

            # self.assertIsInstance(False, set)
            self.assertNotIsInstance(False, set)
            # self.assertIsInstance(False, dict)
            self.assertNotIsInstance(False, dict)


    # NOTES

  the test passes.

* I use a tuple_ with float_, str_, tuple_, :ref:`list<what is a list?>`, set_ and :ref:`dict<what is a dictionary?>` with a :ref:`call<how to call a function with input>` to :ref:`assertIsInstance<test_assertIs_instance>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 24
    :emphasize-lines: 2-8

            self.assertNotIsInstance(False, dict)
            self.assertIsInstance(
                False,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: False is not an instance
                    of any of (
                        <class 'float'>, <class 'tuple'>,
                        <class 'str'>, <class 'list'>,
                        <class 'set'>, <class 'dict'>
                    )

* I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 24
    :emphasize-lines: 2-3

            self.assertNotIsInstance(False, dict)
            # self.assertIsInstance(
            self.assertNotIsInstance(
                False,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )


    # NOTES

  the test passes.

* I use the :ref:`assertIsNot method<test_assertIsNot>` like I did in :ref:`test_assertion_error_w_false`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 26
    :emphasize-lines: 8

            self.assertNotIsInstance(
                False,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            self.assertIsNot(False, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: False

  because :ref:`False is False<test_what_is_false>`.

* I change :ref:`assertIsNot<test_assertIsNot>` to :ref:`assertIs<test_assertIs>` for ``(False, False)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 26
    :emphasize-lines: 8-9

            self.assertNotIsInstance(
                False,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            # self.assertIsNot(False, False)
            self.assertIs(False, False)


    # NOTES

  the test passes. I know this from :ref:`test_assertion_error_w_false`.

----

*********************************************************************************
how to test if something is grouped as False
*********************************************************************************

I can test if Python_ groups an :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>` with the `bool built-in function`_ from `The Python Standard Library`_. It returns :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>` for the :ref:`object<what is an object?>` given in parentheses.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` with a call to bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 33
    :emphasize-lines: 3

            # self.assertIsNot(False, False)
            self.assertIs(False, False)
            self.assertIsNot(bool(False), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: False

  because this happens when ``assertIsNot(bool(False), False)`` runs

  .. code-block:: python

    assertIsNot(bool(False), False)
    assertIsNot(False      , False)

  - which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`False<test_what_is_false>`, which is the result of ``bool(False)`` is :ref:`False<test_what_is_false>`.
  - ``bool(anything)`` returns :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>` for the thing in parentheses.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 38
    :emphasize-lines: 2

    # NOTES
    # False is False
    # False is an integer
    # False is a boolean


    # Exceptions seen
    # AssertionError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertIsNot<test_assertIsNot>` to :ref:`assertIs<test_assertIs>` to make the statement :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 33
  :emphasize-lines: 3-4

          # self.assertIsNot(False, False)
          self.assertIs(False, False)
          # self.assertIsNot(bool(False), False)
          self.assertIs(bool(False), False)


  # NOTES

the test passes because ``bool(False)`` is equal to :ref:`False<test_what_is_false>`.

----

*********************************************************************************
another way to test if something is grouped as False
*********************************************************************************

----

The :ref:`unittest.TestCase class<test_dir_unittest_testcase>` has a :ref:`method<what is a method?>` I can use to test if the result of calling the `bool built-in function`_ with an :ref:`object<what is an object?>` is :ref:`False<test_what_is_false>` - assertFalse_.

.. code-block:: python

  assertFalse(an_object)

which is like

.. code-block:: python

  assertIs(bool(an_object), False)

it raises :ref:`AssertionError<what causes AssertionError?>` if the :ref:`object<what is an object?>` in parentheses is grouped as :ref:`True<test_what_is_true>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add :ref:`assertFalse<another way to test if something is grouped as False>` to the test

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 35
    :emphasize-lines: 3

            # self.assertIsNot(bool(False), False)
            self.assertIs(bool(False), False)
            self.assertFalse(bool(True))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because this happens when ``assertFalse(bool(True))`` runs

  .. code-block:: python

    assertFalse(bool(True))
    assertFalse(True)

  which raises :ref:`AssertionError<what causes AssertionError?>` since the result of ``bool(True)`` is :ref:`True<test_what_is_true>`, not :ref:`False<test_what_is_false>`.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40
    :emphasize-lines: 2

    # NOTES
    # True is NOT False
    # False is False
    # False is an integer
    # False is a boolean

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the parentheses

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 35
  :emphasize-lines: 3-4

          # self.assertIsNot(bool(False), False)
          self.assertIs(bool(False), False)
          # self.assertFalse(bool(True))
          self.assertFalse(bool(False))


  # NOTES

the test passes because ``bool(False)`` is :ref:`False<test_what_is_false>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I can skip bool_ and get the same result. I add another :ref:`call<how to call a function with input>` to the `assertFalse method`_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 37
    :emphasize-lines: 3

            # self.assertFalse(bool(True))
            self.assertFalse(bool(False))
            self.assertFalse(True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because ``bool(True)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the parentheses

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 37
    :emphasize-lines: 3-4

            # self.assertFalse(bool(True))
            self.assertFalse(bool(False))
            # self.assertFalse(True)
            self.assertFalse(False)


    # NOTES

  the test passes because ``bool(False)`` is :ref:`False<test_what_is_false>`.

  The `assertFalse method`_ raises :ref:`AssertionError<what causes AssertionError?>` if the result of a :ref:`call<how to call a function with input>` to the `bool built-in function`_ with an :ref:`object<what is an object?>` is :ref:`True<test_what_is_true>`.

* I remove the commented lines and single :ref:`instance tests<how to test if something is an instance>` for float_, str_, tuple_, :ref:`list<what is a list?>`, set_ and :ref:`dict<what is a dictionary?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 4

    class TestBooleans(unittest.TestCase):

        def test_what_is_false(self):
            self.assertIsInstance(False, (bool, int))
            self.assertNotIsInstance(
                False,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            self.assertIs(False, False)
            self.assertIs(bool(False), False)
            self.assertFalse(bool(False))
            self.assertFalse(False)


    # NOTES

* I open a new terminal_ then make sure I am in the ``booleans`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd booleans

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_what_is_false'

* :ref:`False is a boolean<test_what_is_false>`.
* ``assertFalse(an_object)`` is like ``assertIs(bool(an_object), False)``, with less words.


----

*********************************************************************************
test_what_is_true
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add :ref:`test_what_is_true` with :ref:`assertNotIsInstance<test_assertNotIsInstance>`

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 17
  :emphasize-lines: 4-5

          self.assertFalse(bool(False))
          self.assertFalse(False)

      def test_what_is_true(self):
          self.assertNotIsInstance(True, (bool, int))


  # NOTES

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: shell
  :caption: terminal

  AssertionError: True is an instance
                  of <class 'bool'>

this was also in :ref:`test_is_none_a_boolean`, without the tuple_ of :ref:`objects<what is an object?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertNotIsInstance<test_assertNotIsInstance>` to the :ref:`assertIsInstance method<test_assertIs_instance>`

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 18
  :emphasize-lines: 4-5

            self.assertFalse(False)

        def test_what_is_true(self):
            # self.assertNotIsInstance(True, (bool, int))
            self.assertIsInstance(True, (bool, int))


    # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add comments

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 25
    :emphasize-lines: 2-3

    # NOTES
    # True is an integer
    # True is a boolean
    # True is NOT False
    # False is False
    # False is an integer
    # False is a boolean


    # Exceptions seen
    # AssertionError

  in Python_, True_ is a :ref:`boolean<what are booleans?>` and an integer_.

* I add a :ref:`call<how to call a function with input>` to :ref:`assertIsInstance<test_assertIs_instance>` with a tuple_ that has float_, str_, tuple_, :ref:`list<what is a list?>`, set_ and :ref:`dict<what is a dictionary?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 22
    :emphasize-lines: 2-8

            self.assertIsInstance(True, (bool, int))
            self.assertIsInstance(
                True,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: True is not an instance
                    of any of (
                        <class 'float'>, <class 'tuple'>,
                        <class 'str'>, <class 'list'>,
                        <class 'set'>, <class 'dict'>
                    )

* I change :ref:`assertIsInstance<test_assertIs_instance>` to the :ref:`assertNotIsInstance method<test_assertNotIsInstance>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 22
    :emphasize-lines: 2-3

            self.assertIsInstance(True, (bool, int))
            # self.assertIsInstance(
            self.assertNotIsInstance(
                True,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )


    # NOTES

  the test passes.

* I use the :ref:`assertIsNot method<test_assertIsNot>` like I did in :ref:`test_assertion_error_w_true`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 24
    :emphasize-lines: 8

            self.assertNotIsInstance(
                True,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            self.assertIsNot(True, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: True

  because :ref:`True is True<test_what_is_true>`.

* I change :ref:`assertIsNot<test_assertIsNot>` to :ref:`assertIs<test_assertIs>` for ``(True, True)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 24
    :emphasize-lines: 8-9

            self.assertNotIsInstance(
                True,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            # self.assertIsNot(True, True)
            self.assertIs(True, True)


    # NOTES

  the test passes. I know this from :ref:`test_assertion_error_w_true`.

----

*********************************************************************************
how to test if something is grouped as True
*********************************************************************************

I can test if Python_ groups an :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>` with the `bool built-in function`_ since it returns :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>` for the :ref:`object<what is an object?>` given in parentheses.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` with a call to bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 31
    :emphasize-lines: 3

            # self.assertIsNot(True, True)
            self.assertIs(True, True)
            self.assertIsNot(bool(True), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: True

  because this happens when ``assertIsNot(bool(True), True)`` runs

  .. code-block:: python

    assertIsNot(bool(True), True)
    assertIsNot(True      , True)

  - which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`True<test_what_is_true>`, which is the result of ``bool(True)`` is :ref:`True<test_what_is_true>`.
  - ``bool(anything)`` returns :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>` for the thing in parentheses.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 36
    :emphasize-lines: 2

    # NOTES
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False
    # False is False
    # False is an integer
    # False is a boolean

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNot<test_assertIsNot>` to :ref:`assertIs<test_assertIs>`

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 31
  :emphasize-lines: 3-4

          # self.assertIsNot(True, True)
          self.assertIs(True, True)
          # self.assertIsNot(bool(True), True)
          self.assertIs(bool(True), True)


  # NOTES

the test passes because ``bool(True)`` is :ref:`True<test_what_is_true>`.

----

*********************************************************************************
another way to test if something is grouped as True
*********************************************************************************

----

The :ref:`unittest.TestCase class<test_dir_unittest_testcase>` has a :ref:`method<what is a method?>` I can use to test if the result of calling the `bool built-in function`_ with an :ref:`object<what is an object?>` is :ref:`True<test_what_is_true>` - assertTrue_.

.. code-block:: python

  assertTrue(an_object)

which is like

.. code-block:: python

  assertIs(bool(an_object), True)

it raises :ref:`AssertionError<what causes AssertionError?>` if the :ref:`object<what is an object?>` in parentheses is grouped as :ref:`False<test_what_is_false>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add :ref:`assertTrue<another way to test if something is grouped as True>` to the test

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 33
    :emphasize-lines: 3

            # self.assertIsNot(bool(True), True)
            self.assertIs(bool(True), True)
            self.assertTrue(bool(False))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because this happens when ``assertTrue(bool(False))`` runs

  .. code-block:: python

    assertTrue(bool(False))
    assertTrue(False)

  which raises :ref:`AssertionError<what causes AssertionError?>` since the result of ``bool(False)`` is :ref:`False<test_what_is_false>` not :ref:`True<test_what_is_true>`.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 38
    :emphasize-lines: 9

    # NOTES
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True


    # Exceptions seen
    # AssertionError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`False<test_what_is_false>` to :ref:`True<test_what_is_true>` in the parentheses

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 33
  :emphasize-lines: 3-4

          # self.assertIsNot(bool(True), True)
          self.assertIs(bool(True), True)
          # self.assertTrue(bool(False))
          self.assertTrue(bool(True))


  # NOTES

the test passes because ``bool(True)`` is :ref:`True<test_what_is_true>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`call<how to call a function with input>` to the `assertTrue method`_ without :ref:`bool<what are booleans?>` to show that I can skip it

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 35
    :emphasize-lines: 3

            # self.assertTrue(bool(False))
            self.assertTrue(bool(True))
            self.assertTrue(False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because ``bool(False)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`False<test_what_is_false>` to :ref:`True<test_what_is_true>` in the parentheses

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 35
    :emphasize-lines: 3-4

            # self.assertTrue(bool(False))
            self.assertTrue(bool(True))
            # self.assertTrue(False)
            self.assertTrue(True)


    # NOTES

  the test passes because ``bool(True)`` is :ref:`True<test_what_is_true>`.

  The `assertTrue method`_ raises :ref:`AssertionError<what causes AssertionError?>` if the result of a :ref:`call<how to call a function with input>` to the `bool built-in function`_ with an :ref:`object<what is an object?>` is :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_what_is_true`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 20

        def test_what_is_true(self):
            self.assertIsInstance(True, (bool, int))
            self.assertNotIsInstance(
                True,
                (
                    float, tuple, str,
                    list, set, dict,
                )
            )
            self.assertIs(True, True)
            self.assertIs(bool(True), True)
            self.assertTrue(bool(True))
            self.assertTrue(True)


    # NOTES

* I add a git_ commit message in the other terminal

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_what_is_true'

:ref:`True is a boolean<test_what_is_true>`.

----

*****************************************************************************************
test_is_none_falsy_or_truthy
*****************************************************************************************

Is :ref:`None<what is None?>` grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test to see if :ref:`None<what is None?>` is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 32
    :emphasize-lines: 3-4

            self.assertTrue(True)

        def test_is_none_falsy_or_truthy(self):
            self.assertEqual(None, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != False

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``None, False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 34
  :emphasize-lines: 2-3

      def test_is_none_falsy_or_truthy(self):
          # self.assertEqual(None, False)
          self.assertNotEqual(None, False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if :ref:`None<what is None?>` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34
    :emphasize-lines: 4

        def test_is_none_falsy_or_truthy(self):
            # self.assertEqual(None, False)
            self.assertNotEqual(None, False)
            self.assertIs(None, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``None, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34
    :emphasize-lines: 4-5

        def test_is_none_falsy_or_truthy(self):
            # self.assertEqual(None, False)
            self.assertNotEqual(None, False)
            # self.assertIs(None, False)
            self.assertIsNot(None, False)


    # NOTES

  the test passes because :ref:`None is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if :ref:`None<test_what_is_none>` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 37
    :emphasize-lines: 3

            # self.assertIs(None, False)
            self.assertIsNot(None, False)
            self.assertEqual(None, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``None, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 37
    :emphasize-lines: 3-4

            # self.assertIs(None, False)
            self.assertIsNot(None, False)
            # self.assertEqual(None, True)
            self.assertNotEqual(None, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if :ref:`None<what is None?>` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 39
    :emphasize-lines: 3

            # self.assertEqual(None, True)
            self.assertNotEqual(None, True)
            self.assertIs(None, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``None, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 39
    :emphasize-lines: 3-4

            # self.assertEqual(None, True)
            self.assertNotEqual(None, True)
            # self.assertIs(None, True)
            self.assertIsNot(None, True)


    # NOTES

  the test passes because :ref:`None is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(None)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 41
    :emphasize-lines: 3

            # self.assertIs(None, True)
            self.assertIsNot(None, True)
            self.assertTrue(bool(None))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(None)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(None)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 41
    :emphasize-lines: 3-4

            # self.assertIs(None, True)
            self.assertIsNot(None, True)
            # self.assertTrue(bool(None))
            self.assertFalse(bool(None))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 47
    :emphasize-lines: 6

    # NOTES
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False
    # bool(None) is False
    # False is False

* I add an :ref:`assertion<what is an assertion?>` for :ref:`None<what is None?>` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 43
    :emphasize-lines: 3

            # self.assertTrue(bool(None))
            self.assertFalse(bool(None))
            self.assertTrue(None)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None is not true

  A reminder of :ref:`test_assertion_error_w_true`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for :ref:`None<what is None?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 43
    :emphasize-lines: 3-4

            # self.assertTrue(bool(None))
            self.assertFalse(bool(None))
            # self.assertTrue(None)
            self.assertFalse(None)


    # NOTES

  the test passes because the result of ``bool(None)`` is :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_none_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34

        def test_is_none_falsy_or_truthy(self):
            self.assertNotEqual(None, False)
            self.assertIsNot(None, False)
            self.assertNotEqual(None, True)
            self.assertIsNot(None, True)
            self.assertFalse(bool(None))
            self.assertFalse(None)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_none_falsy_or_truthy'

* :ref:`False is not None<test_assertion_error_w_none>`.
* :ref:`None is not False<test_assertion_error_w_false>`
* :ref:`None is grouped as False<test_is_none_falsy_or_truthy>`.

----

*********************************************************************************
test_is_an_integer_falsy_or_truthy
*********************************************************************************

Is an integer_ grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if an integer_ (a whole number without decimals) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40
    :emphasize-lines: 3-4

            self.assertFalse(None)

        def test_is_an_integer_falsy_or_truthy(self):
            self.assertEqual(-1, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 != False

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``-1, False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 42
  :emphasize-lines: 2-3

      def test_is_an_integer_falsy_or_truthy(self):
          # self.assertEqual(-1, False)
          self.assertNotEqual(-1, False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if a negative integer_ is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 4

        def test_is_an_integer_falsy_or_truthy(self):
            # self.assertEqual(-1, False)
            self.assertNotEqual(-1, False)
            self.assertIs(-1, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``-1, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 4-5

        def test_is_an_integer_falsy_or_truthy(self):
            # self.assertEqual(-1, False)
            self.assertNotEqual(-1, False)
            # self.assertIs(-1, False)
            self.assertIsNot(-1, False)


    # NOTES

  the test passes because :ref:`an integer is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if a negative integer_ is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 45
    :emphasize-lines: 3

            # self.assertIs(-1, False)
            self.assertIsNot(-1, False)
            self.assertEqual(-1, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``-1, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 45
    :emphasize-lines: 3-4

            # self.assertIs(-1, False)
            self.assertIsNot(-1, False)
            # self.assertEqual(-1, True)
            self.assertNotEqual(-1, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a negative integer_ is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 47
    :emphasize-lines: 3

            # self.assertEqual(-1, True)
            self.assertNotEqual(-1, True)
            self.assertIs(-1, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``-1, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 47
    :emphasize-lines: 3-4

            # self.assertEqual(-1, True)
            self.assertNotEqual(-1, True)
            # self.assertIs(-1, True)
            self.assertIsNot(-1, True)


    # NOTES

  the test passes because :ref:`an integer is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(-1)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 49
    :emphasize-lines: 3

            # self.assertIs(-1, True)
            self.assertIsNot(-1, True)
            self.assertFalse(bool(-1))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  this means the result of ``bool(-1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(-1)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 49
    :emphasize-lines: 3-4

            # self.assertIs(-1, True)
            self.assertIsNot(-1, True)
            # self.assertFalse(bool(-1))
            self.assertTrue(bool(-1))


    # NOTES

  - the test passes.
  - I use ``-1`` for all the integers_ (whole numbers without decimals) that are smaller than ``0``.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 55
    :emphasize-lines: 2

    # NOTES
    # bool(-1) is True
    # True is True
    # True is an integer

* I add an :ref:`assertion<what is an assertion?>` for ``-1`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 51
    :emphasize-lines: 3

            # self.assertFalse(bool(-1))
            self.assertTrue(bool(-1))
            self.assertFalse(-1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not false

  because the result of ``bool(-1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``-1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 51
    :emphasize-lines: 3-4

            # self.assertFalse(bool(-1))
            self.assertTrue(bool(-1))
            # self.assertFalse(-1)
            self.assertTrue(-1)


    # NOTES

  - The test passes because the result of ``bool(-1)`` is :ref:`True<test_what_is_true>`.
  - A negative integer_ is grouped as :ref:`True<test_what_is_true>`.

* I add a :ref:`variable<what is a variable?>` for ``-1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 2

        def test_is_an_integer_falsy_or_truthy(self):
            a_negative_integer = -1
            # self.assertEqual(-1, False)

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``-1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 4-5, 7-8

        def test_is_an_integer_falsy_or_truthy(self):
            a_negative_integer = -1
            # self.assertEqual(-1, False)
            # self.assertNotEqual(-1, False)
            self.assertNotEqual(a_negative_integer, False)
            # self.assertIs(-1, False)
            # self.assertIsNot(-1, False)
            self.assertIsNot(a_negative_integer, False)

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 50
    :emphasize-lines: 2-3, 5-6

            # self.assertEqual(-1, True)
            # self.assertNotEqual(-1, True)
            self.assertNotEqual(a_negative_integer, True)
            # self.assertIs(-1, True)
            # self.assertIsNot(-1, True)
            self.assertIsNot(a_negative_integer, True)

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 57
    :emphasize-lines: 2-3, 5-6

            # self.assertFalse(bool(-1))
            # self.assertTrue(bool(-1))
            self.assertTrue(bool(a_negative_integer))
            # self.assertFalse(-1)
            # self.assertTrue(-1)
            self.assertTrue(a_negative_integer)


    # NOTES

  the test is still green.

* I remove the commented lines from :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42

        def test_is_an_integer_falsy_or_truthy(self):
            a_negative_integer = -1
            self.assertNotEqual(a_negative_integer, False)
            self.assertIsNot(a_negative_integer, False)
            self.assertNotEqual(a_negative_integer, True)
            self.assertIsNot(a_negative_integer, True)
            self.assertTrue(bool(a_negative_integer))
            self.assertTrue(a_negative_integer)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if ``0`` is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 49
    :emphasize-lines: 3

            self.assertTrue(a_negative_integer)

            self.assertNotEqual(0, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 == False

  a reminder that :ref:`False is an integer<test_what_is_false>`, the test also shows that the value of :ref:`False<test_what_is_false>` is ``0``.

* I change :ref:`assertNotEqual<test_assertNotEqual>` to :ref:`assertEqual<test_assertEqual>` for ``0, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 49
    :emphasize-lines: 3-4

            self.assertTrue(a_negative_integer)

            # self.assertNotEqual(0, False)
            self.assertEqual(0, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if ``0`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 51
    :emphasize-lines: 3

            # self.assertNotEqual(0, False)
            self.assertEqual(0, False)
            self.assertIs(0, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``0, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 51
    :emphasize-lines: 3-4

            # self.assertNotEqual(0, False)
            self.assertEqual(0, False)
            # self.assertIs(0, False)
            self.assertIsNot(0, False)


    # NOTES

  the test passes because :ref:`an integer is not the same object as False<test_assertion_error_w_false>`. This is another example of :ref:`how is and equal are different<test_assertion_error_w_is_vs_equal>`

* I add an :ref:`assertion<what is an assertion?>` to see if ``0`` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 53
    :emphasize-lines: 3

            # self.assertIs(0, False)
            self.assertIsNot(0, False)
            self.assertEqual(0, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``0, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 53
    :emphasize-lines: 3-4

            # self.assertIs(0, False)
            self.assertIsNot(0, False)
            # self.assertEqual(0, True)
            self.assertNotEqual(0, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if ``0`` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 55
    :emphasize-lines: 3

            # self.assertEqual(0, True)
            self.assertNotEqual(0, True)
            self.assertIs(0, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``0, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 55
    :emphasize-lines: 3-4

            # self.assertEqual(0, True)
            self.assertNotEqual(0, True)
            # self.assertIs(0, True)
            self.assertIsNot(0, True)


    # NOTES

  the test passes because :ref:`an integer is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` with bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 57
    :emphasize-lines: 3

            # self.assertIs(0, True)
            self.assertIsNot(0, True)
            self.assertTrue(bool(0))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(0)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(0)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 57
    :emphasize-lines: 3-4

            # self.assertIs(0, True)
            self.assertIsNot(0, True)
            # self.assertTrue(bool(0))
            self.assertFalse(bool(0))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 63
    :emphasize-lines: 7

    # NOTES
    # bool(-1) is True
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False
    # bool(0) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True

* I add an :ref:`assertion<what is an assertion?>` for ``0`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 59
    :emphasize-lines: 3

            # self.assertTrue(bool(0))
            self.assertFalse(bool(0))
            self.assertTrue(0)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 is not true

  because the result of ``bool(0)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``0``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 59
    :emphasize-lines: 3-4

            # self.assertTrue(bool(0))
            self.assertFalse(bool(0))
            # self.assertTrue(0)
            self.assertFalse(0)


    # NOTES

  the test passes because the result of ``bool(0)`` is :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 49

            self.assertTrue(a_negative_integer)

            self.assertEqual(0, False)
            self.assertIsNot(0, False)
            self.assertNotEqual(0, True)
            self.assertIsNot(0, True)
            self.assertFalse(bool(0))
            self.assertFalse(0)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if ``1`` is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 56
    :emphasize-lines: 3

            self.assertFalse(0)

            self.assertEqual(1, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``1, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 56
    :emphasize-lines: 3-4

            self.assertFalse(0)

            # self.assertEqual(1, False)
            self.assertNotEqual(1, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to see if ``1`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 58
    :emphasize-lines: 3

            # self.assertEqual(1, False)
            self.assertNotEqual(1, False)
            self.assertIs(1, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``1, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 58
    :emphasize-lines: 3-4

            # self.assertEqual(1, False)
            self.assertNotEqual(1, False)
            # self.assertIs(1, False)
            self.assertIsNot(1, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to see if ``1`` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 60
    :emphasize-lines: 3

            # self.assertIs(1, False)
            self.assertIsNot(1, False)
            self.assertNotEqual(1, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 == True

  a reminder that :ref:`True is an integer<test_what_is_true>` and its value is ``1``.

* I change :ref:`assertNotEqual<test_assertNotEqual>` to :ref:`assertEqual<test_assertEqual>` for ``1, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 60
    :emphasize-lines: 3-4

            # self.assertIs(1, False)
            self.assertIsNot(1, False)
            # self.assertNotEqual(1, True)
            self.assertEqual(1, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if ``1`` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 62
    :emphasize-lines: 3

            # self.assertNotEqual(1, True)
            self.assertEqual(1, True)
            self.assertIs(1, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``1, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 62
    :emphasize-lines: 3-4

            # self.assertNotEqual(1, True)
            self.assertEqual(1, True)
            # self.assertIs(1, True)
            self.assertIsNot(1, True)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` with bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 64
    :emphasize-lines: 3

            # self.assertIs(1, True)
            self.assertIsNot(1, True)
            self.assertFalse(bool(1))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  - because the result of ``bool(1)`` is :ref:`True<test_what_is_true>`.
  - I use ``1`` for all the integers_ (whole numbers without decimals) that are bigger than ``0``.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(1)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 64
    :emphasize-lines: 3-4

            # self.assertIs(1, True)
            self.assertIsNot(1, True)
            # self.assertFalse(bool(1))
            self.assertTrue(bool(1))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 70
    :emphasize-lines: 2

    # NOTES
    # bool(1) is True
    # bool(-1) is True
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False
    # bool(0) is False

* I add an :ref:`assertion<what is an assertion?>` for ``1`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 66
    :emphasize-lines: 3

            # self.assertFalse(bool(1))
            self.assertTrue(bool(1))
            self.assertFalse(1)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 is not false

  because the result of ``bool(1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 66
    :emphasize-lines: 3-4

            # self.assertFalse(bool(1))
            self.assertTrue(bool(1))
            # self.assertFalse(1)
            self.assertTrue(1)


    # NOTES

  - The test passes because the result of ``bool(1)`` is :ref:`True<test_what_is_true>`.
  - A positive integer_ is grouped as :ref:`True<test_what_is_true>`.

* I add a :ref:`variable<what is a variable?>` for ``1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 56
    :emphasize-lines: 3

            self.assertFalse(0)

            a_positive_integer = 1
            # self.assertEqual(1, False)

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``1`` for the other statements and keep ``self.assertEqual(1, True)`` since it shows the exact value of :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 58
    :emphasize-lines: 3-4, 6-7

            a_positive_integer = 1
            # self.assertEqual(1, False)
            # self.assertNotEqual(1, False)
            self.assertNotEqual(a_positive_integer, False)
            # self.assertIs(1, False)
            # self.assertIsNot(1, False)
            self.assertIsNot(a_positive_integer, False)

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 65
    :emphasize-lines: 4-5

            # self.assertNotEqual(1, True)
            self.assertEqual(1, True)
            # self.assertIs(1, True)
            # self.assertIsNot(1, True)
            self.assertIsNot(a_positive_integer, True)

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 70
    :emphasize-lines: 2-3, 5-6

            # self.assertFalse(bool(1))
            # self.assertTrue(bool(1))
            self.assertTrue(bool(a_positive_integer))
            # self.assertFalse(1)
            # self.assertTrue(1)
            self.assertTrue(a_positive_integer)


    # NOTES

  the test is still green.

* I remove the commented lines from :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 58

            a_positive_integer = 1
            self.assertNotEqual(a_positive_integer, False)
            self.assertIsNot(a_positive_integer, False)
            self.assertEqual(1, True)
            self.assertIsNot(a_positive_integer, True)
            self.assertTrue(bool(a_positive_integer))
            self.assertTrue(a_positive_integer)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_an_integer_falsy_or_truthy'

* :ref:`0 is grouped as False. Positive and Negative Integers are grouped as True<test_is_an_integer_falsy_or_truthy>`.
* :ref:`False is equal to 0<test_is_an_integer_falsy_or_truthy>`.
* :ref:`True is equal to 1<test_is_an_integer_falsy_or_truthy>`.

----

*********************************************************************************
test_is_a_float_falsy_or_truthy
*********************************************************************************

Is a float_ grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a float_ (a binary floating point decimal number) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 64
    :emphasize-lines: 3-5

            self.assertTrue(a_positive_integer)

        def test_is_a_float_falsy_or_truthy(self):
            a_negative_float = -0.1
            self.assertEqual(a_negative_float, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 != False

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_negative_float, False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 66
  :emphasize-lines: 3-4

      def test_is_a_float_falsy_or_truthy(self):
          a_negative_float = -0.1
          # self.assertEqual(a_negative_float, False)
          self.assertNotEqual(a_negative_float, False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if a negative float_ is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 68
    :emphasize-lines: 3

            # self.assertEqual(a_negative_float, False)
            self.assertNotEqual(a_negative_float, False)
            self.assertIs(a_negative_float, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_negative_float, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 68
    :emphasize-lines: 3-4

            # self.assertEqual(a_negative_float, False)
            self.assertNotEqual(a_negative_float, False)
            # self.assertIs(a_negative_float, False)
            self.assertIsNot(a_negative_float, False)


    # NOTES

  the test passes because :ref:`a float is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if a negative float_ is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 70
    :emphasize-lines: 3

            # self.assertIs(a_negative_float, False)
            self.assertIsNot(a_negative_float, False)
            self.assertEqual(a_negative_float, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_negative_float, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 70
    :emphasize-lines: 3-4

            # self.assertIs(a_negative_float, False)
            self.assertIsNot(a_negative_float, False)
            # self.assertEqual(a_negative_float, True)
            self.assertNotEqual(a_negative_float, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a negative float_ is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 72
    :emphasize-lines: 3

            # self.assertEqual(a_negative_float, True)
            self.assertNotEqual(a_negative_float, True)
            self.assertIs(a_negative_float, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_negative_float, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 72
    :emphasize-lines: 3-4

            # self.assertEqual(a_negative_float, True)
            self.assertNotEqual(a_negative_float, True)
            # self.assertIs(a_negative_float, True)
            self.assertIsNot(a_negative_float, True)


    # NOTES

  the test passes because :ref:`a float is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_negative_float)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 74
    :emphasize-lines: 3

            # self.assertIs(a_negative_float, True)
            self.assertIsNot(a_negative_float, True)
            self.assertFalse(bool(a_negative_float))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  this means the result of ``bool(-0.1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(a_negative_float)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 74
    :emphasize-lines: 3-4

            # self.assertIs(a_negative_float, True)
            self.assertIsNot(a_negative_float, True)
            # self.assertFalse(bool(a_negative_float))
            self.assertTrue(bool(a_negative_float))


    # NOTES

  - the test passes.
  - I use ``-0.1`` for all the floats_ (binary floating point decimal numbers) that are smaller than ``0.0``.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 80
    :emphasize-lines: 2

    # NOTES
    # bool(-0.1) is True
    # bool(1) is True
    # bool(-1) is True

* I add an :ref:`assertion<what is an assertion?>` for ``a_negative_float`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 76
    :emphasize-lines: 3

            # self.assertFalse(bool(a_negative_float))
            self.assertTrue(bool(a_negative_float))
            self.assertFalse(a_negative_float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -0.1 is not false

  because the result of ``bool(-0.1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``a_negative_float``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 76
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_negative_float))
            self.assertTrue(bool(a_negative_float))
            # self.assertFalse(a_negative_float)
            self.assertTrue(a_negative_float)


    # NOTES

  - The test passes because the result of ``bool(-0.1)`` is :ref:`True<test_what_is_true>`.
  - A negative float_ is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 66

        def test_is_a_float_falsy_or_truthy(self):
            a_negative_float = -0.1
            self.assertNotEqual(a_negative_float, False)
            self.assertIsNot(a_negative_float, False)
            self.assertNotEqual(a_negative_float, True)
            self.assertIsNot(a_negative_float, True)
            self.assertTrue(bool(a_negative_float))
            self.assertTrue(a_negative_float)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if ``0.0`` is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 73
    :emphasize-lines: 3

            self.assertTrue(a_negative_float)

            self.assertNotEqual(0.0, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 == False

  the test also shows that ``0.0`` is equal to :ref:`False<test_what_is_false>`, whose value is ``0``.

* I change :ref:`assertNotEqual<test_assertNotEqual>` to :ref:`assertEqual<test_assertEqual>` for ``0.0, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 73
    :emphasize-lines: 3-4

            self.assertTrue(a_negative_float)

            # self.assertNotEqual(0.0, False)
            self.assertEqual(0.0, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if ``0.0`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 75
    :emphasize-lines: 3

            # self.assertNotEqual(0.0, False)
            self.assertEqual(0.0, False)
            self.assertIs(0.0, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``0.0, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 75
    :emphasize-lines: 3-4

            # self.assertNotEqual(0.0, False)
            self.assertEqual(0.0, False)
            # self.assertIs(0.0, False)
            self.assertIsNot(0.0, False)


    # NOTES

  the test passes because :ref:`a float is not the same object as False<test_assertion_error_w_false>`. This is another example of :ref:`how is and equal are different<test_assertion_error_w_is_vs_equal>`

* I add an :ref:`assertion<what is an assertion?>` to see if ``0.0`` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 77
    :emphasize-lines: 3

            # self.assertIs(0.0, False)
            self.assertIsNot(0.0, False)
            self.assertEqual(0.0, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``0.0, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 77
    :emphasize-lines: 3-4

            # self.assertIs(0.0, False)
            self.assertIsNot(0.0, False)
            # self.assertEqual(0.0, True)
            self.assertNotEqual(0.0, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if ``0.0`` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 79
    :emphasize-lines: 3

            # self.assertEqual(0.0, True)
            self.assertNotEqual(0.0, True)
            self.assertIs(0.0, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``0.0, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 79
    :emphasize-lines: 3-4

            # self.assertEqual(0.0, True)
            self.assertNotEqual(0.0, True)
            # self.assertIs(0.0, True)
            self.assertIsNot(0.0, True)


    # NOTES

  the test passes because :ref:`a float is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(0.0)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 81
    :emphasize-lines: 3

            # self.assertIs(0.0, True)
            self.assertIsNot(0.0, True)
            self.assertTrue(bool(0.0))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(0.0)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(0.0)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 81
    :emphasize-lines: 3-4

            # self.assertIs(0.0, True)
            self.assertIsNot(0.0, True)
            # self.assertTrue(bool(0.0))
            self.assertFalse(bool(0.0))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 94
    :emphasize-lines: 2

    # True is NOT False
    # bool(0.0) is False
    # bool(0) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True


* I add an :ref:`assertion<what is an assertion?>` for ``0.0`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 83
    :emphasize-lines: 3

            # self.assertTrue(bool(0.0))
            self.assertFalse(bool(0.0))
            self.assertTrue(0.0)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 is not true

  because the result of ``bool(0.0)`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``0.0``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 83
    :emphasize-lines: 3-4

            # self.assertTrue(bool(0.0))
            self.assertFalse(bool(0.0))
            # self.assertTrue(0.0)
            self.assertFalse(0.0)


    # NOTES

  the test passes because the result of ``bool(0.0)`` is :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 73

            self.assertTrue(a_negative_float)

            self.assertEqual(0.0, False)
            self.assertIsNot(0.0, False)
            self.assertNotEqual(0.0, True)
            self.assertIsNot(0.0, True)
            self.assertFalse(bool(0.0))
            self.assertFalse(0.0)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a float_ bigger than ``0.0`` is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 80
    :emphasize-lines: 3-4

            self.assertFalse(0.0)

            a_positive_float = 0.1
            self.assertEqual(a_positive_float, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_positive_float, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 80
    :emphasize-lines: 4-5

            self.assertFalse(0.0)

            a_positive_float = 0.1
            # self.assertEqual(a_positive_float, False)
            self.assertNotEqual(a_positive_float, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to see if ``a_positive_float`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 82
    :emphasize-lines: 4

            a_positive_float = 0.1
            # self.assertEqual(a_positive_float, False)
            self.assertNotEqual(a_positive_float, False)
            self.assertIs(a_positive_float, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_positive_float, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 82
    :emphasize-lines: 4-5

            a_positive_float = 0.1
            # self.assertEqual(a_positive_float, False)
            self.assertNotEqual(a_positive_float, False)
            # self.assertIs(a_positive_float, False)
            self.assertIsNot(a_positive_float, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to see if ``0.1`` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 85
    :emphasize-lines: 3

            # self.assertIs(a_positive_float, False)
            self.assertIsNot(a_positive_float, False)
            self.assertEqual(a_positive_float, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_positive_float, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 85
    :emphasize-lines: 3-4

            # self.assertIs(a_positive_float, False)
            self.assertIsNot(a_positive_float, False)
            # self.assertEqual(a_positive_float, True)
            self.assertNotEqual(a_positive_float, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if ``a_positive_float`` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 87
    :emphasize-lines: 3

            # self.assertEqual(a_positive_float, True)
            self.assertNotEqual(a_positive_float, True)
            self.assertIs(a_positive_float, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_positive_float, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 87
    :emphasize-lines: 3-4

            # self.assertEqual(a_positive_float, True)
            self.assertNotEqual(a_positive_float, True)
            # self.assertIs(a_positive_float, True)
            self.assertIsNot(a_positive_float, True)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_positive_float)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 89
    :emphasize-lines: 3

            # self.assertIs(a_positive_float, True)
            self.assertIsNot(a_positive_float, True)
            self.assertFalse(bool(a_positive_float))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  - because the result of ``bool(0.1)`` is :ref:`True<test_what_is_true>`.
  - I use ``0.1`` for all the floats_ (binary floating point decimal numbers) that are bigger than ``0.0``.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(a_positive_float)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 89
    :emphasize-lines: 3-4

            # self.assertIs(a_positive_float, True)
            self.assertIsNot(a_positive_float, True)
            # self.assertFalse(bool(a_positive_float))
            self.assertTrue(bool(a_positive_float))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 95
    :emphasize-lines: 2

    # NOTES
    # bool(0.1) is True
    # bool(-0.1) is True
    # bool(1) is True

* I add an :ref:`assertion<what is an assertion?>` for ``a_positive_float`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 91
    :emphasize-lines: 3

            # self.assertFalse(bool(a_positive_float))
            self.assertTrue(bool(a_positive_float))
            self.assertFalse(a_positive_float)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.1 is not false

  because the result of ``bool(0.1)`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``0.1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 91
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_positive_float))
            self.assertTrue(bool(a_positive_float))
            # self.assertFalse(a_positive_float)
            self.assertTrue(a_positive_float)


    # NOTES

  - The test passes because the result of ``bool(0.1)`` is :ref:`True<test_what_is_true>`.
  - A positive float_ is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 82

            a_positive_float = 0.1
            self.assertNotEqual(a_positive_float, False)
            self.assertIsNot(a_positive_float, False)
            self.assertNotEqual(a_positive_float, True)
            self.assertIsNot(a_positive_float, True)
            self.assertTrue(bool(a_positive_float))
            self.assertTrue(a_positive_float)


    # NOTES

* I make the comments for ``# bool(0.1) is True``, ``# bool(-0.1) is True``, ``# bool(1) is True``, ``# bool(-1) is True``, ``# bool(0.0) is False`` and ``# bool(0) is False`` simpler because floats_ and integers_ are numbers and :ref:`0.0 is equal to 0<test_assertion_error_w_is_vs_equal>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 91
    :emphasize-lines: 2-3

    # NOTES
    # bool(a positive number) is True
    # bool(a negative number) is True
    # True is True
    # True is an integer
    # True is a boolean

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 97
    :emphasize-lines: 2

    # True is NOT False
    # bool(zero) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_float_falsy_or_truthy'

* :ref:`0.0 is grouped as False. Positive and Negative floats are grouped as True<test_is_a_float_falsy_or_truthy>`.
* :ref:`False is equal to 0<test_is_a_float_falsy_or_truthy>`.
* :ref:`True is equal to 1<test_is_a_float_falsy_or_truthy>`.

----


* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_float_falsy_or_truthy'

:ref:`'0.0' is grouped as False. Positive and Negative floats are grouped as True<test_is_a_float_falsy_or_truthy>`.

-----

*********************************************************************************
test_is_a_string_falsy_or_truthy
*********************************************************************************

Is a string_ grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a string_ (anything in :ref:`quotes`) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 88
    :emphasize-lines: 3-4

            self.assertTrue(a_positive_float)

        def test_is_a_string_falsy_or_truthy(self):
            self.assertEqual(str(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' != False

  because the empty string_ is not equal to :ref:`False<test_what_is_false>`

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``str(), False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 88
  :emphasize-lines: 4-5

          self.assertTrue(a_positive_float)

      def test_is_a_string_falsy_or_truthy(self):
          # self.assertEqual(str(), False)
          self.assertNotEqual(str(), False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----


* I add an :ref:`assertion<what is an assertion?>` for if ``str()`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 90
    :emphasize-lines: 4

        def test_is_a_string_falsy_or_truthy(self):
            # self.assertEqual(str(), False)
            self.assertNotEqual(str(), False)
            self.assertIs(str(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``str(), False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 90
    :emphasize-lines: 4-5

        def test_is_a_string_falsy_or_truthy(self):
            # self.assertEqual(str(), False)
            self.assertNotEqual(str(), False)
            # self.assertIs(str(), False)
            self.assertIsNot(str(), False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty string_ is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 93
    :emphasize-lines: 3

            # self.assertIs(str(), False)
            self.assertIsNot(str(), False)
            self.assertEqual(str(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``str(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 93
    :emphasize-lines: 3-4

            # self.assertIs(str(), False)
            self.assertIsNot(str(), False)
            # self.assertEqual(str(), True)
            self.assertNotEqual(str(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty string_ is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 95
    :emphasize-lines: 3

            # self.assertEqual(str(), True)
            self.assertNotEqual(str(), True)
            self.assertIs(str(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``str(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 95
    :emphasize-lines: 3-4

            # self.assertEqual(str(), True)
            self.assertNotEqual(str(), True)
            # self.assertIs(str(), True)
            self.assertIsNot(str(), True)


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` for ``bool(str())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 97
    :emphasize-lines: 3

            # self.assertIs(str(), True)
            self.assertIsNot(str(), True)
            self.assertTrue(bool(str()))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(str())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(str())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 97
    :emphasize-lines: 3-4

            # self.assertIs(str(), True)
            self.assertIsNot(str(), True)
            # self.assertTrue(bool(str()))
            self.assertFalse(bool(str()))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 109
    :emphasize-lines: 2

    # True is NOT False
    # bool(str()) is False
    # bool(zero) is False
    # bool(None) is False
    # False is False

* I add an :ref:`assertion<what is an assertion?>` for ``str()`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 99
    :emphasize-lines: 3

            # self.assertTrue(bool(str()))
            self.assertFalse(bool(str()))
            self.assertTrue(str())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: '' is not true

  - because the result of ``bool(str())`` which is ``bool('')`` is :ref:`False<test_what_is_false>`.
  - ``str()`` is another way to write the empty string_:

    * ``''`` - single :ref:`quotes`
    * ``""`` - double :ref:`quotes`
    * ``''''''`` - triple single :ref:`quotes`
    * ``""""""`` - triple double :ref:`quotes`

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``str()``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 99
    :emphasize-lines: 3-4

            # self.assertTrue(bool(str()))
            self.assertFalse(bool(str()))
            # self.assertTrue(str())
            self.assertFalse(str())


    # NOTES

  - The test passes because the result of ``bool(str())`` is :ref:`False<test_what_is_false>`.
  - The empty string_ is grouped as :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 90

        def test_is_a_string_falsy_or_truthy(self):
            self.assertNotEqual(str(), False)
            self.assertIsNot(str(), False)
            self.assertNotEqual(str(), True)
            self.assertIsNot(str(), True)
            self.assertFalse(bool(str()))
            self.assertFalse(str())


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a string_ with things is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 96
    :emphasize-lines: 3-4

            self.assertFalse(str())

            a_string = "string with things"
            self.assertEqual(a_string, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'string with things' != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_string, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 96
    :emphasize-lines: 4-5

            self.assertFalse(str())

            a_string = "string with things"
            # self.assertEqual(a_string, False)
            self.assertNotEqual(a_string, False)


    # NOTES

  the test passes.

* add an :ref:`assertion<what is an assertion?>` for if ``a_string`` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 98
    :emphasize-lines: 4

            a_string = "string with things"
            # self.assertEqual(a_string, False)
            self.assertNotEqual(a_string, False)
            self.assertIs(a_string, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'string with things' is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_string, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 98
    :emphasize-lines: 4-5

            a_string = "string with things"
            # self.assertEqual(a_string, False)
            self.assertNotEqual(a_string, False)
            # self.assertIs(a_string, False)
            self.assertIsNot(a_string, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if ``a_string`` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 101
    :emphasize-lines: 3

            # self.assertIs(a_string, False)
            self.assertIsNot(a_string, False)
            self.assertEqual(a_string, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'string with things' != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_string, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 101
    :emphasize-lines: 3-4

            # self.assertIs(a_string, False)
            self.assertIsNot(a_string, False)
            # self.assertEqual(a_string, True)
            self.assertNotEqual(a_string, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to see if ``a_string`` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 103
    :emphasize-lines: 3

            # self.assertEqual(a_string, True)
            self.assertNotEqual(a_string, True)
            self.assertIs(a_string, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'string with things' is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_string, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 103
    :emphasize-lines: 3-4

            # self.assertEqual(a_string, True)
            self.assertNotEqual(a_string, True)
            # self.assertIs(a_string, True)
            self.assertIsNot(a_string, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_string)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 105
    :emphasize-lines: 3

            # self.assertIs(a_string, True)
            self.assertIsNot(a_string, True)
            self.assertFalse(bool(a_string))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because the result of ``bool("string with things")`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(a_string)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 105
    :emphasize-lines: 3-4

            # self.assertIs(a_string, True)
            self.assertIsNot(a_string, True)
            # self.assertFalse(bool(a_string))
            self.assertTrue(bool(a_string))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 111
    :emphasize-lines: 2

    # NOTES
    # bool("string with things") is True
    # bool(a positive number) is True
    # bool(a negative number) is True
    # True is True

* I add an :ref:`assertion<what is an assertion?>` for ``a_string`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 107
    :emphasize-lines: 3

            # self.assertFalse(bool(a_string))
            self.assertTrue(bool(a_string))
            self.assertFalse(a_string)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'string with things' is not false

  because the result of ``bool("string with things")`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 107
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_string))
            self.assertTrue(bool(a_string))
            # self.assertFalse(a_string)
            self.assertTrue(a_string)


    # NOTES

  - The test passes because the result of ``bool("string with things")`` is :ref:`True<test_what_is_true>`.
  - A string_ with things is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 98

            a_string = "string with things"
            self.assertNotEqual(a_string, False)
            self.assertIsNot(a_string, False)
            self.assertNotEqual(a_string, True)
            self.assertIsNot(a_string, True)
            self.assertTrue(bool(a_string))
            self.assertTrue(a_string)


    # NOTES

* I change the new comments to make them clearer

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 107
    :emphasize-lines: 2

    # NOTES
    # bool(a string with things) is True
    # bool(a positive number) is True
    # bool(a negative number) is True
    # True is True
    # True is an integer
    # True is a boolean

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 114
    :emphasize-lines: 2

    # True is NOT False
    # bool(the empty string) is False
    # bool(zero) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_string_falsy_or_truthy'

:ref:`The empty string is grouped as False. A string with things is grouped as True<test_is_a_string_falsy_or_truthy>`.

-----

*********************************************************************************
test_is_a_tuple_falsy_or_truthy
*********************************************************************************

Is a tuple_ grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a tuple_ (anything in parentheses ``( )`` separated by a comma) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 104
    :emphasize-lines: 3-4

            self.assertTrue(a_string)

        def test_is_a_tuple_falsy_or_truthy(self):
            self.assertEqual(tuple(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () != False

  the empty tuple_ is not equal to :ref:`False<test_what_is_false>`

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``tuple(), False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 104
  :emphasize-lines: 4-5

          self.assertTrue(a_string)

      def test_is_a_tuple_falsy_or_truthy(self):
          # self.assertEqual(tuple(), False)
          self.assertNotEqual(tuple(), False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if the empty tuple_ is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 106
    :emphasize-lines: 4

        def test_is_a_tuple_falsy_or_truthy(self):
            # self.assertEqual(tuple(), False)
            self.assertNotEqual(tuple(), False)
            self.assertIs(tuple(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () is not False

  the empty tuple_ is not the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`.

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``tuple(), False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 106
    :emphasize-lines: 4-5

        def test_is_a_tuple_falsy_or_truthy(self):
            # self.assertEqual(tuple(), False)
            self.assertNotEqual(tuple(), False)
            # self.assertIs(tuple(), False)
            self.assertIsNot(tuple(), False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty tuple_ is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 109
    :emphasize-lines: 3

            # self.assertIs(tuple(), False)
            self.assertIsNot(tuple(), False)
            self.assertEqual(tuple(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``tuple(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 109
    :emphasize-lines: 3-4

            # self.assertIs(tuple(), False)
            self.assertIsNot(tuple(), False)
            # self.assertEqual(tuple(), True)
            self.assertNotEqual(tuple(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty tuple_ is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 111
    :emphasize-lines: 3

            # self.assertEqual(tuple(), True)
            self.assertNotEqual(tuple(), True)
            self.assertIs(tuple(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () is not True

  the empty tuple_ is not the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`.

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``tuple(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 111
    :emphasize-lines: 3-4

            # self.assertEqual(tuple(), True)
            self.assertNotEqual(tuple(), True)
            # self.assertIs(tuple(), True)
            self.assertIsNot(tuple(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(tuple())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 113
    :emphasize-lines: 3

            # self.assertIs(tuple(), True)
            self.assertIsNot(tuple(), True)
            self.assertTrue(bool(tuple()))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(tuple())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(tuple())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 113
    :emphasize-lines: 3-4

            # self.assertIs(tuple(), True)
            self.assertIsNot(tuple(), True)
            # self.assertTrue(bool(tuple()))
            self.assertFalse(bool(tuple()))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 126
    :emphasize-lines: 2

    # True is NOT False
    # bool(the empty tuple) is False
    # bool(the empty string) is False
    # bool(zero) is False

* I add an :ref:`assertion<what is an assertion?>` for ``tuple()`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 115
    :emphasize-lines: 3

            # self.assertTrue(bool(tuple()))
            self.assertFalse(bool(tuple()))
            self.assertTrue(tuple())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: () is not true

  - because the result of ``bool(tuple())`` which is ``bool(())`` is :ref:`False<test_what_is_false>`.
  - ``tuple()`` is another way to write ``()`` (the empty tuple_).

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 115
    :emphasize-lines: 3-4

            # self.assertTrue(bool(tuple()))
            self.assertFalse(bool(tuple()))
            # self.assertTrue(tuple())
            self.assertFalse(tuple())


    # NOTES

  - The test passes because the result of ``bool(tuple())`` is :ref:`False<test_what_is_false>`.
  - The empty tuple_ is grouped as :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 106

        def test_is_a_tuple_falsy_or_truthy(self):
            self.assertNotEqual(tuple(), False)
            self.assertIsNot(tuple(), False)
            self.assertNotEqual(tuple(), True)
            self.assertIsNot(tuple(), True)
            self.assertFalse(bool(tuple()))
            self.assertFalse(tuple())


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a tuple_ with things is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 112
    :emphasize-lines: 3

            self.assertFalse(tuple())

            a_tuple = (0, 1, 2, 'n')
            self.assertEqual(a_tuple, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_tuple, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 112
    :emphasize-lines: 3-4

            self.assertFalse(tuple())

            a_tuple = (0, 1, 2, 'n')
            # self.assertEqual(a_tuple, False)
            self.assertNotEqual(a_tuple, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if a tuple_ with things is the same :ref:`object<everything in Python is an object>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 114
    :emphasize-lines: 4

            a_tuple = (0, 1, 2, 'n')
            # self.assertEqual(a_tuple, False)
            self.assertNotEqual(a_tuple, False)
            self.assertIs(a_tuple, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_tuple, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 114
    :emphasize-lines: 4-5

            a_tuple = (0, 1, 2, 'n')
            # self.assertEqual(a_tuple, False)
            self.assertNotEqual(a_tuple, False)
            # self.assertIs(a_tuple, False)
            self.assertIsNot(a_tuple, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a tuple_ with things is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 117
    :emphasize-lines: 3

            # self.assertIs(a_tuple, False)
            self.assertIsNot(a_tuple, False)
            self.assertEqual(a_tuple, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_tuple, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 117
    :emphasize-lines: 3-4

            # self.assertIs(a_tuple, False)
            self.assertIsNot(a_tuple, False)
            # self.assertEqual(a_tuple, True)
            self.assertNotEqual(a_tuple, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to test if a tuple_ with things is the same :ref:`object<everything in Python is an object>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 119
    :emphasize-lines: 3

            # self.assertEqual(a_tuple, True)
            self.assertNotEqual(a_tuple, True)
            self.assertIs(a_tuple, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_tuple, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 119
    :emphasize-lines: 3-4

            # self.assertEqual(a_tuple, True)
            self.assertNotEqual(a_tuple, True)
            # self.assertIs(a_tuple, True)
            self.assertIsNot(a_tuple, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_tuple)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 121
    :emphasize-lines: 3

            # self.assertIs(a_tuple, True)
            self.assertIsNot(a_tuple, True)
            self.assertFalse(bool(a_tuple))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because the result of ``bool((0, 1, 2, 'n'))`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(a_tuple)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 121
    :emphasize-lines: 3-4

            # self.assertIs(a_tuple, True)
            self.assertIsNot(a_tuple, True)
            # self.assertFalse(bool(a_tuple))
            self.assertTrue(bool(a_tuple))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 127
    :emphasize-lines: 2

    # NOTES
    # bool(a tuple with things) is True
    # bool(a string with things) is True
    # bool(a positive number) is True

* I add an :ref:`assertion<what is an assertion?>` for a tuple_ with things without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 123
    :emphasize-lines: 3

            # self.assertFalse(bool(a_tuple))
            self.assertTrue(bool(a_tuple))
            self.assertFalse(a_tuple)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: (0, 1, 2, 'n') is not false

  because the result of ``bool((0, 1, 2, 'n'))`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``a_tuple``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start:  123
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_tuple))
            self.assertTrue(bool(a_tuple))
            # self.assertFalse(a_tuple)
            self.assertTrue(a_tuple)


    # NOTES

  - The test passes because the result of ``bool((0, 1, 2, 'n'))`` is :ref:`True<test_what_is_true>`.
  - A tuple_ with things is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 114

            a_tuple = (0, 1, 2, 'n')
            self.assertNotEqual(a_tuple, False)
            self.assertIsNot(a_tuple, False)
            self.assertNotEqual(a_tuple, True)
            self.assertIsNot(a_tuple, True)
            self.assertTrue(bool(a_tuple))
            self.assertTrue(a_tuple)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_tuple_falsy_or_truthy'

:ref:`The empty tuple is grouped as False. A tuple with things is grouped as True<test_is_a_tuple_falsy_or_truthy>`.

-----

*********************************************************************************
test_is_a_list_falsy_or_truthy
*********************************************************************************

Is a :ref:`list<what is a list?>` grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a :ref:`list<what is a list?>` (anything in square brackets ``[ ]``) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 120
    :emphasize-lines: 3-4

            self.assertTrue(a_tuple)

        def test_is_a_list_falsy_or_truthy(self):
            self.assertEqual(list(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] != False

  the empty :ref:`list<what is a list?>` is not equal to :ref:`False<test_what_is_false>`

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``list(), False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 120
  :emphasize-lines: 4-5

          self.assertTrue(a_tuple)

      def test_is_a_list_falsy_or_truthy(self):
          # self.assertEqual(list(), False)
          self.assertNotEqual(list(), False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`list<what is a list?>` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 122
    :emphasize-lines: 4

        def test_is_a_list_falsy_or_truthy(self):
            # self.assertEqual(list(), False)
            self.assertNotEqual(list(), False)
            self.assertIs(list(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] is not False

  the empty :ref:`list<what is a list?>` is not the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``list(), False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 122
    :emphasize-lines: 4-5

        def test_is_a_list_falsy_or_truthy(self):
            # self.assertEqual(list(), False)
            self.assertNotEqual(list(), False)
            # self.assertIs(list(), False)
            self.assertIsNot(list(), False)


    # NOTES

  the test passes because :ref:`a list is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`list<what is a list?>` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 125
    :emphasize-lines: 3

                # self.assertIs(list(), False)
                self.assertIsNot(list(), False)
                self.assertEqual(list(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] != True

  the empty :ref:`list<what is a list?>` is not equal to :ref:`True<test_what_is_true>`.

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``list(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 125
    :emphasize-lines: 3-4

            # self.assertIs(list(), False)
            self.assertIsNot(list(), False)
            # self.assertEqual(list(), True)
            self.assertNotEqual(list(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`list<what is a list?>` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 127
    :emphasize-lines: 3

            # self.assertEqual(list(), True)
            self.assertNotEqual(list(), True)
            self.assertIs(list(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] is not True

  the empty :ref:`list<what is a list?>` is not the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``list(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 127
    :emphasize-lines: 3-4

            # self.assertEqual(list(), True)
            self.assertNotEqual(list(), True)
            # self.assertIs(list(), True)
            self.assertIsNot(list(), True)


    # NOTES

  the test passes because :ref:`a list is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(list())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 129
    :emphasize-lines: 3

            # self.assertIs(list(), True)
            self.assertIsNot(list(), True)
            self.assertTrue(bool(list()))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(list())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(list())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 129
    :emphasize-lines: 3-4

            # self.assertIs(list(), True)
            self.assertIsNot(list(), True)
            # self.assertTrue(bool(list()))
            self.assertFalse(bool(list()))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 143
    :emphasize-lines: 2

    # True is NOT False
    # bool(the empty list) is False
    # bool(the empty tuple) is False
    # bool(the empty string) is False

* I add an :ref:`assertion<what is an assertion?>` for ``list()`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 131
    :emphasize-lines: 3

            # self.assertTrue(bool(list()))
            self.assertFalse(bool(list()))
            self.assertTrue(list())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [] is not true

  - because the result of ``bool(list())`` which is ``bool([])`` is :ref:`False<test_what_is_false>`.
  - ``list()`` is another way to write ``[]`` (the empty :ref:`list<what is a list?>`).

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``list()``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 131
    :emphasize-lines: 3-4

            # self.assertTrue(bool(list()))
            self.assertFalse(bool(list()))
            # self.assertTrue(list())
            self.assertFalse(list())


    # NOTES

  - The test passes because the result of ``bool(list())`` is :ref:`False<test_what_is_false>`.
  - The empty :ref:`list<what is a list?>` is grouped as :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 122

        def test_is_a_list_falsy_or_truthy(self):
            self.assertNotEqual(list(), False)
            self.assertIsNot(list(), False)
            self.assertNotEqual(list(), True)
            self.assertIsNot(list(), True)
            self.assertFalse(bool(list()))
            self.assertFalse(list())


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a :ref:`list<what is a list?>` with things is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 128
    :emphasize-lines: 3-4

            self.assertFalse(list())

            a_list = [0, 1, 2, 'n']
            self.assertEqual(a_list, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_list, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 128
    :emphasize-lines: 4-5

            self.assertFalse(list())

            a_list = [0, 1, 2, 'n']
            # self.assertEqual(a_list, False)
            self.assertNotEqual(a_list, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a :ref:`list<what is a list?>` with things is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 130
    :emphasize-lines: 4

            a_list = [0, 1, 2, 'n']
            # self.assertEqual(a_list, False)
            self.assertNotEqual(a_list, False)
            self.assertIs(a_list, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_list, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 130
    :emphasize-lines: 4-5

            a_list = [0, 1, 2, 'n']
            # self.assertEqual(a_list, False)
            self.assertNotEqual(a_list, False)
            # self.assertIs(a_list, False)
            self.assertIsNot(a_list, False)


    # NOTES

  the test passes because :ref:`a list is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` to test if a :ref:`list<what is a list?>` with things is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 133
    :emphasize-lines: 3

            # self.assertIs(a_list, False)
            self.assertIsNot(a_list, False)
            self.assertEqual(a_list, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_list, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 133
    :emphasize-lines: 3-4

            # self.assertIs(a_list, False)
            self.assertIsNot(a_list, False)
            # self.assertEqual(a_list, True)
            self.assertNotEqual(a_list, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a :ref:`list<what is a list?>` with things is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 135
    :emphasize-lines: 3

            # self.assertEqual(a_list, True)
            self.assertNotEqual(a_list, True)
            self.assertIs(a_list, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_list, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 135
    :emphasize-lines: 3-4

            # self.assertEqual(a_list, True)
            self.assertNotEqual(a_list, True)
            # self.assertIs(a_list, True)
            self.assertIsNot(a_list, True)


    # NOTES

  the test passes because :ref:`a list is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_list)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 137
    :emphasize-lines: 3

            # self.assertIs(a_list, True)
            self.assertIsNot(a_list, True)
            self.assertFalse(bool(a_list))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because the result of ``bool([0, 1, 2, 'n'])`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``(bool(a_list))``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 137
    :emphasize-lines: 3-4

            # self.assertIs(a_list, True)
            self.assertIsNot(a_list, True)
            # self.assertFalse(bool(a_list))
            self.assertTrue(bool(a_list))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 143
    :emphasize-lines: 2

    # NOTES
    # bool(a list with things) is True
    # bool(a tuple with things) is True
    # bool(a string with things) is True

* I add an :ref:`assertion<what is an assertion?>` for ``a_list`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 139
    :emphasize-lines: 3

            # self.assertFalse(bool(a_list))
            self.assertTrue(bool(a_list))
            self.assertFalse(a_list)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: [0, 1, 2, 'n'] is not false

  because the result of ``bool([0, 1, 2, 'n'])`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``a_list``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 139
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_list))
            self.assertTrue(bool(a_list))
            # self.assertFalse(a_list)
            self.assertTrue(a_list)


    # NOTES

  - The test passes because the result of ``bool([0, 1, 2, 'n'])`` is :ref:`True<test_what_is_true>`.
  - A :ref:`list<what is a list?>` with things is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 130

            a_list = [0, 1, 2, 'n']
            self.assertNotEqual(a_list, False)
            self.assertIsNot(a_list, False)
            self.assertNotEqual(a_list, True)
            self.assertIsNot(a_list, True)
            self.assertTrue(bool(a_list))
            self.assertTrue(a_list)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_list_falsy_or_truthy'

:ref:`The empty list is grouped as False. A list with things is grouped as True<test_is_a_list_falsy_or_truthy>`.

-----

*********************************************************************************
test_is_a_set_falsy_or_truthy
*********************************************************************************

Is a set_ grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a set_ (anything in curly braces that is not :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>` ``{ }``) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 136
    :emphasize-lines: 3-4

            self.assertTrue(a_list)

        def test_is_a_set_falsy_or_truthy(self):
            self.assertEqual(set(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() != False

  the empty set_ is not equal to :ref:`False<test_what_is_false>`

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``set(), False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 136
  :emphasize-lines: 4-5

          self.assertTrue(a_list)

      def test_is_a_set_falsy_or_truthy(self):
          # self.assertEqual(set(), False)
          self.assertNotEqual(set(), False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if the empty set_ is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 138
    :emphasize-lines: 4

        def test_is_a_set_falsy_or_truthy(self):
            # self.assertEqual(set(), False)
            self.assertNotEqual(set(), False)
            self.assertIs(set(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() is not False

  the empty set_ is not the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``set(), False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 138
    :emphasize-lines: 4-5

        def test_is_a_set_falsy_or_truthy(self):
            # self.assertEqual(set(), False)
            self.assertNotEqual(set(), False)
            # self.assertIs(set(), False)
            self.assertIsNot(set(), False)


    # NOTES

  the test passes because :ref:`a set is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if the empty set_ is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 141
    :emphasize-lines: 3

            # self.assertIs(set(), False)
            self.assertIsNot(set(), False)
            self.assertEqual(set(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() != True

  the empty set_ is not equal to :ref:`True<test_what_is_true>`.

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``set(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 141
    :emphasize-lines: 3-4

            # self.assertIs(set(), False)
            self.assertIsNot(set(), False)
            # self.assertEqual(set(), True)
            self.assertNotEqual(set(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty set_ is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 143
    :emphasize-lines: 3

            # self.assertEqual(set(), True)
            self.assertNotEqual(set(), True)
            self.assertIs(set(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() is not True

  the empty set_ is not the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``set(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 143
    :emphasize-lines: 3-4

            # self.assertEqual(set(), True)
            self.assertNotEqual(set(), True)
            # self.assertIs(set(), True)
            self.assertIsNot(set(), True)


    # NOTES

  the test passes because :ref:`a set is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(set())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 145
    :emphasize-lines: 3

            # self.assertIs(set(), True)
            self.assertIsNot(set(), True)
            self.assertTrue(bool(set()))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(set())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(set())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 145
    :emphasize-lines: 3-4

            # self.assertIs(set(), True)
            self.assertIsNot(set(), True)
            # self.assertTrue(bool(set()))
            self.assertFalse(bool(set()))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 160
    :emphasize-lines: 2

    # True is NOT False
    # bool(the empty set) is False
    # bool(the empty list) is False
    # bool(the empty tuple) is False

* I add an :ref:`assertion<what is an assertion?>` for ``set()`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 147
    :emphasize-lines: 3

            # self.assertTrue(bool(set()))
            self.assertFalse(bool(set()))
            self.assertTrue(set())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: set() is not true

  because the result of ``bool(set())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``set()``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 147
    :emphasize-lines: 3-4

            # self.assertTrue(bool(set()))
            self.assertFalse(bool(set()))
            # self.assertTrue(set())
            self.assertFalse(set())


    # NOTES

  - The test passes because the result of ``bool(set())`` is :ref:`False<test_what_is_false>`.
  - The empty set_ is grouped as :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 138

        def test_is_a_set_falsy_or_truthy(self):
            self.assertNotEqual(set(), False)
            self.assertIsNot(set(), False)
            self.assertNotEqual(set(), True)
            self.assertIsNot(set(), True)
            self.assertFalse(bool(set()))
            self.assertFalse(set())


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a set_ with things is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 144
    :emphasize-lines: 3-4

            self.assertFalse(set())

            a_set = {0, 1, 2, 'n'}
            self.assertEqual(a_set, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_set, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 144
    :emphasize-lines: 4-5

            self.assertFalse(set())

            a_set = {0, 1, 2, 'n'}
            # self.assertEqual(a_set, False)
            self.assertNotEqual(a_set, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a set_ with things is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 146
    :emphasize-lines: 4

            a_set = {0, 1, 2, 'n'}
            # self.assertEqual(a_set, False)
            self.assertNotEqual(a_set, False)
            self.assertIs(a_set, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_set, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 146
    :emphasize-lines: 4-5

            a_set = {0, 1, 2, 'n'}
            # self.assertEqual(a_set, False)
            self.assertNotEqual(a_set, False)
            # self.assertIs(a_set, False)
            self.assertIsNot(a_set, False)


    # NOTES

  the test passes because :ref:`a set is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` to test if a set_ with things is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 149
    :emphasize-lines: 3

            # self.assertIs(a_set, False)
            self.assertIsNot(a_set, False)
            self.assertEqual(a_set, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_set, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 149
    :emphasize-lines: 3-4

            # self.assertIs(a_set, False)
            self.assertIsNot(a_set, False)
            # self.assertEqual(a_set, True)
            self.assertNotEqual(a_set, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a set_ with things is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 151
    :emphasize-lines: 3

            # self.assertEqual(a_set, True)
            self.assertNotEqual(a_set, True)
            self.assertIs(a_set, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_set, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 151
    :emphasize-lines: 3-4

            # self.assertEqual(a_set, True)
            self.assertNotEqual(a_set, True)
            # self.assertIs(a_set, True)
            self.assertIsNot(a_set, True)


    # NOTES

  the test passes because :ref:`a set is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_set)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 153
    :emphasize-lines: 3

            # self.assertIs(a_set, True)
            self.assertIsNot(a_set, True)
            self.assertFalse(bool(a_set))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because the result of ``bool({0, 1, 2, 'n'})`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``(bool(a_set))``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 153
    :emphasize-lines: 3-4

            # self.assertIs(a_set, True)
            self.assertIsNot(a_set, True)
            # self.assertFalse(bool(a_set))
            self.assertTrue(bool(a_set))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 159
    :emphasize-lines: 2

    # NOTES
    # bool(a set with things) is True
    # bool(a list with things) is True
    # bool(a tuple with things) is True

* I add an :ref:`assertion<what is an assertion?>` for ``a_set`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 155
    :emphasize-lines: 3

            # self.assertFalse(bool(a_set))
            self.assertTrue(bool(a_set))
            self.assertFalse(a_set)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {0, 1, 2, 'n'} is not false

  because the result of ``bool({0, 1, 2, 'n'})`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``a_set``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 155
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_set))
            self.assertTrue(bool(a_set))
            # self.assertFalse(a_set)
            self.assertTrue(a_set)


    # NOTES

  - The test passes because the result of ``bool({0, 1, 2, 'n'})`` is :ref:`True<test_what_is_true>`.
  - A set_ with things is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 146

            a_set = {0, 1, 2, 'n'}
            self.assertNotEqual(a_set, False)
            self.assertIsNot(a_set, False)
            self.assertNotEqual(a_set, True)
            self.assertIsNot(a_set, True)
            self.assertTrue(bool(a_set))
            self.assertTrue(a_set)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_set_falsy_or_truthy'

:ref:`The empty set is grouped as False. A set with things is grouped as True<test_is_a_set_falsy_or_truthy>`.

-----

*********************************************************************************
test_is_a_dictionary_falsy_or_truthy
*********************************************************************************

Is a :ref:`dictionary<what is a dictionary?>` grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for if a :ref:`dictionary<what is a dictionary?>` (:ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>` separated by commas in curly braces ``{ }``) is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 152
    :emphasize-lines: 3-4

            self.assertTrue(a_set)

        def test_is_a_dictionary_falsy_or_truthy(self):
            self.assertEqual(dict(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} != False

  the empty :ref:`dictionary<what is a dictionary?>` is not equal to :ref:`False<test_what_is_false>`

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``dict(), False``

.. code-block:: python
  :caption: booleans/tests/test_booleans.py
  :lineno-start: 152
  :emphasize-lines: 4-5

          self.assertTrue(a_set)

      def test_is_a_dictionary_falsy_or_truthy(self):
          # self.assertEqual(dict(), False)
          self.assertNotEqual(dict(), False)


  # NOTES

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`dictionary<what is a dictionary?>` is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 154
    :emphasize-lines: 4

        def test_is_a_dictionary_falsy_or_truthy(self):
            # self.assertEqual(dict(), False)
            self.assertNotEqual(dict(), False)
            self.assertIs(dict(), False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} is not False

  the empty :ref:`dictionary<what is a dictionary?>` is not the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``dict(), False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 154
    :emphasize-lines: 4-5

        def test_is_a_dictionary_falsy_or_truthy(self):
            # self.assertEqual(dict(), False)
            self.assertNotEqual(dict(), False)
            # self.assertIs(dict(), False)
            self.assertIsNot(dict(), False)


    # NOTES

  the test passes because :ref:`a dictionary is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`dictionary<what is a dictionary?>` is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 157
    :emphasize-lines: 3

                # self.assertIs(dict(), False)
                self.assertIsNot(dict(), False)
                self.assertEqual(dict(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} != True

  the empty :ref:`dictionary<what is a dictionary?>` is not equal to :ref:`True<test_what_is_true>`.

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``dict(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 157
    :emphasize-lines: 3-4

            # self.assertIs(dict(), False)
            self.assertIsNot(dict(), False)
            # self.assertEqual(dict(), True)
            self.assertNotEqual(dict(), True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if the empty :ref:`dictionary<what is a dictionary?>` is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 159
    :emphasize-lines: 3

            # self.assertEqual(dict(), True)
            self.assertNotEqual(dict(), True)
            self.assertIs(dict(), True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} is not True

  the empty :ref:`dictionary<what is a dictionary?>` is not the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``dict(), True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 159
    :emphasize-lines: 3-4

            # self.assertEqual(dict(), True)
            self.assertNotEqual(dict(), True)
            # self.assertIs(dict(), True)
            self.assertIsNot(dict(), True)


    # NOTES

  the test passes because :ref:`a dictionary is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(dict())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 161
    :emphasize-lines: 3

            # self.assertIs(dict(), True)
            self.assertIsNot(dict(), True)
            self.assertTrue(bool(dict()))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

  because the result of ``bool(dict())`` is :ref:`False<test_what_is_false>`.

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(dict())``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 161
    :emphasize-lines: 3-4

            # self.assertIs(dict(), True)
            self.assertIsNot(dict(), True)
            # self.assertTrue(bool(dict()))
            self.assertFalse(bool(dict()))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 177
    :emphasize-lines: 2

    # True is NOT False
    # bool(the empty dictionary) is False
    # bool(the empty set) is False
    # bool(the empty list) is False
    # bool(the empty tuple) is False
    # bool(the empty string) is False
    # bool(zero) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # False is a boolean
    # False is NOT True

* I add an :ref:`assertion<what is an assertion?>` for ``dict()`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 163
    :emphasize-lines: 3

            # self.assertTrue(bool(dict()))
            self.assertFalse(bool(dict()))
            self.assertTrue(dict())


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {} is not true

  - because the result of ``bool(dict())`` which is ``bool({})`` is :ref:`False<test_what_is_false>`.
  - ``dict()`` is another way to write ``{}`` (the empty :ref:`dictionary<what is a dictionary?>`).

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``dict()``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 163
    :emphasize-lines: 3-4

            # self.assertTrue(bool(dict()))
            self.assertFalse(bool(dict()))
            # self.assertTrue(dict())
            self.assertFalse(dict())


    # NOTES

  - The test passes because the result of ``bool(dict())`` is :ref:`False<test_what_is_false>`.
  - The empty :ref:`dictionary<what is a dictionary?>` is grouped as :ref:`False<test_what_is_false>`.

* I remove the commented lines from :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 154

        def test_is_a_dictionary_falsy_or_truthy(self):
            self.assertNotEqual(dict(), False)
            self.assertIsNot(dict(), False)
            self.assertNotEqual(dict(), True)
            self.assertIsNot(dict(), True)
            self.assertFalse(bool(dict()))
            self.assertFalse(dict())


    # NOTES

* I add an :ref:`assertion<what is an assertion?>` to test if a :ref:`dictionary<what is a dictionary?>` with things is grouped as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 160
    :emphasize-lines: 3-4

            self.assertFalse(dict())

            a_dictionary = {'key': 'value'}
            self.assertEqual(a_dictionary, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} != False

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_dictionary, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 160
    :emphasize-lines: 4-5

            self.assertFalse(dict())

            a_dictionary = {'key': 'value'}
            # self.assertEqual(a_dictionary, False)
            self.assertNotEqual(a_dictionary, False)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a :ref:`dictionary<what is a dictionary?>` with things is the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 162
    :emphasize-lines: 4

            a_dictionary = {'key': 'value'}
            # self.assertEqual(a_dictionary, False)
            self.assertNotEqual(a_dictionary, False)
            self.assertIs(a_dictionary, False)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_dictionary, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 162
    :emphasize-lines: 4-5

            a_dictionary = {'key': 'value'}
            # self.assertEqual(a_dictionary, False)
            self.assertNotEqual(a_dictionary, False)
            # self.assertIs(a_dictionary, False)
            self.assertIsNot(a_dictionary, False)


    # NOTES

  the test passes because :ref:`a dictionary is not the same object as False<test_assertion_error_w_false>`.

* I add an :ref:`assertion<what is an assertion?>` to test if a :ref:`dictionary<what is a dictionary?>` with things is equal to :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 165
    :emphasize-lines: 3

            # self.assertIs(a_dictionary, False)
            self.assertIsNot(a_dictionary, False)
            self.assertEqual(a_dictionary, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``a_dictionary, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 165
    :emphasize-lines: 3-4

            # self.assertIs(a_dictionary, False)
            self.assertIsNot(a_dictionary, False)
            # self.assertEqual(a_dictionary, True)
            self.assertNotEqual(a_dictionary, True)


    # NOTES

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for if a :ref:`dictionary<what is a dictionary?>` with things is the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 167
    :emphasize-lines: 3

            # self.assertEqual(a_dictionary, True)
            self.assertNotEqual(a_dictionary, True)
            self.assertIs(a_dictionary, True)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``a_dictionary, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 167
    :emphasize-lines: 3-4

            # self.assertEqual(a_dictionary, True)
            self.assertNotEqual(a_dictionary, True)
            # self.assertIs(a_dictionary, True)
            self.assertIsNot(a_dictionary, True)


    # NOTES

  the test passes because :ref:`a dictionary is not the same object as True<test_assertion_error_w_true>`.

* I add an :ref:`assertion<what is an assertion?>` for ``bool(a_dictionary)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 169
    :emphasize-lines: 3

            # self.assertIs(a_dictionary, True)
            self.assertIsNot(a_dictionary, True)
            self.assertFalse(bool(a_dictionary))


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

  because the result of ``bool({'key': 'value'})`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``(bool(a_dictionary))``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 169
    :emphasize-lines: 3-4

            # self.assertIs(a_dictionary, True)
            self.assertIsNot(a_dictionary, True)
            # self.assertFalse(bool(a_dictionary))
            self.assertTrue(bool(a_dictionary))


    # NOTES

  the test passes.

* I add a comment

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 175
    :emphasize-lines: 2

    # NOTES
    # bool(a dictionary with things) is True
    # bool(a set with things) is True
    # bool(a list with things) is True
    # bool(a tuple with things) is True
    # bool(a string with things) is True
    # bool(a positive number) is True
    # bool(a negative number) is True
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False

* I add an :ref:`assertion<what is an assertion?>` for ``a_dictionary`` without bool_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 171
    :emphasize-lines: 3

            # self.assertFalse(bool(a_dictionary))
            self.assertTrue(bool(a_dictionary))
            self.assertFalse(a_dictionary)


    # NOTES

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {'key': 'value'} is not false

  because the result of ``bool({'key': 'value'})`` is :ref:`True<test_what_is_true>`.

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``a_dictionary``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 171
    :emphasize-lines: 3-4

            # self.assertFalse(bool(a_dictionary))
            self.assertTrue(bool(a_dictionary))
            # self.assertFalse(a_dictionary)
            self.assertTrue(a_dictionary)


    # NOTES

  - The test passes because the result of ``bool({'key': 'value'})`` is :ref:`True<test_what_is_true>`.
  - A :ref:`dictionary<what is a dictionary?>` with things is grouped as :ref:`True<test_what_is_true>`.

* I remove the commented lines from :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 162

            a_dictionary = {'key': 'value'}
            self.assertNotEqual(a_dictionary, False)
            self.assertIsNot(a_dictionary, False)
            self.assertNotEqual(a_dictionary, True)
            self.assertIsNot(a_dictionary, True)
            self.assertTrue(bool(a_dictionary))
            self.assertTrue(a_dictionary)


    # NOTES

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_is_a_dictionary_falsy_or_truthy'

:ref:`The empty dictionary is grouped as False. A dictionary with things is grouped as True<test_is_a_dictionary_falsy_or_truthy>`.

----

*********************************************************************************
extract assert_is_falsy method
*********************************************************************************

All the :ref:`objects<what is an object?>` had the same :ref:`assertions<what is an assertion?>` when testing if something is grouped as :ref:`False<test_what_is_false>`

.. code-block:: python

  self.assertNotEqual(an_object, False)
  self.assertIsNot(an_object, False)
  self.assertNotEqual(an_object, True)
  self.assertIsNot(an_object, True)
  self.assertFalse(bool(an_object))
  self.assertFalse(an_object)

I can make a :ref:`function<what is a function?>` to remove the repetition.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a :ref:`function<what is a function?>` to test if something is grouped as :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 20

        def test_what_is_true(self):
            self.assertIsInstance(True, (bool, int))
            ...

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 32
    :emphasize-lines: 3-9

            self.assertTrue(True)

        def assert_is_falsy(self, an_object):
            self.assertEqual(an_object, False)
            self.assertIs(an_object, False)
            self.assertEqual(an_object, True)
            self.assertIs(an_object, True)
            self.assertTrue(bool(an_object))
            self.assertTrue(an_object)

        def test_is_none_falsy_or_truthy(self):

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` in :ref:`test_is_none_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 2-8

        def test_is_none_falsy_or_truthy(self):
            # self.assertNotEqual(None, False)
            # self.assertIsNot(None, False)
            # self.assertNotEqual(None, True)
            # self.assertIsNot(None, True)
            # self.assertFalse(bool(None))
            # self.assertFalse(None)
            self.assert_is_falsy(None)

        def test_is_an_integer_falsy_or_truthy(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != False

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``an_object, False`` in the :ref:`assert_is_falsy method<extract assert_is_falsy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34
    :emphasize-lines: 2-3

        def assert_is_falsy(self, an_object):
            # self.assertEqual(an_object, False)
            self.assertNotEqual(an_object, False)
            self.assertIs(an_object, False)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``an_object, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 36
    :emphasize-lines: 2-3

        self.assertNotEqual(an_object, False)
        # self.assertIs(an_object, False)
        self.assertIsNot(an_object, False)
        self.assertEqual(an_object, True)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``an_object, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 38
    :emphasize-lines: 2-3

            self.assertIsNot(an_object, False)
            # self.assertEqual(an_object, True)
            self.assertNotEqual(an_object, True)
            self.assertIs(an_object, True)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``an_object, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40
    :emphasize-lines: 2-3

            self.assertNotEqual(an_object, True)
            # self.assertIs(an_object, True)
            self.assertIsNot(an_object, True)
            self.assertTrue(bool(an_object))

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not true

* I change :ref:`assertTrue<another way to test if something is grouped as True>` to :ref:`assertFalse<another way to test if something is grouped as False>` for ``bool(an_object)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 2-3

            self.assertIsNot(an_object, True)
            # self.assertTrue(bool(an_object))
            self.assertFalse(bool(an_object))
            self.assertTrue(an_object)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 44
    :emphasize-lines: 2-3

            self.assertFalse(bool(an_object))
            # self.assertTrue(an_object)
            self.assertFalse(an_object)

        def test_is_none_falsy_or_truthy(self):

  the test passes. The :ref:`assert_is_falsy method<extract assert_is_falsy method>` works.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from :ref:`assert_is_falsy<extract assert_is_falsy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34

        def assert_is_falsy(self, an_object):
            self.assertNotEqual(an_object, False)
            self.assertIsNot(an_object, False)
            self.assertNotEqual(an_object, True)
            self.assertIsNot(an_object, True)
            self.assertFalse(bool(an_object))
            self.assertFalse(an_object)

        def test_is_none_falsy_or_truthy(self):

* I remove the commented lines from :ref:`test_is_none_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42

        def test_is_none_falsy_or_truthy(self):
            self.assert_is_falsy(None)

        def test_is_an_integer_falsy_or_truthy(self):

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for ``0`` in :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 45

        def test_is_an_integer_falsy_or_truthy(self):
            a_negative_integer = -1
            ...

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 52
    :emphasize-lines: 9

            self.assertTrue(a_negative_integer)

            self.assertEqual(0, False)
            self.assertIsNot(0, False)
            self.assertNotEqual(0, True)
            self.assertIsNot(0, True)
            self.assertFalse(bool(0))
            self.assertFalse(0)
            self.assert_is_falsy(0)

            a_positive_integer = 1

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0 == False

  because the value of :ref:`False<test_what_is_false>` is ``0``.

* I remove the :ref:`call<how to call a function with input>` to the :ref:`assert_is_falsy method<extract assert_is_falsy method>` because I cannot use it for ``0``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 52

            self.assertTrue(a_negative_integer)

            self.assertEqual(0, False)
            self.assertIsNot(0, False)
            self.assertNotEqual(0, True)
            self.assertIsNot(0, True)
            self.assertFalse(bool(0))
            self.assertFalse(0)

            a_positive_integer = 1

  the test is green again.

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for ``0.0`` in :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 69

        def test_is_a_float_falsy_or_truthy(self):
            a_negative_float = -0.1
            ...

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 76
    :emphasize-lines: 9

            self.assertTrue(a_negative_float)

            self.assertEqual(0.0, False)
            self.assertIsNot(0.0, False)
            self.assertNotEqual(0.0, True)
            self.assertIsNot(0.0, True)
            self.assertFalse(bool(0.0))
            self.assertFalse(0.0)
            self.assert_is_falsy(0.0)

            a_positive_float = 0.1

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 == False

  because the value of :ref:`False<test_what_is_false>` is ``0`` which is equal to ``0.0``.

* I remove the :ref:`call<how to call a function with input>` to the :ref:`assert_is_falsy method<extract assert_is_falsy method>` because I cannot use it for ``0.0``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 76

            self.assertTrue(a_negative_float)

            self.assertEqual(0.0, False)
            self.assertIsNot(0.0, False)
            self.assertNotEqual(0.0, True)
            self.assertIsNot(0.0, True)
            self.assertFalse(bool(0.0))
            self.assertFalse(0.0)

            a_positive_float = 0.1

  green again.

* I add a comment about the value of :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 185
    :emphasize-lines: 2

    # True is NOT False
    # the value of False is 0
    # bool(the empty dictionary) is False
    # bool(the empty set) is False
    # bool(the empty list) is False
    # bool(the empty tuple) is False
    # bool(the empty string) is False
    # bool(zero) is False
    # bool(None) is False
    # False is False
    # False is an integer
    # the value of False is 0
    # False is a boolean
    # False is NOT True


    # Exceptions seen
    # AssertionError

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for the empty :ref:`dictionary<what is a dictionary?>` in :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 157
    :emphasize-lines: 2-8

        def test_is_a_dictionary_falsy_or_truthy(self):
            # self.assertNotEqual(dict(), False)
            # self.assertIsNot(dict(), False)
            # self.assertNotEqual(dict(), True)
            # self.assertIsNot(dict(), True)
            # self.assertFalse(bool(dict()))
            # self.assertFalse(dict())
            self.assert_is_falsy(dict())

            a_dictionary = {'key': 'value'}

  the test is still green.

* I remove the commented lines from :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 157

        def test_is_a_dictionary_falsy_or_truthy(self):
            self.assert_is_falsy(dict())

            a_dictionary = {'key': 'value'}

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for the empty set_ in :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 141
    :emphasize-lines: 2-8

        def test_is_a_set_falsy_or_truthy(self):
            # self.assertNotEqual(set(), False)
            # self.assertIsNot(set(), False)
            # self.assertNotEqual(set(), True)
            # self.assertIsNot(set(), True)
            # self.assertFalse(bool(set()))
            # self.assertFalse(set())
            self.assert_is_falsy(set())

            a_set = {0, 1, 2, 'n'}

  still green.

* I remove the commented lines from :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 141

        def test_is_a_set_falsy_or_truthy(self):
            self.assert_is_falsy(set())

            a_set = {0, 1, 2, 'n'}

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for the empty :ref:`list<what is a list?>` in :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 125
    :emphasize-lines: 2-8

        def test_is_a_list_falsy_or_truthy(self):
            # self.assertNotEqual(list(), False)
            # self.assertIsNot(list(), False)
            # self.assertNotEqual(list(), True)
            # self.assertIsNot(list(), True)
            # self.assertFalse(bool(list()))
            # self.assertFalse(list())
            self.assert_is_falsy(list())

            a_list = [0, 1, 2, 'n']

  still green.

* I remove the commented lines from :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 125

        def test_is_a_list_falsy_or_truthy(self):
            self.assert_is_falsy(list())

            a_list = [0, 1, 2, 'n']

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for the empty tuple_ in :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 109
    :emphasize-lines: 2-8

        def test_is_a_tuple_falsy_or_truthy(self):
            # self.assertNotEqual(tuple(), False)
            # self.assertIsNot(tuple(), False)
            # self.assertNotEqual(tuple(), True)
            # self.assertIsNot(tuple(), True)
            # self.assertFalse(bool(tuple()))
            # self.assertFalse(tuple())
            self.assert_is_falsy(tuple())

            a_tuple = (0, 1, 2, 'n')

  green.

* I remove the commented lines from :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 109

        def test_is_a_tuple_falsy_or_truthy(self):
            self.assert_is_falsy(tuple())

            a_tuple = (0, 1, 2, 'n')

* I use the :ref:`assert_is_falsy method<extract assert_is_falsy method>` for the empty string_ in :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 93
    :emphasize-lines: 2-8

        def test_is_a_string_falsy_or_truthy(self):
            # self.assertNotEqual(str(), False)
            # self.assertIsNot(str(), False)
            # self.assertNotEqual(str(), True)
            # self.assertIsNot(str(), True)
            # self.assertFalse(bool(str()))
            # self.assertFalse(str())
            self.assert_is_falsy(str())

            a_string = "string with things"

  green.

* I remove the commented lines from :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 93

        def test_is_a_string_falsy_or_truthy(self):
            self.assert_is_falsy(str())

            a_string = "string with things"

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'extract assert_is_falsy method'

----

*********************************************************************************
extract assert_is_truthy method
*********************************************************************************

All the :ref:`objects<what is an object?>` had the same :ref:`assertions<what is an assertion?>` when testing if something is grouped as :ref:`True<test_what_is_true>`

.. code-block:: python

  self.assertNotEqual(an_object, False)
  self.assertIsNot(an_object, False)
  self.assertNotEqual(an_object, True)
  self.assertIsNot(an_object, True)
  self.assertTrue(bool(an_object))
  self.assertTrue(an_object)

I can make a :ref:`method<what is a method?>` like I did with :ref:`assert_is_falsy<extract assert_is_falsy method>` to remove the repetition.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a :ref:`method<what is a method?>` to test if something is grouped as :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 34

        def assert_is_falsy(self, an_object):
            self.assertNotEqual(an_object, False)
            ...

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40
    :emphasize-lines: 3-9

            self.assertFalse(an_object)

        def assert_is_truthy(self, an_object):
            self.assertEqual(an_object, False)
            self.assertIs(an_object, False)
            self.assertEqual(an_object, True)
            self.assertIs(an_object, True)
            self.assertFalse(bool(an_object))
            self.assertFalse(an_object)

        def test_is_none_falsy_or_truthy(self):

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a negative integer_ in :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 53
    :emphasize-lines: 2-9

        def test_is_an_integer_falsy_or_truthy(self):
            # a_negative_integer = -1
            # self.assertNotEqual(a_negative_integer, False)
            # self.assertIsNot(a_negative_integer, False)
            # self.assertNotEqual(a_negative_integer, True)
            # self.assertIsNot(a_negative_integer, True)
            # self.assertTrue(bool(a_negative_integer))
            # self.assertTrue(a_negative_integer)
            self.assert_is_truthy(-1)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 != False

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``an_object, False`` in the :ref:`assert_is_truthy method<extract assert_is_truthy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42
    :emphasize-lines: 2-3

        def assert_is_truthy(self, an_object):
            # self.assertEqual(an_object, False)
            self.assertNotEqual(an_object, False)
            self.assertIs(an_object, False)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not False

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``an_object, False``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 44
    :emphasize-lines: 2-3

            self.assertNotEqual(an_object, False)
            # self.assertIs(an_object, False)
            self.assertIsNot(an_object, False)
            self.assertEqual(an_object, True)

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 != True

* I change :ref:`assertEqual<test_assertEqual>` to :ref:`assertNotEqual<test_assertNotEqual>` for ``an_object, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 46
    :emphasize-lines: 2-3

            self.assertIsNot(an_object, False)
            # self.assertEqual(an_object, True)
            self.assertNotEqual(an_object, True)
            self.assertIs(an_object, True)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not True

* I change :ref:`assertIs<test_assertIs>` to :ref:`assertIsNot<test_assertIsNot>` for ``an_object, True``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 48
    :emphasize-lines: 2-3

            self.assertNotEqual(an_object, True)
            # self.assertIs(an_object, True)
            self.assertIsNot(an_object, True)
            self.assertFalse(bool(an_object))

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True is not false

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``bool(an_object)``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 50
    :emphasize-lines: 2-3

            self.assertIsNot(an_object, True)
            # self.assertFalse(bool(an_object))
            self.assertTrue(bool(an_object))
            self.assertFalse(an_object)

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: -1 is not false

* I change :ref:`assertFalse<another way to test if something is grouped as False>` to :ref:`assertTrue<another way to test if something is grouped as True>` for ``an_object``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 52
    :emphasize-lines: 2-3

            self.assertTrue(bool(an_object))
            # self.assertFalse(an_object)
            self.assertTrue(an_object)

        def test_is_none_falsy_or_truthy(self):

  the test passes, the :ref:`assert_is_truthy method<extract assert_is_truthy method>` works as expected.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from :ref:`assert_is_truthy<extract assert_is_truthy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 42

        def assert_is_truthy(self, an_object):
            self.assertNotEqual(an_object, False)
            self.assertIsNot(an_object, False)
            self.assertNotEqual(an_object, True)
            self.assertIsNot(an_object, True)
            self.assertTrue(bool(an_object))
            self.assertTrue(an_object)

        def test_is_none_falsy_or_truthy(self):

* I remove the commented lines from :ref:`test_is_an_integer_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 53

        def test_is_an_integer_falsy_or_truthy(self):
            self.assert_is_truthy(-1)

            self.assertEqual(0, False)

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a positive integer_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 63
    :emphasize-lines: 8

            a_positive_integer = 1
            self.assertNotEqual(a_positive_integer, False)
            self.assertIsNot(a_positive_integer, False)
            self.assertEqual(1, True)
            self.assertIsNot(a_positive_integer, True)
            self.assertTrue(bool(a_positive_integer))
            self.assertTrue(a_positive_integer)
            self.assert_is_truthy(1)

        def test_is_a_float_falsy_or_truthy(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 1 == True

  because the value of :ref:`True<test_what_is_true>` is ``1``.

* I remove the :ref:`call<how to call a function with input>` to the :ref:`assert_is_truthy method<extract assert_is_truthy method>` because I cannot use it for ``1``

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 63

            a_positive_integer = 1
            self.assertNotEqual(a_positive_integer, False)
            self.assertIsNot(a_positive_integer, False)
            self.assertEqual(1, True)
            self.assertIsNot(a_positive_integer, True)
            self.assertTrue(bool(a_positive_integer))
            self.assertTrue(a_positive_integer)

        def test_is_a_float_falsy_or_truthy(self):

  the test is green again.

* I add a comment about the value of :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 151
    :emphasize-lines: 2

    # NOTES
    # the value of True is 1
    # bool(a dictionary with things) is True
    # bool(a set with things) is True
    # bool(a list with things) is True
    # bool(a tuple with things) is True
    # bool(a string with things) is True
    # bool(a positive number) is True
    # bool(a negative number) is True
    # True is True
    # True is an integer
    # True is a boolean
    # True is NOT False

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a :ref:`dictionary<what is a dictionary?>` with things in :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 139
    :emphasize-lines: 4-11

        def test_is_a_dictionary_falsy_or_truthy(self):
            self.assert_is_falsy(dict())

            # a_dictionary = {'key': 'value'}
            # self.assertNotEqual(a_dictionary, False)
            # self.assertIsNot(a_dictionary, False)
            # self.assertNotEqual(a_dictionary, True)
            # self.assertIsNot(a_dictionary, True)
            # self.assertTrue(bool(a_dictionary))
            # self.assertTrue(a_dictionary)
            self.assert_is_truthy({'key': 'value'})


    # NOTES

  the test is still green.

* I remove the commented lines from :ref:`test_is_a_dictionary_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 139

        def test_is_a_dictionary_falsy_or_truthy(self):
            self.assert_is_falsy(dict())
            self.assert_is_truthy({'key': 'value'})


    # NOTES

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a set_ with things in :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 128
    :emphasize-lines: 4-11

        def test_is_a_set_falsy_or_truthy(self):
            self.assert_is_falsy(set())

            # a_set = {0, 1, 2, 'n'}
            # self.assertNotEqual(a_set, False)
            # self.assertIsNot(a_set, False)
            # self.assertNotEqual(a_set, True)
            # self.assertIsNot(a_set, True)
            # self.assertTrue(bool(a_set))
            # self.assertTrue(a_set)
            self.assert_is_truthy({0, 1, 2, 'n'})

        def test_is_a_dictionary_falsy_or_truthy(self):

  still green.

* I remove the commented lines from :ref:`test_is_a_set_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 128

        def test_is_a_set_falsy_or_truthy(self):
            self.assert_is_falsy(set())
            self.assert_is_truthy({0, 1, 2, 'n'})

        def test_is_a_dictionary_falsy_or_truthy(self):

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a :ref:`list<what is a list?>` with things in :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 117
    :emphasize-lines: 4-11

        def test_is_a_list_falsy_or_truthy(self):
            self.assert_is_falsy(list())

            a_list = [0, 1, 2, 'n']
            # self.assertNotEqual(a_list, False)
            # self.assertIsNot(a_list, False)
            # self.assertNotEqual(a_list, True)
            # self.assertIsNot(a_list, True)
            # self.assertTrue(bool(a_list))
            # self.assertTrue(a_list)
            self.assert_is_truthy([0, 1, 2, 'n'])

        def test_is_a_set_falsy_or_truthy(self):

  green.

* I remove the commented lines from :ref:`test_is_a_list_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 117

        def test_is_a_list_falsy_or_truthy(self):
            self.assert_is_falsy(list())
            self.assert_is_truthy([0, 1, 2, 'n'])

        def test_is_a_set_falsy_or_truthy(self):

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a tuple_ with things in :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 106
    :emphasize-lines: 4-11

        def test_is_a_tuple_falsy_or_truthy(self):
            self.assert_is_falsy(tuple())

            # a_tuple = (0, 1, 2, 'n')
            # self.assertNotEqual(a_tuple, False)
            # self.assertIsNot(a_tuple, False)
            # self.assertNotEqual(a_tuple, True)
            # self.assertIsNot(a_tuple, True)
            # self.assertTrue(bool(a_tuple))
            # self.assertTrue(a_tuple)
            self.assert_is_truthy((0, 1, 2, 'n'))

        def test_is_a_list_falsy_or_truthy(self):

  still green.

* I remove the commented lines from :ref:`test_is_a_tuple_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 106

        def test_is_a_tuple_falsy_or_truthy(self):
            self.assert_is_falsy(tuple())
            self.assert_is_truthy((0, 1, 2, 'n'))

        def test_is_a_list_falsy_or_truthy(self):

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a string_ with things in :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 95
    :emphasize-lines: 4-11

        def test_is_a_string_falsy_or_truthy(self):
            self.assert_is_falsy(str())

            # a_string = "string with things"
            # self.assertNotEqual(a_string, False)
            # self.assertIsNot(a_string, False)
            # self.assertNotEqual(a_string, True)
            # self.assertIsNot(a_string, True)
            # self.assertTrue(bool(a_string))
            # self.assertTrue(a_string)
            self.assert_is_truthy('string with things')

        def test_is_a_tuple_falsy_or_truthy(self):

  the test is still green.

* I remove the commented lines from :ref:`test_is_a_string_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 95

        def test_is_a_string_falsy_or_truthy(self):
            self.assert_is_falsy(str())
            self.assert_is_truthy('string with things')

        def test_is_a_tuple_falsy_or_truthy(self):

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a positive float_ in :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 85
    :emphasize-lines: 3-10

            self.assertFalse(0.0)

            # a_positive_float = 0.1
            # self.assertNotEqual(a_positive_float, False)
            # self.assertIsNot(a_positive_float, False)
            # self.assertNotEqual(a_positive_float, True)
            # self.assertIsNot(a_positive_float, True)
            # self.assertTrue(bool(a_positive_float))
            # self.assertTrue(a_positive_float)
            self.assert_is_truthy(0.1)

        def test_is_a_string_falsy_or_truthy(self):

  still green.

* I use the :ref:`assert_is_truthy method<extract assert_is_truthy method>` for a negative float_

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 71
    :emphasize-lines: 2-9

        def test_is_a_float_falsy_or_truthy(self):
            # a_negative_float = -0.1
            # self.assertNotEqual(a_negative_float, False)
            # self.assertIsNot(a_negative_float, False)
            # self.assertNotEqual(a_negative_float, True)
            # self.assertIsNot(a_negative_float, True)
            # self.assertTrue(bool(a_negative_float))
            # self.assertTrue(a_negative_float)
            self.assert_is_truthy(-0.1)

            self.assertEqual(0.0, False)

  green.

* I remove the commented lines from :ref:`test_is_a_float_falsy_or_truthy`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 71

        def test_is_a_float_falsy_or_truthy(self):
            self.assert_is_truthy(-0.1)

            self.assertEqual(0.0, False)
            self.assertIsNot(0.0, False)
            self.assertNotEqual(0.0, True)
            self.assertIsNot(0.0, True)
            self.assertFalse(bool(0.0))
            self.assertFalse(0.0)

            self.assert_is_truthy(0.1)

        def test_is_a_string_falsy_or_truthy(self):

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'extract assert_is_truthy method'

----

*********************************************************************************
extract assert_is_not_the_same_as_false_or_true method
*********************************************************************************

The :ref:`assert_is_falsy<extract assert_is_falsy method>` and :ref:`assert_is_truthy methods<extract assert_is_truthy method>` use the same :ref:`assertion<what is an assertion?>` to make sure that the :ref:`object<what is an object?>` they receive is not the same as :ref:`False<test_what_is_false>` or :ref:`True<test_what_is_true>`.

.. code-block:: python

  self.assertNotEqual(an_object, False)
  self.assertIsNot(an_object, False)
  self.assertNotEqual(an_object, True)
  self.assertIsNot(an_object, True)

I can add a :ref:`method<what is a method?>` to remove this repetition.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a :ref:`method<what is a method?>` named :ref:`assert_is_not_the_same_as_false_or_true<extract assert_is_not_the_same_as_false_or_true method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 20

        def test_what_is_true(self):
            self.assertIsInstance(True, (bool, int))
            ...

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 32
    :emphasize-lines: 3-7

            self.assertTrue(True)

        def assert_is_not_the_same_as_false_or_true(self, an_object):
            self.assertNotEqual(an_object, False)
            self.assertIsNot(an_object, False)
            self.assertNotEqual(an_object, True)
            self.assertIsNot(an_object, True)

        def assert_is_falsy(self, an_object):

* I use the :ref:`assert_is_not_the_same_as_false_or_true method<extract assert_is_not_the_same_as_false_or_true method>` in :ref:`assert_is_falsy<extract assert_is_falsy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40
    :emphasize-lines: 2-6

        def assert_is_falsy(self, an_object):
            # self.assertNotEqual(an_object, False)
            # self.assertIsNot(an_object, False)
            # self.assertNotEqual(an_object, True)
            # self.assertIsNot(an_object, True)
            self.assert_is_not_the_same_as_false_or_true(an_object)
            self.assertFalse(bool(an_object))
            self.assertFalse(an_object)

        def assert_is_truthy(self, an_object):

  the tests are still green.

* I remove the commented lines from :ref:`assert_is_falsy<extract assert_is_falsy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 40

        def assert_is_falsy(self, an_object):
            self.assert_is_not_the_same_as_false_or_true(an_object)
            self.assertFalse(bool(an_object))
            self.assertFalse(an_object)

        def assert_is_truthy(self, an_object):

* I use the :ref:`assert_is_not_the_same_as_false_or_true method<extract assert_is_not_the_same_as_false_or_true method>` in :ref:`assert_is_truthy<extract assert_is_truthy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 45
    :emphasize-lines: 2-6

        def assert_is_truthy(self, an_object):
            # self.assertNotEqual(an_object, False)
            # self.assertIsNot(an_object, False)
            # self.assertNotEqual(an_object, True)
            # self.assertIsNot(an_object, True)
            self.assert_is_not_the_same_as_false_or_true(an_object)
            self.assertTrue(bool(an_object))
            self.assertTrue(an_object)

        def test_is_none_falsy_or_truthy(self):

  the tests are still green.

* I remove the commented lines from :ref:`assert_is_truthy<extract assert_is_truthy method>`

  .. code-block:: python
    :caption: booleans/tests/test_booleans.py
    :lineno-start: 45

        def assert_is_truthy(self, an_object):
            self.assert_is_not_the_same_as_false_or_true(an_object)
            self.assertTrue(bool(an_object))
            self.assertTrue(an_object)

        def test_is_none_falsy_or_truthy(self):

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'extract assert_is_not_the_same_as_false_or_true method'

:ref:`In Python the value of True is 1<test_the_value_of_true>`.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_booleans.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``booleans``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    .../pumping_python

----

*********************************************************************************
review
*********************************************************************************

I know that :ref:`bool is an object<test_is_a_boolean_an_object>`. It only has two instances - :ref:`False<test_what_is_false>` and :ref:`True<test_what_is_true>`.

In Python_ the following :ref:`objects<what is an object?>` are grouped as

* The following things are grouped as :ref:`False<test_what_is_false>`

  * an empty container (strings_, tuples_, :ref:`lists<what is a list?>`, sets_, :ref:`dictionaries<what is a dictionary?>`)
  * ``0``
  * ``0.0``
  * :ref:`None<what is None?>`

  they are not the same :ref:`object<what is an object?>` as :ref:`False<test_what_is_false>` whose value is ``0``.

* The following things are grouped as :ref:`True<test_what_is_true>`

  * containers with things
  * positive and negative numbers

  they are not the same :ref:`object<what is an object?>` as :ref:`True<test_what_is_true>` whose value is ``1``.

This comes in handy when I want :ref:`programs to make decisions<if statements>`, because they can choose what to do based on if an :ref:`object<what is an object?>` is grouped as :ref:`False<test_what_is_false>` (``0``, empty or :ref:`None<what is None?>` ) or is grouped as :ref:`True<test_what_is_true>` (positive and negative numbers or has something in it).

I can use :ref:`assertFalse<another way to test if something is grouped as False>` in place of ``assertIs(bool(x), False)`` and :ref:`assertTrue<another way to test if something is grouped as True>` for ``assertIs(bool(x), True)``.

:ref:`How many questions can you answer after going through this chapter?<questions about Booleans>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<booleans: tests>`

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
* :ref:`I know how Python groups objects into False or True<what are booleans?>`

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../../make_tdd/make_tdd_automatically
  ../../truth_table/index

So far I have done the same steps to make a :ref:`Python Test Driven Development environment<how to make a Python Test Driven Development environment manually>`. :ref:`Would you like to see me turn those steps into a program to automatically make a Test Driven Development project with one command?<how to make a Python Test Driven Development environment automatically>`.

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
