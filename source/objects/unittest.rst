.. meta::
  :description: Another way to write tests in Python TDD: the unittest.TestCase class from the standard library and its assert methods as alternatives to bare assert. RED/GREEN/REFACTOR on the unittest project (uv init, tests package, pytest-watcher): dir(unittest) and dir(unittest.TestCase); two ways each for assertIsNot (X is not Y), assertIs, assertNotEqual, assertEqual, assertNotIsInstance / isinstance, assertIsInstance, assertNotIsSubclass / issubclass, assertIsSubclass (Python 3.14+). Path from class call (TypeError missing self) to instance call, then TOOLBOX, TestUnittest with @staticmethod, then subclass unittest.TestCase and self.assert*. Errors shown: unexpectedly identical: None, False is not True, True == True, 0.0 != '0.0', is an instance of TestCase, is not a class, TypeError missing arguments, AttributeError before subclassing TestCase. Jacob Itegboje Pumping Python TDD.
  :keywords: Jacob Itegboje, Pumping Python, another way to write tests, unittest.TestCase, unittest assert methods, assertIsNot, assertIs, assertNotEqual, assertEqual, assertNotIsInstance, assertIsInstance, assertNotIsSubclass, assertIsSubclass, two ways to test, bare assert vs self.assert, dir(unittest), TestCase dir, unexpectedly identical None, uv init unittest pytest-watcher, TestUnittest subclass, TOOLBOX refactor, staticmethod, self.assertEqual, python TDD unittest, is vs == vs assertIs, isinstance issubclass unittest, Python 3.14 assertIsSubclass, AttributeError TOOLBOX, python beginner unittest tutorial

.. include:: ../links.rst

.. _unittest.TestCase: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase
.. _TestCase: https://docs.python.org/3/library/unittest.html#unittest.TestCase
.. _unittest: https://docs.python.org/3/library/unittest.html
.. _unittest library: unittest_
.. _unittest module: unittest_
.. _assertNotIsInstance: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertNotIsInstance
.. _unittest.TestCase.assertNotIsInstance: assertNotIsInstance_
.. _assertNotIsInstance method: assertNotIsInstance_
.. _assertIsInstance: https://docs.python.org/3/library/unittest.html?highlight=unittest#unittest.TestCase.assertIsInstance
.. _unittest.TestCase.assertIsInstance: assertIsInstance_
.. _assertIsInstance method: assertIsInstance_
.. _assertNotIsSubclass: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertNotIsSubclass
.. _assertNotIsSubclass method: assertNotIsSubclass_
.. _unittest.TestCase.assertNotIsSubclass: assertNotIsSubclass_
.. _assertIsSubclass: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertIsSubclass
.. _assertIsSubclass method: assertIsSubclass_
.. _unittest.TestCase.assertIsSubclass: assertIsSubclass_
.. _assert method: https://docs.python.org/3/library/unittest.html#assert-methods
.. _assert methods: `assert method`_
.. _unittest.TestCase.assertEqual: assertEqual_
.. _unittest.TestCase.assertNotEqual: assertNotEqual_
.. _assertEqual: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertEqual
.. _assertEqual method: assertEqual_
.. _assertNotEqual: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertNotEqual
.. _assertIs: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertIs
.. _assertIs method: assertIs_
.. _unittest.TestCase.assertIs: assertIs_
.. _assertIsNot: https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertIsNot
.. _assertIsNot method: assertIsNot_
.. _unittest.TestCase.assertIsNot: assertIsNot_
.. _assertNotEqual method: assertNotEqual_
.. _unittest.TestCase class: `unittest.TestCase`_
.. _TestCase class: `unittest.TestCase`_
.. _click here to see the source code for unittest: https://github.com/python/cpython/blob/3.14/Lib/unittest/__init__.py

#################################################################################
another way to write tests
#################################################################################

I used unittest_ in :ref:`how to make a Python Test Driven Development environment manually` to run tests manually before I learned to :ref:`run them automatically<how to run tests automatically>` with `pytest-watcher`_.

The `unittest library`_ is part of `The Python Standard Library`_ and can also be used to write tests, it is like a toolbox with different tools I can use to test code.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/objects/test_unittest.py
  :caption: unittest/tests/test_unittest.py
  :language: python
  :linenos:
  :lines: 1-26

.. literalinclude:: ../code/objects/test_unittest.py
  :caption: unittest/tests/test_unittest.py
  :language: python
  :lineno-start: 28
  :lines: 28-78

.. literalinclude:: ../code/objects/test_unittest.py
  :caption: unittest/tests/test_unittest.py
  :language: python
  :lineno-start: 80
  :lines: 80-94

.. literalinclude:: ../code/objects/test_unittest.py
  :caption: unittest/tests/test_unittest.py
  :language: python
  :lineno-start: 96
  :lines: 96-114

.. literalinclude:: ../code/objects/test_unittest.py
  :caption: unittest/tests/test_unittest.py
  :language: python
  :lineno-start: 116
  :lines: 116-

*********************************************************************************
questions about unittest
*********************************************************************************

* :ref:`What are two ways to test if something is not something else?<test_assertIsNot>`
* :ref:`What are two ways to test if something is something?<test_assertIs>`
* :ref:`What are two ways to test if two things are not equal?<test_assertNotEqual>`
* :ref:`What are two ways to test if two things are equal?<test_assertEqual>`
* :ref:`What are two ways to test if something is not an instance?<test_assertNotIsInstance>`
* :ref:`What are two ways to test if something is an instance?<test_assertIs_instance>`
* :ref:`What are two ways to test if something is not a subclass?<test_assertNotIsSubclass>`
* :ref:`What are two ways to test if something is a subclass?<test_assertIs_subclass>`

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``unittest``
* I open a terminal_
* I `change directory`_ to the ``unittest`` folder_ in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd unittest

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    cd: no such file or directory: unittest

* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init unittest

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Initialized project `unittest`
    at `.../pumping_python/unittest`

* I `change directory`_ to ``unittest``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd unittest

  the terminal_ shows I am in the ``unittest`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/unittest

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

        touch tests/test_unittest.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_unittest.py

* I open ``test_unittest.py`` from the ``tests`` folder_

* I add :ref:`the first failing test<test_failure>` to ``test_unittest.py``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 1-2

    def test_failure():
        assert False is True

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
    :emphasize-lines: 1

    git commit -am 'setup project'

* I use ``pytest-watcher`` to run the tests

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 6, 8, 10

    ======================== FAILURES ========================
    ______________________ test_failure ______________________

        def test_failure():
    >       assert False is True
    E       assert False is True

    test_unittest.py:2: AssertionError
    ================ short test summary info =================
    FAILED test_unittest.py::test_failure - assert False is True
    =================== 1 failed in X.YZs ====================

  because :ref:`False<test_what_is_false>` is NOT :ref:`True<test_what_is_true>`.

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``test_unittest.py``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 5-6
    :emphasize-text: AssertionError

    def test_failure():
        assert False is True


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 2-3

    def test_failure():
        # assert False is True
        assert False is False


    # Exceptions seen
    # AssertionError

  the test passes.


----

*********************************************************************************
test_dir_unittest
*********************************************************************************

I want to see what comes with the `unittest module`_.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I change ``test_failure`` to :ref:`test_dir_unittest` in ``test_unittest.py``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 1-4

    def test_dir_unittest():
        reality = dir(unittest)
        my_expectation = []
        assert reality == my_expectation


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: shell
    :caption: terminal

    NameError: name 'unittest' is not defined.
               Did you forget to import 'unittest'?

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 3
    :emphasize-text: NameError

    # Exceptions seen
    # AssertionError
    # NameError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add an `import statement`_ for `unittest`_ at the top of the file_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 1

    import unittest


    def test_dir_unittest():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError:
              assert ['BaseTestSui...tLoader', ...]
           == []
    E
    E         Left contains 44 more items,
              first extra item: 'BaseTestSuite'
    E         Use -v to get more diff

* I click in the terminal_ where the tests are running then press :kbd:`v` on the keyboard for `pytest-watcher`_ to show me more of the difference between ``reality`` and ``my_expectation`` and it shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E         ...Full output truncated (44 lines hidden),
                 use '-vv' to show

* I press :kbd:`w` on the keyboard in the terminal_ where the tests are running, to show the menu for `pytest-watcher`_ and it shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 2, 10

    [pytest-watcher]
    Current runner args: [-v]

    Controls:
    > Enter : Invoke test runner
    > r     : reset all runner args
    > c     : change runner args
    > f     : run only failed tests (--lf)
    > p     : drop to pdb on fail (--pdb)
    > v     : increase verbosity (-v)
    > e     : Erase terminal screen
    > q     : quit pytest-watcher

* I press :kbd:`c` on the keyboard to change runner args, and the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 7, 14

    [pytest-watcher]
    Current runner args: []

    Controls:
    > Enter : Invoke test runner
    > r     : reset all runner args
    > c     : change runner args
    > f     : run only failed tests (--lf)
    > p     : drop to pdb on fail (--pdb)
    > v     : increase verbosity (-v)
    > e     : Erase terminal screen
    > q     : quit pytest-watcher

    Enter new runner args: -vv

* I type :kbd:`-+v+v` then press :kbd:`enter` to show the full difference, and the terminal_ shows :ref:`AssertionError<what causes AssertionError?>` with the full :ref:`list<what is a list?>`.

* I copy (:kbd:`ctrl/command+c`) the values from the terminal_ and paste (:kbd:`ctrl/command+v`) them as ``my_expectation``

  .. caution:: Your list of attributes and methods may be different depending on your Python version

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 4
    :emphasize-lines: 3-19
    :emphasize-text: TestCase

    def test_dir_unittest():
        reality = dir(unittest)
        my_expectation = [
            'BaseTestSuite', 'FunctionTestCase',
            'IsolatedAsyncioTestCase', 'SkipTest',
            'TestCase', 'TestLoader', 'TestProgram',
            'TestResult', 'TestSuite', 'TextTestResult',
            'TextTestRunner', '__all__', '__builtins__',
            '__cached__', '__dir__', '__doc__',
            '__file__', '__getattr__', '__loader__',
            '__name__', '__package__', '__path__',
            '__spec__', '__unittest', 'addModuleCleanup',
            'case', 'defaultTestLoader', 'doModuleCleanups',
            'enterModuleContext', 'expectedFailure',
            'installHandler', 'loader', 'main',
            'registerResult', 'removeHandler', 'removeResult',
            'result', 'runner', 'signals', 'skip', 'skipIf',
            'skipUnless', 'suite', 'util'
        ]
        assert reality == my_expectation


    # Exceptions seen

  the test passes because when ``import unittest`` runs, Python_ brings in an :ref:`object<what is an object?>` for the `unittest module`_ from `The Python Standard Library`_ so I can use it in ``test_unittest.py`` as ``unittest``.

  This means that there is a file_ or folder_ on the computer named ``unittest`` that got added when I installed Python_.


* I open a new terminal_ then make sure I am in the ``unittest`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd unittest

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_dir_unittest'

----

*********************************************************************************
test_dir_unittest_testcase
*********************************************************************************

One of the names in the list of :ref:`attributes and methods of unittest<test_dir_unittest>` is ``TestCase``, this is the :ref:`class (toolbox)<what is an object?>` that contains the things I will use to write tests for code.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a new test for the :ref:`attributes and methods of TestCase<test_dir_unittest_testcase>`

.. code-block:: python
  :caption: unittest/tests/test_unittest.py
  :lineno-start: 23
  :emphasize-lines: 4-7

      assert reality == my_expectation


  def test_dir_unittest_testcase():
      reality = dir(unittest.TestCase)
      my_expectation = []
      assert reality == my_expectation


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  E       AssertionError: assert
            ['__call__', ...__doc__', ...] == []
  E
  E         Left contains 108 more items,
            first extra item: '__call__'
  E         Use -v to get more diff

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I click in the terminal_ where the tests are running then press :kbd:`v` on the keyboard for `pytest-watcher`_ to show me more of the difference between ``reality`` and ``my_expectation`` and it shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E         ...Full output truncated (108 lines hidden),
                 use '-vv' to show

* I press :kbd:`w` on the keyboard in the terminal_ where the tests are running, to show the menu for `pytest-watcher`_ and it shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 2, 10

    [pytest-watcher]
    Current runner args: [-v]

    Controls:
    > Enter : Invoke test runner
    > r     : reset all runner args
    > c     : change runner args
    > f     : run only failed tests (--lf)
    > p     : drop to pdb on fail (--pdb)
    > v     : increase verbosity (-v)
    > e     : Erase terminal screen
    > q     : quit pytest-watcher

* I press :kbd:`c` on the keyboard to change runner args, and the terminal_ shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 7, 14

    [pytest-watcher]
    Current runner args: []

    Controls:
    > Enter : Invoke test runner
    > r     : reset all runner args
    > c     : change runner args
    > f     : run only failed tests (--lf)
    > p     : drop to pdb on fail (--pdb)
    > v     : increase verbosity (-v)
    > e     : Erase terminal screen
    > q     : quit pytest-watcher

    Enter new runner args: -vv

* I type ``-vv`` then press :kbd:`enter` to show the full difference, and the terminal_ shows :ref:`AssertionError<what causes AssertionError?>` with the entire :ref:`list<what is a list?>`.

* I copy (:kbd:`ctrl/command+c`) the values from the terminal_ and paste (:kbd:`ctrl/command+v`) them as ``my_expectation``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 26
    :emphasize-lines: 3-48
    :emphasize-text: __init__ assertRaisesRegex assertRaises assertEqual assertNotEqual assertFalse assertTrue assertIsNot assertIs assertNotIs Instance Subclass None maxDiff subTest

    def test_dir_unittest_testcase():
        reality = dir(unittest.TestCase)
        my_expectation = [
            '__call__', '__class__', '__delattr__',
            '__dict__', '__dir__', '__doc__', '__eq__',
            '__firstlineno__', '__format__', '__ge__',
            '__getattribute__', '__getstate__', '__gt__',
            '__hash__', '__init__', '__init_subclass__',
            '__le__', '__lt__', '__module__', '__ne__',
            '__new__', '__reduce__', '__reduce_ex__',
            '__repr__', '__setattr__', '__sizeof__',
            '__static_attributes__', '__str__',
            '__subclasshook__', '__weakref__',
            '_addDuration', '_addExpectedFailure',
            '_addUnexpectedSuccess', '_assertNotWarns',
            '_baseAssertEqual', '_callCleanup',
            '_callSetUp', '_callTearDown', '_callTestMethod',
            '_diffThreshold', '_formatMessage',
            '_getAssertEqualityFunc', '_tail_type_check',
            '_truncateMessage', 'addClassCleanup',
            'addCleanup', 'addTypeEqualityFunc',
            'assertAlmostEqual', 'assertCountEqual',
            'assertDictEqual', 'assertEndsWith',
            'assertEqual', 'assertFalse', 'assertGreater',
            'assertGreaterEqual', 'assertHasAttr',
            'assertIn', 'assertIs', 'assertIsInstance',
            'assertIsNone', 'assertIsNot',
            'assertIsNotNone', 'assertIsSubclass',
            'assertLess', 'assertLessEqual',
            'assertListEqual', 'assertLogs',
            'assertMultiLineEqual', 'assertNoLogs',
            'assertNotAlmostEqual', 'assertNotEndsWith',
            'assertNotEqual', 'assertNotHasAttr',
            'assertNotIn', 'assertNotIsInstance',
            'assertNotIsSubclass', 'assertNotRegex',
            'assertNotStartsWith', 'assertRaises',
            'assertRaisesRegex', 'assertRegex',
            'assertSequenceEqual', 'assertSetEqual',
            'assertStartsWith', 'assertTrue',
            'assertTupleEqual', 'assertWarns',
            'assertWarnsRegex', 'countTestCases',
            'debug', 'defaultTestResult',
            'doClassCleanups', 'doCleanups',
            'enterClassContext', 'enterContext', 'fail',
            'failureException', 'id', 'longMessage',
            'maxDiff', 'run', 'setUp', 'setUpClass',
            'shortDescription', 'skipTest', 'subTest',
            'tearDown', 'tearDownClass'
        ]
        assert reality == my_expectation


    # Exceptions seen

  - The test passes.
  - The :ref:`__init__ method<the constructor method>` is in the :ref:`list of attributes and methods<test_dir_unittest_testcase>` because :ref:`all objects inherit from 'object'<test_making_an_object_w_class>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I see names that begin with ``assert`` and look like some of the :ref:`assertions<what is an assertion?>` I have written so far.

  ===================== ===============================
  assertIsNot_          ``assert X is not Y``
  assertIs_             ``assert X is Y``
  assertNotEqual_       ``assert X != Y``
  assertEqual_          ``assert X == Y``
  assertNotIsInstance_  ``assert not isinstance(X, Y)``
  assertIsInstance_     ``assert isinstance(X, Y)``
  assertNotIsSubclass_  ``assert not issubclass(X, Y)``
  assertIsSubclass_     ``assert issubclass(X, Y)``
  ===================== ===============================

* I type these names below the test as a TODO list to test what I can do with them

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 75
    :emphasize-lines: 4-11

    assert reality == my_expectation


    'assertIsNot'
    'assertIs'
    'assertNotEqual'
    'assertEqual'
    'assertNotIsInstance'
    'assertIsInstance'
    'assertNotIsSubclass'
    'assertIsSubclass'


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_dir_unittest_testcase'

----

*********************************************************************************
test_assertIsNot
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for assertIsNot_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 75
    :emphasize-lines: 4-5

        assert reality == my_expectation


    def test_assertIsNot():
        unittest.TestCase.assertIsNot()


    'assertIsNot'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

     TypeError: TestCase.assertIsNot() missing
                3 required positional arguments:
                'self', 'expr1', and 'expr2'

  - because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.
  - The :ref:`definition<how to make a function that takes input>` of the `assertIsNot method`_ of the `TestCase class`_ of the unittest_ library (``unittest.TestCase.assertIsNot``) has three required :ref:`positional arguments<test_positional_arguments>`. I imagine Python_ follows this path when `unittest.TestCase.assertIsNot`_ is :ref:`called<how to call a function with input>`

    .. code-block:: shell

      unittest.TestCase.assertIsNot
      └── unittest
          └── class TestCase:
              └── def assertIsNot(self, expr1, expr2):
                  └── return something

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 89
    :emphasize-lines: 7
    :emphasize-text: TypeError

    'assertIsSubclass'


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the :ref:`call<how to call a function with input>` to use :ref:`an instance<how to test if something is an instance>` instead of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 2-3

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        unittest.TestCase().assertIsNot()


    'assertIsNot'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIsNot() missing
               2 required positional arguments:
               'expr1' and 'expr2'

  I no longer need to provide ``self`` because it is the :ref:`instance of the object<how to test if something is an instance>` (``unittest.TestCase()``).

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertIsNot`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 3-4

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        unittest.TestCase().assertIsNot(None, None)


    'assertIsNot'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: unexpectedly identical: None

  because :ref:`None is None<what is None?>`.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 4-5

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        # unittest.TestCase().assertIsNot(None, None)
        unittest.TestCase().assertIsNot(None, False)


    'assertIsNot'

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to compare it with the `assertIsNot method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 5

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        # unittest.TestCase().assertIsNot(None, None)
        assert None is not None
        unittest.TestCase().assertIsNot(None, False)


    'assertIsNot'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert None is not None

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 5-6

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        # unittest.TestCase().assertIsNot(None, None)
        # assert None is not None
        assert None is not False
        unittest.TestCase().assertIsNot(None, False)


    'assertIsNot'
    'assertIs'

  the test passes.

* I remove assertIsNot_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 84

        unittest.TestCase().assertIsNot(None, False)


    'assertIs'
    'assertNotEqual'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertIsNot'

I imagine Python_ follows this path when `unittest.TestCase.assertIsNot`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertIsNot
  └── unittest
      └── class TestCase:
          └── def assertIsNot(self, expr1, expr2):
              └── assert expr1 is not expr2

Compare the error message for ``assertIsNot(None, None)`` with the one for ``assert None is not None``

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly identical: None

vs

.. code-block:: python

  assert None is not None

Which do you like better?

----

*********************************************************************************
test_assertIs
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for the `assertIs method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 78
    :emphasize-lines: 10-11

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        # unittest.TestCase().assertIsNot(None, None)
        # assert None is not None
        assert None is not False
        unittest.TestCase().assertIsNot(None, False)


    def test_assertIs():
        assert False is True


    'assertIs'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert False is True

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: unittest/tests/test_unittest.py
  :lineno-start: 87
  :emphasize-lines: 2-3

  def test_assertIs():
      # assert False is True
      assert False is False


  'assertIs'

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to the `assertIs method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 87
    :emphasize-lines: 4

    def test_assertIs():
        # assert False is True
        assert False is False
        unittest.TestCase.assertIs()


    'assertIs'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIs() missing
               3 required positional arguments:
               'self', 'expr1', and 'expr2'

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I change the :ref:`call<how to call a function with input>` to use :ref:`an instance<how to test if something is an instance>` instead of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 87
    :emphasize-lines: 4-5

    def test_assertIs():
        # assert False is True
        assert False is False
        # unittest.TestCase.assertIs()
        unittest.TestCase().assertIs()


    'assertIs'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIs() missing
               2 required positional arguments:
               'expr1' and 'expr2'

  I no longer need to provide ``self`` because it is the :ref:`instance of the object<how to test if something is an instance>` (``unittest.TestCase()``)

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertIs`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 87
    :emphasize-lines: 5-6

    def test_assertIs():
        # assert False is True
        assert False is False
        # unittest.TestCase.assertIs()
        # unittest.TestCase().assertIs()
        unittest.TestCase().assertIs(False, True)


    'assertIs'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: False is not True

  because :ref:`False is not True<test_assertion_error_w_false>`.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 87
    :emphasize-lines: 6-7

    def test_assertIs():
        # assert False is True
        assert False is False
        # unittest.TestCase.assertIs()
        # unittest.TestCase().assertIs()
        # unittest.TestCase().assertIs(False, True)
        unittest.TestCase().assertIs(False, False)


    'assertIs'
    'assertNotEqual'

  the test passes.

* I remove assertIs_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 93

        unittest.TestCase().assertIs(False, False)


    'assertNotEqual'
    'assertEqual'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertIs'

I imagine Python_ follows this path when `unittest.TestCase.assertIs`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertIs
  └── unittest
      └── class TestCase:
          └── def assertIs(self, expr1, expr2):
              └── assert expr1 is expr2

Compare the error message for ``assertIs(False, True)`` with the one for ``assert False is True``

.. code-block:: python
  :caption: terminal

  AssertionError: False is not True

vs

.. code-block:: python
  :caption: terminal

  E       assert False is True

----

*********************************************************************************
test_assertNotEqual
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for assertNotEqual_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 87
    :emphasize-lines: 10-11

    def test_assertIs():
        # assert False is True
        assert False is False
        # unittest.TestCase.assertIs()
        # unittest.TestCase().assertIs()
        # unittest.TestCase().assertIs(False, True)
        unittest.TestCase().assertIs(False, False)


    def test_assertNotEqual():
        unittest.TestCase().assertNotEqual()


    'assertNotEqual'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertNotEqual() missing
               2 required positional arguments:
               'first' and 'second'

  the :ref:`definition<how to make a function that takes input>` of the `assertNotEqual method`_ of the `TestCase class`_ of the unittest_ library (``unittest.TestCase.assertNotEqual``) has two required :ref:`positional arguments<test_positional_arguments>` (``first`` and ``second``).

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertNotEqual`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 2-3

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        unittest.TestCase().assertNotEqual(True, True)


    'assertNotEqual'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True == True

  because :ref:`True is True<test_what_is_true>`.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 3-4

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        # unittest.TestCase().assertNotEqual(True, True)
        unittest.TestCase().assertNotEqual(True, 0)


    'assertNotEqual'

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to compare it with the `assertNotEqual method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 4

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        # unittest.TestCase().assertNotEqual(True, True)
        assert True != True
        unittest.TestCase().assertNotEqual(True, 0)


    'assertNotEqual'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert True != True

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 4-5

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        # unittest.TestCase().assertNotEqual(True, True)
        # assert True != True
        assert True != 0
        unittest.TestCase().assertNotEqual(True, 0)


    'assertNotEqual'
    'assertEqual'

  the test passes.

* I remove assertNotEqual_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101

        unittest.TestCase().assertNotEqual(True, 0)


    'assertEqual'
    'assertNotIsInstance'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertNotEqual'

I imagine Python_ follows this path when `unittest.TestCase.assertNotEqual`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertNotEqual
  └── unittest
      └── class TestCase:
          └── def assertNotEqual(self, first, second):
              └── assert first != second

Compare the error message for ``assertNotEqual(True, True)`` with the one for ``assert True != True``

.. code-block:: python
  :caption: terminal

  AssertionError: True == True

vs

.. code-block:: python
  :caption: terminal

  E       assert True != True

----

*********************************************************************************
test_assertEqual
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for the `assertEqual method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 9-10

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        # unittest.TestCase().assertNotEqual(True, True)
        # assert True != True
        assert True != 0
        unittest.TestCase().assertNotEqual(True, 0)


    def test_assertEqual():
        assert 0.0 == '0.0'


    'assertEqual'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 0.0 == '0.0'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

.. code-block:: python
  :caption: unittest/tests/test_unittest.py
  :lineno-start: 104
  :emphasize-lines: 2-3

  def test_assertEqual():
      # assert 0.0 == '0.0'
      assert 0.0 == 0.0


  'assertEqual'

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to the `assertEqual method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 104
    :emphasize-lines: 4

    def test_assertEqual():
        # assert 0.0 == '0.0'
        assert 0.0 == 0.0
        unittest.TestCase().assertEqual(0.0, '0.0')


    'assertEqual'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 0.0 != '0.0'

  because a float_ is not a string_.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 104
    :emphasize-lines: 4-5

    def test_assertEqual():
        # assert 0.0 == '0.0'
        assert 0.0 == 0.0
        # unittest.TestCase().assertEqual(0.0, '0.0')
        unittest.TestCase().assertEqual(0.0, 0.0)


    'assertEqual'
    'assertNotIsInstance'

  the test passes.

* I remove assertEqual_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 108

        unittest.TestCase().assertEqual(0.0, 0.0)


    'assertNotIsInstance'
    'assertIsInstance'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertEqual'

I imagine Python_ follows this path when `unittest.TestCase.assertEqual`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertEqual
  └── unittest
      └── class TestCase:
          └── def assertEqual(self, first, second):
              └── assert first == second

Compare the error message for ``assertEqual(0.0, '0.0')`` with the one for ``assert 0.0 == '0.0'``

.. code-block:: python
  :caption: terminal

  AssertionError: 0.0 != '0.0'

vs

.. code-block:: python
  :caption: terminal

  AssertionError: assert 0.0 == '0.0'

----

*********************************************************************************
test_assertNotIsInstance
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for the `assertNotIsInstance method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 104
    :emphasize-lines: 8-9

    def test_assertEqual():
        # assert 0.0 == '0.0'
        assert 0.0 == 0.0
        # unittest.TestCase().assertEqual(0.0, '0.0')
        unittest.TestCase().assertEqual(0.0, 0.0)


    def test_assertNotIsInstance():
        unittest.TestCase.assertNotIsInstance()


    'assertNotIsInstance'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertNotIsInstance() missing
               3 required positional arguments:
               'self', 'obj', and 'cls'

  - The :ref:`definition<how to make a function that takes input>` of the `assertNotIsInstance method`_ of the `TestCase class`_ of the unittest_ library (``unittest.TestCase.assertNotIsInstance``) has three required :ref:`positional arguments<test_positional_arguments>` (``self``, ``obj`` and ``cls``)
  - A :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.
  - ``obj`` is for the :ref:`instance<how to test if something is an instance>` being tested.
  - ``cls`` is for the :ref:`object<what is an object?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the :ref:`call<how to call a function with input>` to use :ref:`an instance<how to test if something is an instance>` instead of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 111
    :emphasize-lines: 2-3

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        unittest.TestCase().assertNotIsInstance()


    'assertNotIsInstance'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertNotIsInstance()
               missing 2 required positional arguments:
               'obj' and 'cls'

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertNotIsInstance`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 111
    :emphasize-lines: 4-6

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        # unittest.TestCase().assertNotIsInstance()
        unittest.TestCase().assertNotIsInstance(
            unittest.TestCase(), unittest.TestCase
        )


    'assertNotIsInstance'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <unittest.case.TestCase testMethod=runTest>
        is an instance of
        <class 'unittest.case.TestCase'>

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 111
    :emphasize-lines: 5-6

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        # unittest.TestCase().assertNotIsInstance()
        unittest.TestCase().assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    'assertNotIsInstance'

  the test passes because an :ref:`object<what is an object?>` is not an :ref:`instance<how to test if something is an instance>` of itself.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to compare it with the `assertNotIsInstance method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 111
    :emphasize-lines: 4-6

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        # unittest.TestCase().assertNotIsInstance()
        assert not isinstance(
            unittest.TestCase(), unittest.TestCase
        )
        unittest.TestCase().assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    'assertNotIsInstance'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError: assert not True

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 111
    :emphasize-lines: 5-6

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        # unittest.TestCase().assertNotIsInstance()
        assert not isinstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )
        unittest.TestCase().assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    'assertNotIsInstance'
    'assertIsInstance'

  the test passes.

* I remove assertNotIsInstance_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 118

        unittest.TestCase().assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    'assertIsInstance'
    'assertNotIsSubclass'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertNotIsInstance'

I imagine Python_ follows this path when `unittest.TestCase.assertNotIsInstance`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertNotIsInstance
  └── unittest
      └── class TestCase:
          └── def assertNotIsInstance(self, obj, cls):
              └── assert not isinstance(obj, cls)

Compare the error message for ``unittest.TestCase().assertNotIsInstance(unittest.TestCase(), unittest.TestCase)`` with the one for ``assert not isinstance(unittest.TestCase(), unittest.TestCase)``

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <unittest.case.TestCase testMethod=runTest>
      is an instance of
      <class 'unittest.case.TestCase'>

vs

.. code-block:: python
  :caption: terminal

  AssertionError: assert not True

----

*********************************************************************************
test_assertIs_instance
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for `assertIsInstance`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 118
    :emphasize-lines: 7-8

        unittest.TestCase().assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    def test_assertIs_instance():
        unittest.TestCase.assertIsInstance()


    'assertIsInstance'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIsInstance() missing
               3 required positional arguments:
               'self', 'obj', and 'cls'

  - A :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.
  - ``obj`` is for the :ref:`instance<how to test if something is an instance>` being tested.
  - ``cls`` is for the :ref:`object<what is an object?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the :ref:`call<how to call a function with input>` to use :ref:`an instance<how to test if something is an instance>` instead of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 2-3

    def test_assertIs_instance():
        # unittest.TestCase.assertIsInstance()
        unittest.TestCase().assertIsInstance()


    'assertIsInstance'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIsInstance()
               missing 2 required positional arguments:
               'obj' and 'cls'

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertIsInstance`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 3-6

    def test_assertIs_instance():
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        unittest.TestCase().assertIsInstance(
            unittest.TestCase, unittest.TestCase
        )


    'assertIsInstance'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'unittest.case.TestCase'>
        is not an instance of
        <class 'unittest.case.TestCase'>

  because an :ref:`object<what is an object?>` is not an :ref:`instance<how to test if something is an instance>` of itself.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 5-6

    def test_assertIs_instance():
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )


    'assertIsInstance'

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to compare it with the `assertIsInstance method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 4-6

    def test_assertIs_instance():
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        assert isinstance(
            unittest.TestCase, unittest.TestCase
        )
        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )


    'assertIsInstance'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert False

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 5-6

    def test_assertIs_instance():
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        assert isinstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )
        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )


    'assertIsInstance'

  the test passes.

* I add :ref:`variables<what is a variable?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 2-3

    def test_assertIs_instance():
        an_object = unittest.TestCase
        an_instance = an_object()
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        assert isinstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )
        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            unittest.TestCase(), unittest.TestCase
        )


    'assertIsInstance'
    'assertNotIsSubclass'

* I use the :ref:`variables<what is a variable?>` to remove repetition of ``unittest.TestCase`` and ``unittest.TestCase()``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 124
    :emphasize-lines: 8-9, 13-14

    def test_assertIs_instance():
        an_object = unittest.TestCase
        an_instance = an_object()
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        assert isinstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )
        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )


    'assertIsInstance'

  the test is still green.

* I remove assertIsInstance_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 134

        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )


    'assertNotIsSubclass'
    'assertIsSubclass'

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertIs_instance'

I imagine Python_ follows this path when `unittest.TestCase.assertIsInstance`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertIsInstance
  └── unittest
      └── class TestCase:
          └── def assertIsInstance(self, obj, cls):
              └── assert isinstance(obj, cls)

Compare the error message for ``unittest.TestCase().assertIsInstance(unittest.TestCase, unittest.TestCase)`` with the one for ``assert isinstance(unittest.TestCase, unittest.TestCase)``

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <class 'unittest.case.TestCase'>
      is not an instance of
      <class 'unittest.case.TestCase'>

vs

.. code-block:: python
  :caption: terminal

  AssertionError: assert False

----

*********************************************************************************
test_assertNotIsSubclass
*********************************************************************************

.. caution:: :ref:`test_assertNotIsSubclass` will only work if your Python version is 3.14 or newer

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for `assertNotIsSubclass`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 134
    :emphasize-lines: 8-9

        unittest.TestCase().assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )


    def test_assertNotIsSubclass():
        unittest.TestCase().assertNotIsSubclass()


    'assertNotIsSubclass'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertNotIsSubclass() missing
               2 required positional arguments:
               'cls' and 'superclass'

  - ``cls`` is for the :ref:`subclass<how to test if something is a subclass>` being tested.
  - ``superclass`` is for the :ref:`parent class<what is an object?>` of the :ref:`subclass<how to test if something is a subclass>` being tested.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add two things to the :ref:`call<how to call a function with input>` to `unittest.TestCase.assertNotIsSubclass`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 141
    :emphasize-lines: 3-5

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        unittest.TestCase().assertNotIsSubclass(
            unittest.TestCase(), object
        )


    'assertNotIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <unittest.case.TestCase testMethod=runTest>
        is not a class

  because :ref:`an instance is not a class<instance vs subclass>`.

* I change the :ref:`assertion<what is an assertion?>` to use an :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 141
    :emphasize-lines: 4-5

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            unittest.TestCase, object
        )


    'assertNotIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'unittest.case.TestCase'>
        is a subclass of <class 'object'>

  because :ref:`all objects inherit from 'object'<test_making_an_object_w_class>`.

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 141
    :emphasize-lines: 5-6

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    'assertNotIsSubclass'

  the test passes because the `unittest.TestCase class`_ is not a :ref:`subclass<how to test if something is a subclass>` of the :ref:`dict class (the class for dictionaries)<what is a dictionary?>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to compare it with the `assertNotIsSubclass method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 141
    :emphasize-lines: 3-5

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        assert not issubclass(
            unittest.TestCase, object
        )
        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    'assertNotIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError: assert not True

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 141
    :emphasize-lines: 4-5

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        assert not issubclass(
            # unittest.TestCase, object
            unittest.TestCase, list
        )
        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    'assertNotIsSubclass'
    'assertIsSubclass'

  the test passes because the `unittest.TestCase class`_ is not a :ref:`subclass<how to test if something is a subclass>` of the :ref:`list class (the class for lists)<what is a list?>`.

* I remove assertNotIsSubclass_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 147

        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    'assertIsSubclass'


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertNotIsSubclass'

I imagine Python_ follows this path when `unittest.TestCase.assertNotIsSubclass`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertNotIsSubclass
  └── unittest
      └── class TestCase:
          └── def assertNotIsSubclass(self, cls, superclass):
              └── assert not issubclass(cls, superclass)

Compare the error message for ``unittest.TestCase().assertNotIsSubclass(unittest.TestCase, object)`` with the one for ``assert not issubclass(unittest.TestCase, object)``

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <class 'unittest.case.TestCase'>
      is a subclass of <class 'object'>

vs

.. code-block:: python
  :caption: terminal

  AssertionError: assert not True

----

*********************************************************************************
test_assertIs_subclass
*********************************************************************************

.. caution:: :ref:`test_assertIs_subclass` will only work if your Python version is 3.14 or newer

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for the `assertIsSubclass method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 147
    :emphasize-lines: 8-9

        unittest.TestCase().assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    def test_assertIs_subclass():
        assert issubclass(unittest.TestCase(), set)


    'assertIsSubclass'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: issubclass() arg 1 must be a class

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the :ref:`instance<how to test if something is an instance>` to the :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 2-3

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        assert issubclass(unittest.TestCase, set)


    'assertIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert False

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 3-4

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)


    'assertIsSubclass'

  the test passes.

* I add a :ref:`call<how to call a function with input>` to assertIsSubclass_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 5

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        unittest.TestCase.assertIsSubclass()


    'assertIsSubclass'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestCase.assertIsSubclass()
               missing 3 required positional arguments:
               'self', 'cls', and 'superclass'

  - A :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.
  - ``cls`` is for the :ref:`subclass<how to test if something is a subclass>` being tested
  - ``superclass`` is for the :ref:`parent class<what is an object?>` of the :ref:`subclass<how to test if something is a subclass>` being tested.

* I change the :ref:`call<how to call a function with input>` to use :ref:`an instance<how to test if something is an instance>` instead of the `unittest.TestCase class`_, then add two things to the parentheses

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 5-8

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        # unittest.TestCase.assertIsSubclass()
        unittest.TestCase().assertIsSubclass(
            unittest.TestCase(), set
        )


    'assertIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError:
        <unittest.case.TestCase testMethod=runTest>
        is not a class

  because :ref:`an instance is not a class<instance vs subclass>`.

* I change the :ref:`instance<how to test if something is an instance>` to the :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 7-8

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        # unittest.TestCase.assertIsSubclass()
        unittest.TestCase().assertIsSubclass(
            # unittest.TestCase(), set
            unittest.TestCase, set
        )


    'assertIsSubclass'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'unittest.case.TestCase'>
        is not a subclass of <class 'set'>

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154
    :emphasize-lines: 8-9

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        # unittest.TestCase.assertIsSubclass()
        unittest.TestCase().assertIsSubclass(
            # unittest.TestCase(), set
            # unittest.TestCase, set
            unittest.TestCase, object
        )


    'assertIsSubclass'


    # Exceptions seen

  the test passes because :ref:`all objects inherit from 'object'<test_making_an_object_w_class>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove assertIsSubclass_ from the TODO list

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 154

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        # unittest.TestCase.assertIsSubclass()
        unittest.TestCase().assertIsSubclass(
            # unittest.TestCase(), set
            # unittest.TestCase, set
            unittest.TestCase, object
        )


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_assertIs_subclass'

I imagine Python_ follows this path when `unittest.TestCase.assertIsSubclass`_ is :ref:`called<how to call a function with input>`

.. code-block:: shell

  unittest.TestCase.assertIsSubclass
  └── unittest
      └── class TestCase:
          └── def assertIsSubclass(self, cls, superclass):
              └── assert issubclass(cls, superclass)

Compare the error message for ``unittest.TestCase().assertIsSubclass(unittest.TestCase, tuple)`` with the one for ``assert issubclass(unittest.TestCase, tuple)``

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <class 'unittest.case.TestCase'>
      is not a subclass of <class 'tuple'>

vs

.. code-block:: python
  :caption: terminal

  AssertionError: assert False

Which of the error messages in this chapter do you like better?

----

*********************************************************************************
extract TOOLBOX variable
*********************************************************************************

I make an :ref:`instance<how to test if something is an instance>` of the `unittest.TestCase class`_ to use its `assert methods`_ in every test. I can use a :ref:`variable<what is a variable?>` to remove repetition of that process (``unittest.TestCase()``) from every test.

* I add a :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` at the top of the file_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:
    :emphasize-lines: 4

    import unittest


    TOOLBOX = unittest.TestCase()


    def test_dir_unittest():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 81
    :emphasize-lines: 7-8

    def test_assertIsNot():
        # unittest.TestCase.assertIsNot()
        # unittest.TestCase().assertIsNot()
        # unittest.TestCase().assertIsNot(None, None)
        # assert None is not None
        assert None is not False
        # unittest.TestCase().assertIsNot(None, False)
        TOOLBOX.assertIsNot(None, False)


    def test_assertIs():

  the test is still green.

* I remove the commented lines from :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 81

    def test_assertIsNot():
        assert None is not False
        TOOLBOX.assertIsNot(None, False)


    def test_assertIs():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 86
    :emphasize-lines: 7-8

    def test_assertIs():
        # assert False is True
        assert False is False
        # unittest.TestCase.assertIs()
        # unittest.TestCase().assertIs()
        # unittest.TestCase().assertIs(False, True)
        # unittest.TestCase().assertIs(False, False)
        TOOLBOX.assertIs(False, False)


    def test_assertNotEqual():

  still green.

* I remove the commented lines from :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 86

    def test_assertIs():
        assert False is False
        TOOLBOX.assertIs(False, False)


    def test_assertNotEqual():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 91
    :emphasize-lines: 6-7

    def test_assertNotEqual():
        # unittest.TestCase().assertNotEqual()
        # unittest.TestCase().assertNotEqual(True, True)
        # assert True != True
        assert True != 0
        # unittest.TestCase().assertNotEqual(True, 0)
        TOOLBOX.assertNotEqual(True, 0)


    def test_assertEqual():

  green.

* I remove the commented lines from :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 91

    def test_assertNotEqual():
        assert True != 0
        TOOLBOX.assertNotEqual(True, 0)


    def test_assertEqual():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 5-6

    def test_assertEqual():
        # assert 0.0 == '0.0'
        assert 0.0 == 0.0
        # unittest.TestCase().assertEqual(0.0, '0.0')
        # unittest.TestCase().assertEqual(0.0, 0.0)
        TOOLBOX.assertEqual(0.0, 0.0)


    def test_assertNotIsInstance():

  still green.

* I remove the commented lines from :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96

    def test_assertEqual():
        assert 0.0 == 0.0
        TOOLBOX.assertEqual(0.0, 0.0)


    def test_assertNotIsInstance():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101
    :emphasize-lines: 8-9

    def test_assertNotIsInstance():
        # unittest.TestCase.assertNotIsInstance()
        # unittest.TestCase().assertNotIsInstance()
        assert not isinstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )
        # unittest.TestCase().assertNotIsInstance(
        TOOLBOX.assertNotIsInstance(
            # unittest.TestCase(), unittest.TestCase
            unittest.TestCase, unittest.TestCase
        )


    def test_assertIs_instance():

  the test is still green.

* I remove the commented lines from :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101

    def test_assertNotIsInstance():
        assert not isinstance(
            unittest.TestCase, unittest.TestCase
        )
        TOOLBOX.assertNotIsInstance(
            unittest.TestCase, unittest.TestCase
        )


    def test_assertIs_instance():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 110
    :emphasize-lines: 11-12

    def test_assertIs_instance():
        an_object = unittest.TestCase
        an_instance = an_object()
        # unittest.TestCase.assertIsInstance()
        # unittest.TestCase().assertIsInstance()
        assert isinstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )
        # unittest.TestCase().assertIsInstance(
        TOOLBOX.assertIsInstance(
            # unittest.TestCase, unittest.TestCase
            # unittest.TestCase(), unittest.TestCase
            an_instance, an_object
        )


    def test_assertNotIsSubclass():

  still green.

* I remove the commented lines from :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 110

    def test_assertIs_instance():
        an_object = unittest.TestCase
        an_instance = an_object()

        assert isinstance(an_instance, an_object)
        TOOLBOX.assertIsInstance(
            an_instance, an_object
        )


    def test_assertNotIsSubclass():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 120
    :emphasize-lines: 7-8

    def test_assertNotIsSubclass():
        # unittest.TestCase().assertNotIsSubclass()
        assert not issubclass(
            # unittest.TestCase, object
            unittest.TestCase, list
        )
        # unittest.TestCase().assertNotIsSubclass(
        TOOLBOX.assertNotIsSubclass(
            # unittest.TestCase(), object
            # unittest.TestCase, object
            unittest.TestCase, dict
        )


    def test_assertIs_subclass():

  green.

* I remove the commented lines from :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 120

    def test_assertNotIsSubclass():
        assert not issubclass(
            unittest.TestCase, list
        )
        TOOLBOX.assertNotIsSubclass(
            unittest.TestCase, dict
        )


    def test_assertIs_subclass():

* I use the :ref:`variable<what is a variable?>` for ``unittest.TestCase()`` in :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 129
    :emphasize-lines: 6-7

    def test_assertIs_subclass():
        # assert issubclass(unittest.TestCase(), set)
        # assert issubclass(unittest.TestCase, set)
        assert issubclass(unittest.TestCase, object)
        # unittest.TestCase.assertIsSubclass()
        # unittest.TestCase().assertIsSubclass(
        TOOLBOX.assertIsSubclass(
            # unittest.TestCase(), set
            # unittest.TestCase, set
            unittest.TestCase, object
        )


    # Exceptions seen

  still green.

* I remove the commented lines from :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 129

    def test_assertIs_subclass():
        assert issubclass(unittest.TestCase, object)
        TOOLBOX.assertIsSubclass(
            unittest.TestCase, object
        )


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'extract TOOLBOX variable'


The :ref:`unittest.TestCase() instance<test_dir_unittest_testcase>` is now made once then used in every test for its `assert methods`_.

The problem with this solution is that anyone reading it has to know what the ``TOOLBOX`` :ref:`variable<what is a variable?>` points to at the beginning of the file_ to understand why the :ref:`calls<how to call a function with input>` work.

----

*********************************************************************************
extract TestUnittest object
*********************************************************************************

I can put the test :ref:`functions<what is a function?>` together in an :ref:`object<what is an object?>` since they are related.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add an :ref:`object<what is an object?>` named ``Unittest``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 4
    :emphasize-lines: 4, 6-7

    TOOLBOX = unittest.TestCase()


    class Unittest(object):

        def test_failure():
            TOOLBOX.assertEqual(True, False)


    def test_dir_unittest():

  this is a problem. I expect ``TOOLBOX.assertEqual(True, False)`` to fail since :ref:`True<test_what_is_true>` is not equal to :ref:`False<test_what_is_false>`

* I add ``Test`` to the name of the :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 4
    :emphasize-lines: 4-5

    TOOLBOX = unittest.TestCase()


    # class Unittest(object):
    class TestUnittest(object):

        def test_failure():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: TestUnittest.test_failure() takes 0
               positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to ``test_failure`` since I can use it if I do not want to add ``self`` to the :ref:`method definition<how to make a function>`. This way I do not send more information than what the :ref:`method<what is a method?>` needs when it does not use anything that belongs to the :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 4

    # class Unittest(object):
    class TestUnittest(object):

        @staticmethod
        def test_failure():
            TOOLBOX.assertEqual(True, False)


    def test_dir_unittest():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: True != False

* I change :ref:`False<test_what_is_false>` to :ref:`True<test_what_is_true>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 6-7

    # class Unittest(object):
    class TestUnittest(object):

        @staticmethod
        def test_failure():
            # TOOLBOX.assertEqual(True, False)
            TOOLBOX.assertEqual(True, True)


    def test_dir_unittest():


  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove ``test_failure``
* I move :ref:`test_dir_unittest` to replace ``test_failure`` as a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 4-9

    # class Unittest(object):
    class TestUnittest(object):

        def test_dir_unittest():
            reality = dir(unittest)
            my_expectation = [
                'BaseTestSuite', 'FunctionTestCase',
                'IsolatedAsyncioTestCase', 'SkipTest',
                ...

  .. caution:: Indentation matters in Python_. It is how it knows what blocks belong to what :ref:`function/method<what is a function?>`, :ref:`object<what is an object?>` or :ref:`module<what is a module?>` (Use 4 spaces)

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_dir_unittest()
        takes 0 positional arguments but 1 was given

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_dir_unittest`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 4

    # class Unittest(object):
    class TestUnittest(object):

        @staticmethod
        def test_dir_unittest():

  the test passes.

* I add a :ref:`call<how to call a function with input>` to the `assertNotEqual method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 30
    :emphasize-lines: 2

            assert reality == my_expectation
            TOOLBOX.assertNotEqual(reality, my_expectation)


    def test_dir_unittest_testcase():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`.

* I change assertNotEqual_ to assertEqual_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 30
    :emphasize-lines: 2-3

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            TOOLBOX.assertEqual(reality, my_expectation)


    def test_dir_unittest_testcase():

  the test passes.

* I move :ref:`test_dir_unittest_testcase` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 32
    :emphasize-lines: 3-7

            TOOLBOX.assertEqual(reality, my_expectation)

        def test_dir_unittest_testcase():
            reality = dir(unittest.TestCase)
            my_expectation = [
                '__call__', '__class__', '__delattr__',
                ...

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_dir_unittest_testcase()
        takes 0 positional arguments but 1 was given

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_dir_unittest_testcase`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 32
    :emphasize-lines: 3

            TOOLBOX.assertEqual(reality, my_expectation)

        @staticmethod
        def test_dir_unittest_testcase():

  the test passes.

* I add a :ref:`call<how to call a function with input>` to the `assertNotEqual method`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 84
    :emphasize-lines: 2

            assert reality == my_expectation
            TOOLBOX.assertNotEqual(reality, my_expectation)


    def test_assertIsNot():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`.

* I change assertNotEqual_ to assertEqual_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 84
    :emphasize-lines: 2-3

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            TOOLBOX.assertEqual(reality, my_expectation)


    def test_assertIsNot():

  the test passes.

* I indent (move with four spaces) :ref:`test_assertIsNot` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 86
    :emphasize-lines: 3-5

            TOOLBOX.assertEqual(reality, my_expectation)

        def test_assertIsNot():
            assert None is not False
            TOOLBOX.assertIsNot(None, False)


    def test_assertIs():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertIsNot()
        takes 0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 86
    :emphasize-lines: 3

            TOOLBOX.assertEqual(reality, my_expectation)

        @staticmethod
        def test_assertIsNot():

  the test passes.

* I move :ref:`test_assertIs` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 91
    :emphasize-lines: 3-5

            TOOLBOX.assertIsNot(None, False)

        def test_assertIs():
            assert False is False
            TOOLBOX.assertIs(False, False)


    def test_assertNotEqual():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertIs()
        takes 0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 91
    :emphasize-lines: 3

            TOOLBOX.assertIsNot(None, False)

        @staticmethod
        def test_assertIs():

  the test passes.

* I indent :ref:`test_assertNotEqual` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 3-5

            TOOLBOX.assertIs(False, False)

        def test_assertNotEqual():
            assert True != 0
            TOOLBOX.assertNotEqual(True, 0)


    def test_assertEqual():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertNotEqual()
        takes 0 positional arguments but 1 was given

  because ...

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 96
    :emphasize-lines: 3

            TOOLBOX.assertIs(False, False)

        @staticmethod
        def test_assertNotEqual():

  the test passes.

* I move :ref:`test_assertEqual` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101
    :emphasize-lines: 3-5

            TOOLBOX.assertNotEqual(True, 0)

        def test_assertEqual():
            assert 0.0 == 0.0
            TOOLBOX.assertEqual(0.0, 0.0)


    def test_assertNotIsInstance():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertEqual()
        takes 0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101
    :emphasize-lines: 3

            TOOLBOX.assertNotEqual(True, 0)

        @staticmethod
        def test_assertEqual():

  the test passes.

* I move :ref:`test_assertNotIsInstance` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 106
    :emphasize-lines: 3-9

            TOOLBOX.assertEqual(0.0, 0.0)

        def test_assertNotIsInstance():
            assert not isinstance(
                unittest.TestCase, unittest.TestCase
            )
            TOOLBOX.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )


    def test_assertIs_instance():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertNotIsInstance()
        takes 0 positional arguments but 1 was given

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 106
    :emphasize-lines: 3

            TOOLBOX.assertEqual(0.0, 0.0)

        @staticmethod
        def test_assertNotIsInstance():

  the test passes.

* I move :ref:`test_assertIs_instance` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 113
    :emphasize-lines: 6-7, 9-12

            TOOLBOX.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        def test_assertIs_instance():
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            TOOLBOX.assertIsInstance(
                an_instance, an_object
            )


    def test_assertNotIsSubclass():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertIs_instance()
        takes 0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 113
    :emphasize-lines: 5

            TOOLBOX.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        @staticmethod
        def test_assertIs_instance():

  the test passes.

* I move :ref:`test_assertNotIsSubclass` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 123
    :emphasize-lines: 5-11

            TOOLBOX.assertIsInstance(
                an_instance, an_object
            )

        def test_assertNotIsSubclass():
            assert not issubclass(
                unittest.TestCase, list
            )
            TOOLBOX.assertNotIsSubclass(
                unittest.TestCase, dict
            )


    def test_assertIs_subclass():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertNotIsSubclass()
        takes 0 positional arguments but 1 was given

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 123
    :emphasize-lines: 5

            TOOLBOX.assertIsInstance(
                an_instance, an_object
            )

        @staticmethod
        def test_assertNotIsSubclass():

  the test passes.

* I move :ref:`test_assertIs_subclass` to make it a :ref:`method<what is a method?>` of the :ref:`TestUnittest class<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 132
    :emphasize-lines: 5-9

            TOOLBOX.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        def test_assertIs_subclass():
            assert issubclass(unittest.TestCase, object)
            TOOLBOX.assertIsSubclass(
                unittest.TestCase, object
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError:
        TestUnittest.test_assertIs_subclass()
        takes 0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 132
    :emphasize-lines: 5

            TOOLBOX.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        @staticmethod
        def test_assertIs_subclass():

  the test passes.

----

* I add the ``TOOLBOX`` :ref:`variable<what is a variable?>` to :ref:`TestUnittest<extract TestUnittest object>` to make it an :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 4

    # class Unittest(object):
    class TestUnittest(object):

        TOOLBOX = unittest.TestCase()

        @staticmethod
        def test_dir_unittest():

* I use the new :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_dir_unittest`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 32
    :emphasize-lines: 4

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            # TOOLBOX.assertEqual(reality, my_expectation)
            self.TOOLBOX.assertEqual(reality, my_expectation)

        @staticmethod
        def test_dir_unittest_testcase():

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses of :ref:`test_dir_unittest`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 7-8

    # class Unittest(object):
    class TestUnittest(object):

        TOOLBOX = unittest.TestCase()

        @staticmethod
        # def test_dir_unittest():
        def test_dir_unittest(self):

  the terminal_ is my friend, and shows

  .. code-block:: python
    :caption: terminal

    E       fixture 'self' not found

* I remove the :ref:`staticmethod decorator<what is the staticmethod decorator?>` since I am using ``self`` in the :ref:`test_dir_unittest`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 7
    :emphasize-lines: 6

    # class Unittest(object):
    class TestUnittest(object):

        TOOLBOX = unittest.TestCase()

        # @staticmethod
        # def test_dir_unittest():
        def test_dir_unittest(self):
            reality = dir(unittest)

  the test is green again.

* I use the new :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_dir_unittest_testcase`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 88
    :emphasize-lines: 3-4

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            # TOOLBOX.assertEqual(reality, my_expectation)
            self.TOOLBOX.assertEqual(reality, my_expectation)

        @staticmethod
        def test_assertIsNot():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_dir_unittest_testcase`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 36
    :emphasize-lines: 3-5

            self.TOOLBOX.assertEqual(reality, my_expectation)

        # @staticmethod
        # def test_dir_unittest_testcase():
        def test_dir_unittest_testcase(self):
            reality = dir(unittest.TestCase)

  green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 94
    :emphasize-lines: 4-5

        @staticmethod
        def test_assertIsNot():
            assert None is not False
            # TOOLBOX.assertIsNot(None, False)
            self.TOOLBOX.assertIsNot(None, False)

        @staticmethod
        def test_assertIs():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 94
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertIsNot():
        def test_assertIsNot(self):

  the test is green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101
    :emphasize-lines: 4-5

        @staticmethod
        def test_assertIs():
            assert False is False
            # TOOLBOX.assertIs(False, False)
            self.TOOLBOX.assertIs(False, False)

        @staticmethod
        def test_assertNotEqual():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 101
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertIs():
        def test_assertIs(self):

  green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 108
    :emphasize-lines: 4-5

        @staticmethod
        def test_assertNotEqual():
            assert True != 0
            # TOOLBOX.assertNotEqual(True, 0)
            self.TOOLBOX.assertNotEqual(True, 0)

        @staticmethod
        def test_assertEqual():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 108
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertNotEqual():
        def test_assertNotEqual(self):

  the test is green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 115
    :emphasize-lines: 4-5

        @staticmethod
        def test_assertEqual():
            assert 0.0 == 0.0
            # TOOLBOX.assertEqual(0.0, 0.0)
            self.TOOLBOX.assertEqual(0.0, 0.0)

        @staticmethod
        def test_assertNotIsInstance():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 115
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertEqual():
        def test_assertEqual(self):

  green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 122
    :emphasize-lines: 6-7

        @staticmethod
        def test_assertNotIsInstance():
            assert not isinstance(
                unittest.TestCase, unittest.TestCase
            )
            # TOOLBOX.assertNotIsInstance(
            self.TOOLBOX.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        @staticmethod
        def test_assertIs_instance():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 122
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertNotIsInstance():
        def test_assertNotIsInstance(self):

  the test is green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 133
    :emphasize-lines: 7-8

        @staticmethod
        def test_assertIs_instance():
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            # TOOLBOX.assertIsInstance(
            self.TOOLBOX.assertIsInstance(
                an_instance, an_object
            )

        @staticmethod
        def test_assertNotIsSubclass():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 133
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertIs_instance():
        def test_assertIs_instance(self):

  the test is green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 145
    :emphasize-lines: 6-7

        @staticmethod
        def test_assertNotIsSubclass():
            assert not issubclass(
                unittest.TestCase, list
            )
            # TOOLBOX.assertNotIsSubclass(
            self.TOOLBOX.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        @staticmethod
        def test_assertIs_subclass():

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 145
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertNotIsSubclass():
        def test_assertNotIsSubclass(self):

  the test is green again.

* I use the :ref:`object attribute<what is an object attribute?>` for ``TOOLBOX`` in :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 156
    :emphasize-lines: 4-5

        @staticmethod
        def test_assertIs_subclass():
            assert issubclass(unittest.TestCase, object)
            # TOOLBOX.assertIsSubclass(
            self.TOOLBOX.assertIsSubclass(
                unittest.TestCase, object
            )


    # Exceptions seen

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses and comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>` for :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 156
    :emphasize-lines: 1-3

        # @staticmethod
        # def test_assertIs_subclass():
        def test_assertIs_subclass(self):

  the test is green again.

* I remove the ``TOOLBOX`` :ref:`variable<what is a variable?>` because it is no longer used

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:

    import unittest


    # class Unittest(object):
    class TestUnittest(object):

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'extract TestUnittest object'

----

*********************************************************************************
use unittest.TestCase
*********************************************************************************

I can use the `unittest.TestCase class`_ as a parent of the :ref:`TestUnittest class<extract TestUnittest object>` which will allow me to use ``self`` to access its :ref:`attributes and methods<test_dir_unittest_testcase>`.

It also means I will not need the ``TOOLBOX`` :ref:`object attribute<what is an object attribute?>` which points to an :ref:`instance<how to test if something is an instance>` of the `unittest.TestCase class`_.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I change the :ref:`call<how to call a function with input>` to the `assertEqual method`_ in :ref:`test_dir_unittest`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 30
    :emphasize-lines: 4-5

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            # TOOLBOX.assertEqual(reality, my_expectation)
            # self.TOOLBOX.assertEqual(reality, my_expectation)
            self.assertEqual(reality, my_expectation)

        # @staticmethod
        # def test_dir_unittest_testcase():
        def test_dir_unittest_testcase(self):

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'TestUnittest' object
                    has no attribute 'assertEqual'

* I add :ref:`AttributeError<what causes AttributeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 164
    :emphasize-lines: 5
    :emphasize-text: AttributeError

    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add `unittest.TestCase`_ as the parent of the :ref:`TestUnittest class<extract TestUnittest object>` so that it can :ref:`have all the attributes and methods<what is an object?>` of `unittest.TestCase`_

.. code-block:: python
  :caption: unittest/tests/test_unittest.py
  :lineno-start: 4
  :emphasize-lines: 2-3

  # class Unittest(object):
  # class TestUnittest(object):
  class TestUnittest(unittest.TestCase):

      TOOLBOX = unittest.TestCase()

      # @staticmethod
      # def test_dir_unittest():
      def test_dir_unittest(self):
          reality = dir(unittest)

the test passes because

* :ref:`TestUnittest<extract TestUnittest object>` is now a :ref:`subclass (child)<how to test if something is a subclass>` of the `unittest.TestCase class`_.
* :ref:`children inherit the attributes and methods of their parents<what is an object?>`.
* ``self`` is :ref:`TestUnittest()<extract TestUnittest object>` inside :ref:`TestUnittest<extract TestUnittest object>`.
* ``self`` has all the :ref:`attributes and methods of unittest.TestCase<test_dir_unittest_testcase>` because `unittest.TestCase`_ is the :ref:`parent class<what is an object?>`.

.. code-block:: shell

  class TestUnittest(unittest.TestCase):
  └── def test_dir_unittest(self):
      │   ...
      └── self.assertEqual(reality, my_expectation)
          └── TestUnittest().assertEqual(reality, my_expectation)
              └── unittest.TestCase().assertEqual(
                        reality, my_expectation
                  )
                  └── unittest
                      └── class TestCase():
                          └── def assertEqual(self, first, second):
                              ├── first  = reality
                              ├── second = my_expectation
                              ...

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from :ref:`test_dir_unittest` and :ref:`TestUnittest<extract TestUnittest object>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :linenos:

    import unittest


    class TestUnittest(unittest.TestCase):

        TOOLBOX = unittest.TestCase()

        def test_dir_unittest(self):
            reality = dir(unittest)
            my_expectation = [

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 26

            ]
            assert reality == my_expectation
            self.assertEqual(reality, my_expectation)

        # @staticmethod
        # def test_dir_unittest_testcase():
        def test_dir_unittest_testcase(self):

* I add an :ref:`assertion<what is an assertion?>` to :ref:`test_assertIs_subclass` to show that :ref:`TestUnittest<extract TestUnittest object>` is a :ref:`subclass<how to test if something is a subclass>` of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 148
    :emphasize-lines: 9-11

        # @staticmethod
        # def test_assertIs_subclass():
        def test_assertIs_subclass(self):
            assert issubclass(unittest.TestCase, object)
            # TOOLBOX.assertIsSubclass(
            self.TOOLBOX.assertIsSubclass(
                unittest.TestCase, object
            )
            self.assertNotIsSubclass(
                TestUnittest, unittest.TestCase
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'tests.test_unittest.TestUnittest'>
        is a subclass of
        <class 'unittest.case.TestCase'>

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 148
    :emphasize-lines: 9-10

        # @staticmethod
        # def test_assertIs_subclass():
        def test_assertIs_subclass(self):
            assert issubclass(unittest.TestCase, object)
            # TOOLBOX.assertIsSubclass(
            self.TOOLBOX.assertIsSubclass(
                unittest.TestCase, object
            )
            # self.assertNotIsSubclass(
            self.assertIsSubclass(
                TestUnittest, unittest.TestCase
            )


    # Exceptions seen

  the test passes.

  .. code-block:: shell

    class TestUnittest(unittest.TestCase):
    └── def test_assertIs_subclass(self):
        │   ...
        └── self.assertIsSubclass(TestUnittest, unittest.TestCase)
            └── TestUnittest().assertIsSubclass(
                    TestUnittest, unittest.TestCase
                )
                └── unittest.TestCase().assertIsSubclass(
                        TestUnittest, unittest.TestCase
                    )
                    └── unittest
                        └── class TestCase():
                            └── def assertIsSubclass(
                                    self, cls, superclass
                                ):
                                ├── cls        = TestUnittest
                                ├── superclass = unittest.TestCase
                                ...

* I change ``self.TOOLBOX.assertIsSubclass`` to ``self.assertIsSubclass``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 148
    :emphasize-lines: 6-7

        # @staticmethod
        # def test_assertIs_subclass():
        def test_assertIs_subclass(self):
            assert issubclass(unittest.TestCase, object)
            # TOOLBOX.assertIsSubclass(
            # self.TOOLBOX.assertIsSubclass(
            self.assertIsSubclass(
                unittest.TestCase, object
            )
            # self.assertNotIsSubclass(
            self.assertIsSubclass(
                TestUnittest, unittest.TestCase
            )


    # Exceptions seen

  the test is still green.

* I remove the commented lines from :ref:`test_assertIs_subclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 144

            self.TOOLBOX.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        def test_assertIs_subclass(self):
            assert issubclass(unittest.TestCase, object)
            self.assertIsSubclass(
                unittest.TestCase, object
            )
            self.assertIsSubclass(
                TestUnittest, unittest.TestCase
            )


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

* I change the :ref:`call<how to call a function with input>` to the `assertNotIsSubclass method`_ in :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 137
    :emphasize-lines: 8-9

        # @staticmethod
        # def test_assertNotIsSubclass():
        def test_assertNotIsSubclass(self):
            assert not issubclass(
                unittest.TestCase, list
            )
            # TOOLBOX.assertNotIsSubclass(
            # self.TOOLBOX.assertNotIsSubclass(
            self.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        def test_assertIs_subclass(self):

  still green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertNotIsSubclass(self):
          │   ...
          └── self.assertNotIsSubclass(unittest.TestCase, dict)
              └── TestUnittest().assertNotIsSubclass(
                      unittest.TestCase, dict
                  )
                  └── unittest.TestCase().assertNotIsSubclass(
                          unittest.TestCase, dict
                      )
                      └── unittest
                          └── class TestCase():
                              └── def assertNotIsSubclass(
                                      self, cls, superclass
                                  ):
                                  ├── cls        = unittest.TestCase
                                  ├── superclass = dict
                                  ...

* I remove the commented lines from :ref:`test_assertNotIsSubclass`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 133

            self.TOOLBOX.assertIsInstance(
                an_instance, an_object
            )

        def test_assertNotIsSubclass(self):
            assert not issubclass(
                unittest.TestCase, list
            )
            self.assertNotIsSubclass(
                unittest.TestCase, dict
            )

        def test_assertIs_subclass(self):

* I add an :ref:`assertion<what is an assertion?>` to :ref:`test_assertIs_instance` to show that ``self`` in the :ref:`TestUnittest class<extract TestUnittest object>` is an :ref:`instance<how to test if something is an instance>` of the `unittest.TestCase class`_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 125
    :emphasize-lines: 12-14

        # @staticmethod
        # def test_assertIs_instance():
        def test_assertIs_instance(self):
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            # TOOLBOX.assertIsInstance(
            self.TOOLBOX.assertIsInstance(
                an_instance, an_object
            )
            self.assertNotIsInstance(
                self, unittest.TestCase
            )

        def test_assertNotIsSubclass(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <
            tests.test_unittest.TestUnittest
            testMethod=test_assertIs_instance
        > is an instance of
        <class 'unittest.case.TestCase'>

* I change assertNotIsInstance_ to assertIsInstance_

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 125
    :emphasize-lines: 13-14

        # @staticmethod
        # def test_assertIs_instance():
        def test_assertIs_instance(self):
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            # TOOLBOX.assertIsInstance(
            # self.TOOLBOX.assertIsInstance(
            self.TOOLBOX.assertIsInstance(
                an_instance, an_object
            )
            # self.assertNotIsInstance(
            self.assertIsInstance(
                self, unittest.TestCase
            )

        def test_assertNotIsSubclass(self):

  the test passes.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertIs_instance(self):
          │   ...
          └── self.assertIsInstance(self, unittest.TestCase)
              └── TestUnittest().assertIsInstance(
                      self, unittest.TestCase
                  )
                  └── unittest.TestCase().assertIsInstance(
                          self, unittest.TestCase
                      )
                      └── unittest
                          └── class TestCase():
                              └── def assertIsInstance(
                                      self, obj, cls
                                  ):
                                  ├── obj = self
                                  ├── cls = unittest.TestCase
                                  ...

* I change ``self.TOOLBOX.assertIsInstance`` to ``self.assertIsInstance``

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 125
    :emphasize-lines: 10-11

        # @staticmethod
        # def test_assertIs_instance():
        def test_assertIs_instance(self):
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            # TOOLBOX.assertIsInstance(
            # self.TOOLBOX.assertIsInstance(
            # self.TOOLBOX.assertIsInstance(
            self.assertIsInstance(
                an_instance, an_object
            )
            # self.assertNotIsInstance(
            self.assertIsInstance(
                self, unittest.TestCase
            )

        def test_assertNotIsSubclass(self):

* I remove the commented lines from :ref:`test_assertIs_instance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 121

            self.TOOLBOX.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        def test_assertIs_instance(self):
            an_object = unittest.TestCase
            an_instance = an_object()

            assert isinstance(an_instance, an_object)
            self.assertIsInstance(
                an_instance, an_object
            )
            self.assertIsInstance(
                self, unittest.TestCase
            )

        def test_assertNotIsSubclass(self):

* I change the :ref:`call<how to call a function with input>` to the `assertNotIsInstance method`_ in :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 114
    :emphasize-lines: 8-9

        # @staticmethod
        # def test_assertNotIsInstance():
        def test_assertNotIsInstance(self):
            assert not isinstance(
                unittest.TestCase, unittest.TestCase
            )
            # TOOLBOX.assertNotIsInstance(
            # self.TOOLBOX.assertNotIsInstance(
            self.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        def test_assertIs_instance(self):

  the test is still green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertNotIsInstance(self):
          │   ...
          └── self.assertNotIsInstance(
                  unittest.TestCase, unittest.TestCase
              )
              └── TestUnittest().assertNotIsInstance(
                      unittest.TestCase, unittest.TestCase
                  )
                  └── unittest.TestCase().assertNotIsInstance(
                          unittest.TestCase, unittest.TestCase
                      )
                      └── unittest
                          └── class TestCase():
                              └── def assertNotIsInstance(
                                      self, obj, cls
                                  ):
                                  ├── obj = unittest.TestCase
                                  ├── cls = unittest.TestCase
                                  ...

* I remove the commented lines from :ref:`test_assertNotIsInstance`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 112

            self.TOOLBOX.assertEqual(0.0, 0.0)

        def test_assertNotIsInstance(self):
            assert not isinstance(
                unittest.TestCase, unittest.TestCase
            )
            self.assertNotIsInstance(
                unittest.TestCase, unittest.TestCase
            )

        def test_assertIs_instance(self):

* I change the :ref:`call<how to call a function with input>` to assertEqual_ in :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 107
    :emphasize-lines: 6-7

        # @staticmethod
        # def test_assertEqual():
        def test_assertEqual(self):
            assert 0.0 == 0.0
            # TOOLBOX.assertEqual(0.0, 0.0)
            # self.TOOLBOX.assertEqual(0.0, 0.0)
            self.assertEqual(0.0, 0.0)

        def test_assertNotIsInstance(self):

  still green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertEqual(self):
          │   ...
          └── self.assertEqual(0.0, 0.0)
              └── TestUnittest().assertEqual(0.0, 0.0)
                  └── unittest.TestCase().assertEqual(0.0, 0.0)
                      └── unittest
                          └── class TestCase():
                              └── def assertEqual(
                                      self, first, second
                                  ):
                                  ├── first  = 0.0
                                  ├── second = 0.0
                                  ...

* I remove the commented lines from :ref:`test_assertEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 105

            self.TOOLBOX.assertNotEqual(True, 0)

        def test_assertEqual(self):
            assert 0.0 == 0.0
            self.assertEqual(0.0, 0.0)

        def test_assertNotIsInstance(self):

* I change the :ref:`call<how to call a function with input>` to the `assertNotEqual method`_ in :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 100
    :emphasize-lines: 6-7

        # @staticmethod
        # def test_assertNotEqual():
        def test_assertNotEqual(self):
            assert True != 0
            # TOOLBOX.assertNotEqual(True, 0)
            # self.TOOLBOX.assertNotEqual(True, 0)
            self.assertNotEqual(True, 0)

        def test_assertEqual(self):

  still green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertNotEqual(self):
          │   ...
          └── self.assertNotEqual(True, 0)
              └── TestUnittest().assertNotEqual(True, 0)
                  └── unittest.TestCase().assertNotEqual(True, 0)
                      └── unittest
                          └── class TestCase():
                              └── def assertNotEqual(
                                      self, first, second
                                  ):
                                  ├── first  = True
                                  ├── second = 0
                                  ...

* I remove the commented lines from :ref:`test_assertNotEqual`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 98

            self.TOOLBOX.assertIs(False, False)

        def test_assertNotEqual(self):
            assert True != 0
            self.assertNotEqual(True, 0)

        def test_assertEqual(self):

* I change the :ref:`call<how to call a function with input>` to the `assertIs method`_ in :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 93
    :emphasize-lines: 6-7

        # @staticmethod
        # def test_assertIs():
        def test_assertIs(self):
            assert False is False
            # TOOLBOX.assertIs(False, False)
            # self.TOOLBOX.assertIs(False, False)
            self.assertIs(False, False)

        def test_assertNotEqual(self):

  green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertIs(self):
          │   ...
          └── self.assertIs(False, False)
              └── TestUnittest().assertIs(False, False)
                  └── unittest.TestCase().assertIs(False, False)
                      └── unittest
                          └── class TestCase():
                              └── def assertIs(
                                      self, expr1, expr2
                                  ):
                                  ├── expr1 = False
                                  ├── expr2 = False
                                  ...

* I remove the commented lines from :ref:`test_assertIs`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 91

            self.TOOLBOX.assertIsNot(None, False)

        def test_assertIs(self):
            assert False is False
            self.assertIs(False, False)

        def test_assertNotEqual(self):

* I change the :ref:`call<how to call a function with input>` to the `assertIsNot method`_ in :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 86
    :emphasize-lines: 6-7

        # @staticmethod
        # def test_assertIsNot():
        def test_assertIsNot(self):
            assert None is not False
            # TOOLBOX.assertIsNot(None, False)
            # self.TOOLBOX.assertIsNot(None, False)
            self.assertIsNot(None, False)

        def test_assertIs(self):

  the test is still green.

  .. code-block:: shell

      class TestUnittest(unittest.TestCase):
      └── def test_assertIsNot(self):
          │   ...
          └── self.assertIsNot(None, False)
              └── TestUnittest().assertIsNot(None, False)
                  └── unittest.TestCase().assertIsNot(None, False)
                      └── unittest
                          └── class TestCase():
                              └── def assertIsNot(
                                      self, expr1, expr2
                                  ):
                                  ├── expr1 = None
                                  ├── expr2 = False
                                  ...

* I remove the commented lines from :ref:`test_assertIsNot`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 84

            self.TOOLBOX.assertEqual(reality, my_expectation)

        def test_assertIsNot(self):
            assert None is not False
            self.assertIsNot(None, False)

        def test_assertIs(self):

* I change the :ref:`call<how to call a function with input>` to the `assertEqual method`_ in :ref:`test_dir_unittest_testcase`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 81
    :emphasize-lines: 4-5

            assert reality == my_expectation
            # TOOLBOX.assertNotEqual(reality, my_expectation)
            # TOOLBOX.assertEqual(reality, my_expectation)
            # self.TOOLBOX.assertEqual(reality, my_expectation)
            self.assertEqual(reality, my_expectation)

        def test_assertIsNot(self):

  the test is still green.

* I remove the commented lines from :ref:`test_dir_unittest_testcase`

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 27

            assert reality == my_expectation
            self.assertEqual(reality, my_expectation)

        def test_dir_unittest_testcase(self):
            reality = dir(unittest.TestCase)
            my_expectation = [

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 80

            ]
            assert reality == my_expectation
            self.assertEqual(reality, my_expectation)

        def test_assertIsNot(self):

* I remove the ``TOOLBOX`` :ref:`object attribute<what is an object attribute?>` since it is no longer used

  .. code-block:: python
    :caption: unittest/tests/test_unittest.py
    :lineno-start: 4

    class TestUnittest(unittest.TestCase):

        def test_dir_unittest(self):

  all the tests are still passing.

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'use unittest.TestCase'




----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_unittest.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``unittest``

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

I can write tests with the `unittest.TestCase class`_ which comes with `assert methods`_ I can use in place of basic :ref:`assert statements<what is an assertion?>`:

======================================================= ===============================
:ref:`assertIsNot<test_assertIsNot>`                    ``assert X is not Y``
:ref:`assertIs<test_assertIs>`                          ``assert X is Y``
:ref:`assertNotEqual<test_assertNotEqual>`              ``assert X != Y``
:ref:`assertEqual<test_assertEqual>`                    ``assert X == Y``
:ref:`assertNotIsInstance<test_assertNotIsInstance>`    ``assert not isinstance(X, Y)``
:ref:`assertIsInstance<test_assertIs_instance>`         ``assert isinstance(X, Y)``
:ref:`assertNotIsSubclass<test_assertNotIsSubclass>`    ``assert not issubclass(X, Y)``
:ref:`assertIsSubclass<test_assertIs_subclass>`         ``assert issubclass(X, Y)``
======================================================= ===============================

:ref:`How many questions can you answer about unittest?<questions about unittest>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

* :ref:`Do you want to see all the CODE I typed in this chapter?<another way to write tests: tests>`
* `click here to see the source code for unittest`_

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

Would you like to test the other projects with unittest?

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../exceptions/AssertionError/AssertionError_w_unittest
  ../objects/inheritance_w_unittest
  ../functions/functions_w_unittest
  ../how_to/make_person/make_person_w_unittest
  ../how_to/telephone/telephone_w_unittest

:ref:`Would you like to test the assertion_error project with unittest?<test AssertionError with unittest>`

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
