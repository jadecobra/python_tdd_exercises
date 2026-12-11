.. meta::
  :description: Learn Python functions with TDD in the functions project: write nested def + pass, bare return, and explicit return None inside pytest tests; see that every function returns None by default (as if it had an invisible return None); prove a return statement exits immediately so later lines are dead code; then write a constant function that always returns 'the same thing' and switch the assert from is None to ==. Encounter NameError name 'w_pass' is not defined, TypeError 'NoneType' object is not callable when calling before defining, and AssertionError cores like assert None is 0 and assert 'something' is None. RED/GREEN/REFACTOR with uv, pytest-watcher, and git. Part of Jacob Itegboje's Pumping Python series.
  :keywords: Jacob Itegboje, Pumping Python, python functions for beginners, learn functions with TDD, def pass return python, functions return None by default, return statement exits immediately, dead code after return, constant function python, return None invisible, bare assert is None, NameError name 'w_pass' is not defined, TypeError NoneType object is not callable, AssertionError assert None is 0, assert 'the same thing' is None, uv pytest-watcher functions project, test_functions.py nested functions

.. include:: ../links.rst

.. _function: https://docs.python.org/3/glossary.html#term-function
.. _functions: :ref:`function<what is a function?>`
.. _arguments: argument_
.. _return: https://docs.python.org/3/reference/simple_stmts.html#the-return-statement
.. _return statement: return_
.. _return statements: return_

#################################################################################
what is a function?
#################################################################################

A function_ is code that is callable_, this means I can write code to do something one time, and call the name for it to do that thing at a different time from when I write it.

functions_ can make code simpler, easier to read, test, reuse, maintain and improve - all the good things.

----

*********************************************************************************
how to make a function
*********************************************************************************

functions_ are made with

* the def_ keyword
* a name
* parentheses and a colon at the end
* the code that makes up the :ref:`function<what is a function?>` (its body) comes after the colon

.. code-block:: python

  def name_of_function():
      the body of the function
      ...

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/functions/tests/test_functions_what_is_a_function.py
  :language: python
  :linenos:
  :caption: functions/tests/test_functions.py
  :lines: 1-19

.. literalinclude:: ../code/functions/tests/test_functions_what_is_a_function.py
  :language: python
  :lineno-start: 22
  :caption: functions/tests/test_functions.py
  :lines: 22-

*********************************************************************************
questions about functions
*********************************************************************************

* :ref:`what is a function?<what is a function?>`
* :ref:`what do functions return by default?<test_making_a_function_w_return_none>`
* :ref:`what happens after a function returns?<test_what_happens_after_functions_return>`
* :ref:`what is a constant function?<test_constant_function>`

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``functions``
* I open a terminal_
* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init functions

  the terminal_ shows

  .. code-block:: shell
    :caption:

    Initialized project `functions`
    at `.../pumping_python/functions`

  then goes back to the command line.

* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd functions

  the terminal_ shows I am in the ``functions`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/functions

* I `make a directory`_ for the tests

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    mkdir tests

  the terminal_ goes back to the command line.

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

  the terminal_ goes back to the command line.

* I make an empty file_ for the tests in the ``tests`` folder_

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        touch tests/test_functions.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_functions.py

  the terminal_ goes back to the command line.

* I open ``test_functions.py`` from the ``tests`` folder_

* I add :ref:`the first failing test<test_failure>` to ``test_functions.py``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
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

  the terminal_ shows that it installed `pytest-watcher`_ and its dependencies.

* I add the new files_ and folders_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

  the terminal_ goes back to the command line.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message 'setup project'

  the terminal_ shows a summary of the changes then goes back to the command line.

* I use `pytest-watcher`_ to run the tests automatically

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

    test_functions.py:2: AssertionError
    ================ short test summary info =================
    FAILED test_functions.py::test_failure - assert False is True
    =================== 1 failed in X.YZs ====================

  because :ref:`False<test_what_is_false>` is NOT :ref:`True<test_what_is_true>`

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``test_functions.py``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 5-6
    :emphasize-text: AssertionError

    def test_failure():
        assert False is True


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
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
test_making_a_function_w_pass
*********************************************************************************

The simplest :ref:`function<what is a function?>` I can make is with the pass_ keyword.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I change ``test_failure`` to :ref:`test_making_a_function_w_pass`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 1-2

    def test_making_a_function_w_pass():
        w_pass


    # Exceptions seen
    # AssertionError

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python

    >       w_pass
    E       NameError: name 'w_pass' is not defined

  because Python_ does not know what I mean by ``w_pass`` since I do not have a definition for it in ``test_functions.py``.

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 5
    :emphasize-lines: 3
    :emphasize-text: NameError

    # Exceptions seen
    # AssertionError
    # NameError

----

*********************************************************************************
what is a variable?
*********************************************************************************

I can define a name in Python with a variable. A variable is a name that is used to point to an :ref:`object<what is an object?>`. For example, in Mathematics_ we use ``x`` for any number.

Every time I use the name, Python_ uses the :ref:`object<what is an object?>` I pointed the name to.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``w_pass`` to a :ref:`variable<what is a variable?>` by pointing it to :ref:`None (the simplest object)<what is None?>`

.. code-block:: python
  :linenos:
  :emphasize-lines: 2-3

  def test_making_a_function_w_pass():
      # w_pass
      w_pass = None


  # Exceptions seen
  # AssertionError
  # NameError

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 4

    def test_making_a_function_w_pass():
        # w_pass
        w_pass = None
        assert w_pass is 0


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert None is 0

  because ``w_pass`` points to :ref:`None<what is None?>`. Using substitution

  .. code-block:: python

    w_pass = None
    assert w_pass is 0
    assert None   is 0

  which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`None is not the same object as an integer (whole number without decimals)<test_assertion_error_w_none>`.

* I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 4-5

    def test_making_a_function_w_pass():
        # w_pass
        w_pass = None
        # assert w_pass is 0
        assert w_pass is None


    # Exceptions seen

  the test passes.

----

*********************************************************************************
how to call a function
*********************************************************************************

I can call a :ref:`function<what is a function?>` by placing parentheses (``()``) to the right of the name when I use it after it is :ref:`defined<how to make a function>`.

.. code-block:: python

  name_of_function()

A call to a :ref:`function<what is a function?>` gets the output of the :ref:`function<what is a function?>`

.. code-block:: python

  name_of_function() -> output_object

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add parentheses to the :ref:`assertion<what is an assertion?>` to :ref:`call<how to call a function>` ``w_pass`` inside :ref:`test_making_a_function_w_pass`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 6

    def test_making_a_function_w_pass():
        # w_pass
        w_pass = None
        # assert w_pass is 0
        # assert w_pass is None
        assert w_pass() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because the :ref:`assertion calls<how to call a function>` ``w_pass`` which points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`. Using substitution

  .. code-block:: python

    w_pass = None # point the name to the object
    w_pass()      # call the name
    None()        # substitute the value for the name

  ``None()`` raises :ref:`TypeError<what causes TypeError?>`.

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 9
    :emphasize-lines: 4
    :emphasize-text: TypeError

    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I use the def_ and pass_ keywords to make ``w_pass`` the simplest :ref:`function<what is a function?>` I can make

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 3, 6-7

    def test_making_a_function_w_pass():
        # w_pass
        # w_pass = None
        # assert w_pass is 0
        # assert w_pass is None
        def w_pass():
            pass

        assert w_pass() is None


    # Exceptions seen

  - The :ref:`assertion<what is an assertion?>` - ``assert w_pass() is None`` checks if the result of a :ref:`call<how to call a function>` to the ``w_pass`` :ref:`function<what is a function?>`, is the same :ref:`object<what is an object?>` as :ref:`None<what is None?>`.
  - The :ref:`function definition<how to make a function>` simply says pass_ and the test passes.
  - pass_ is a keyword that allows the :ref:`function definition<how to make a function>` to follow Python_ language rules (the :ref:`function<what is a function?>` must have a body).
  - The test passes because :ref:`all functions return None by default, as if they have an invisible line that says return None<test_making_a_function_w_return_none>`, so I get :ref:`None<what is None?>` when I :ref:`call<how to call a function>` ``w_pass``

    .. code-block:: shell

      w_pass() -> None
      └── def w_pass():
          └── pass

    which leads me to the next test, but first cleanup time.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:

    def test_making_a_function_w_pass():
        def w_pass():
            pass

        assert w_pass() is None


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

* I open another terminal_ then `change directory`_ to ``functions``

  .. code-block:: python

    cd functions

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_making_a_function_w_pass'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can make a function with pass<test_making_a_function_w_pass>`.

----

*********************************************************************************
test_making_a_function_w_return
*********************************************************************************

I can also make a function with a `return statement`_.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a new test with ``w_return``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:
    :emphasize-lines: 8-9

    def test_making_a_function_w_pass():
        def w_pass():
            pass

        assert w_pass() is None


    def test_making_a_function_w_return():
        w_return


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    >       w_return
    E       NameError: name 'w_return' is not defined

  because Python_ does not know what I mean by ``w_return`` since I do not have a definition for it in ``test_functions.py``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``w_return`` to a :ref:`variable<what is a variable?>` by pointing it to :ref:`None (the simplest object)<what is None?>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 8
  :emphasize-lines: 2-3

  def test_making_a_function_w_return():
      # w_return
      w_return = None


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for ``w_return``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 4

    def test_making_a_function_w_return():
        # w_return
        w_return = None
        assert w_return is 1


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert None is 1

  because ``w_return`` points to :ref:`None<what is None?>`. Using substitution

  .. code-block:: python

    w_return = None
    assert w_return is 1
    assert None     is 1

  which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`None is not the same object as an integer (whole number without decimals)<test_assertion_error_w_none>`.

* I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 4-5

    def test_making_a_function_w_return():
        # w_return
        w_return = None
        # assert w_return is 1
        assert w_return is None


    # Exceptions seen

  the test passes.

* I add parentheses to :ref:`call<how to call a function>` ``w_return`` inside :ref:`test_making_a_function_w_return`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 6

    def test_making_a_function_w_return():
        # w_return
        w_return = None
        # assert w_return is 1
        # assert w_return is None
        assert w_return() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because the :ref:`assertion calls<how to call a function>` ``w_return`` which points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`. Using substitution

  .. code-block:: python

    w_return = None # point the name to the object
    w_return()      # call the name
    None()          # substitute the value for the name

  ``None()`` raises :ref:`TypeError<what causes TypeError?>`.

* I use the def_ and pass_ keywords to change ``w_return`` to the simplest :ref:`function<what is a function?>` I can make

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 3, 6-7

    def test_making_a_function_w_return():
        # w_return
        # w_return = None
        # assert w_return is 1
        # assert w_return is None
        def w_return():
            pass

        assert w_return() is None


    # Exceptions seen

  the test passes.

----

*********************************************************************************
the return statement
*********************************************************************************

The return_ keyword is used to define what a :ref:`function<what is a function?>` gives as output when it is :ref:`called<how to call a function>`.

functions_ are made with

* the def_ keyword
* a name
* parentheses and a colon at the end
* the code that makes up the :ref:`function<what is a function?>` (its body)
* the `return statement`_ to define the output when the :ref:`function is called<how to call a function>`.

.. code-block:: python

  def name_of_function():
      the body of the function
      return

* I change pass_ to a `return statement`_ with the return_ keyword

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 7-8

    def test_making_a_function_w_return():
        # w_return
        # w_return = None
        # assert w_return is 1
        # assert w_return is None
        def w_return():
            # pass
            return

        assert w_return() is None


    # Exceptions seen

  - The :ref:`assertion<what is an assertion?>` - ``assert w_return() is None`` checks if the result of a :ref:`call<how to call a function>` to ``w_return``, is the same :ref:`object<what is an object?>` as :ref:`None<what is None?>`.
  - The :ref:`function definition<how to make a function>` simply says return_ and the test passes.
  - return_ is a keyword that defines what the :ref:`function<what is a function?>` gives as output.
  - The test is still green because I get :ref:`None<what is None?>` when I :ref:`call<how to call a function>` the ``w_return`` :ref:`function<what is a function?>`

    .. code-block:: shell

      w_return() -> None
      └── def w_return():
          └── return

* I remove the commented lines

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :linenos:

    def test_making_a_function_w_pass():
        def w_pass():
            pass

        assert w_pass() is None


    def test_making_a_function_w_return():
        def w_return():
            return

        assert w_return() is None


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_making_a_function_w_return'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can make a function with a return statement<test_making_a_function_w_return>`.

I have two :ref:`functions<what is a function?>` with different statements, and the tests show that they both return :ref:`None<what is None?>`

.. code-block:: python

  def w_pass():
      pass

.. code-block:: python

  def w_return():
      return

their contents are different, their results are the same because ":ref:`all functions return None by default, as if they have an invisible line that says return None<test_making_a_function_w_return_none>`", which leads me to the next test.


----

*********************************************************************************
test_making_a_function_w_return_none
*********************************************************************************

I can make a :ref:`function<what is a function?>` with a `return statement`_ that says exactly what the :ref:`function<what is a function?>` returns.

.. code-block:: python

  def name_of_function():
      the body of the function
      return output

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test with ``w_return_none``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8
    :emphasize-lines: 8-9

    def test_making_a_function_w_return():
        def w_return():
            return

        assert w_return() is None


    def test_making_a_function_w_return_none():
        w_return_none


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'w_return_none' is not defined

  because Python_ does not know what I mean by ``w_return_none`` since I do not have a definition for it in this file_.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``w_return_none`` to a :ref:`variable<what is a variable?>` by pointing it to :ref:`None (the simplest object)<what is None?>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 15
  :emphasize-lines: 2-3

  def test_making_a_function_w_return_none():
      # w_return_none
      w_return_none = None


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for ``w_return_none``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 4

    def test_making_a_function_w_return_none():
        # w_return_none
        w_return_none = None
        assert w_return_none is 2


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert None is 2

  because ``w_return_none`` points to :ref:`None<what is None?>`. Using substitution

  .. code-block:: python

    w_return_none = None
    assert w_return_none is 2
    assert None          is 2

  which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`None is not the same object as an integer (a whole number without decimals)<test_assertion_error_w_none>`.

* I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 4-5

    def test_making_a_function_w_return_none():
        # w_return_none
        w_return_none = None
        # assert w_return_none is 2
        assert w_return_none is None


    # Exceptions seen

  the test passes.

* I add parentheses to :ref:`call<how to call a function>` ``w_return_none`` inside :ref:`test_making_a_function_w_return_none`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 6

    def test_making_a_function_w_return_none():
        # w_return_none
        w_return_none = None
        # assert w_return_none is 2
        # assert w_return_none is None
        assert w_return_none() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because the :ref:`assertion calls<how to call a function>` ``w_return_none`` which points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`. Using substitution

  .. code-block:: python

    w_return_none = None # point the name to the object
    w_return_none()      # call the name
    None()               # substitute the value for the name

  ``None()`` raises :ref:`TypeError<what causes TypeError?>`.

* I change ``w_return_none`` to a :ref:`function<what is a function?>` with the def_ and return_ keywords

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 3, 6-7

    def test_making_a_function_w_return_none():
        # w_return_none
        # w_return_none = None
        # assert w_return_none is 2
        # assert w_return_none is None
        def w_return_none():
            return

        assert w_return_none() is None


    # Exceptions seen

  the test passes.

* I add :ref:`None<what is None?>` to the `return statement`_ of ``w_return_none``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 7-8

    def test_making_a_function_w_return_none():
        # w_return_none
        # w_return_none = None
        # assert w_return_none is 2
        # assert w_return_none is None
        def w_return_none():
            # return
            return None

        assert w_return_none() is None


    # Exceptions seen

  the test is still green.

* I change :ref:`None<what is None?>` to ``'something'``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 8-9
    :emphasize-text: something

    def test_making_a_function_w_return_none():
        # w_return_none
        # w_return_none = None
        # assert w_return_none is 2
        # assert w_return_none is None
        def w_return_none():
            # return
            # return None
            return 'something'

        assert w_return_none() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'something' is None

  because I get ``'something'`` when I :ref:`call<how to call a function>` ``w_return_none``

  .. code-block:: shell

    w_return_none() -> 'something'
    └── def w_return_none():
        └── return 'something'

  Using substitution

  .. code-block:: python

    assert w_return_none() is None
    assert 'something'     is None

  which raises :ref:`AssertionError<what causes AssertionError?>` because :ref:`a string (anything in quotes) is not None<test_assertion_error_w_none>`.

* I undo the change

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 8-9

    def test_making_a_function_w_return_none():
        # w_return_none
        # w_return_none = None
        # assert w_return_none is 2
        # assert w_return_none is None
        def w_return_none():
            # return
            return None
            # return 'something'

        assert w_return_none() is None


    # Exceptions seen

  - The test is green again because I get :ref:`None<what is None?>` when I :ref:`call<how to call a function>` ``w_return_none``.

    .. code-block:: shell

      w_return_none() -> None
      └── def w_return_none():
          └── return None

  - The :ref:`assertion<what is an assertion?>` - ``assert w_return_none() is None`` checks if the result of a :ref:`call<how to call a function>` to ``w_return_none``, is the same :ref:`object<what is an object?>` as :ref:`None<what is None?>`.

* I remove the commented lines

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 8

    def test_making_a_function_w_return():
        def w_return():
            return

        assert w_return() is None


    def test_making_a_function_w_return_none():
        def w_return_none():
            return None

        assert w_return_none() is None


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_making_a_function_w_return_none'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can make a function with return None.<test_making_a_function_w_return_none>`.

I have three :ref:`functions<what is a function?>` with different statements, and the tests show that they all return :ref:`None<what is None?>`

.. code-block:: python

  def w_pass():
      pass

.. code-block:: python

  def w_return():
      return

.. code-block:: python

  def w_return_none():
      return None

their contents are different, their results are the same because ":ref:`all functions return None by default, as if they have an invisible line that says ...<test_making_a_function_w_return_none>`"

I like to write my :ref:`functions<what is a function?>` with explicit :ref:`return statements<the return statement>`, so that anyone can see what the :ref:`function<what is a function?>` returns without having to think about it.

----

*********************************************************************************
test_what_happens_after_functions_return
*********************************************************************************

The `return statement`_ is the last thing to run in a :ref:`function<what is a function?>`. No statements after it in a :ref:`function<what is a function?>` will run when the :ref:`function is called<how to call a function>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test to ``test_functions.py``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15
    :emphasize-lines: 8-9

    def test_making_a_function_w_return_none():
        def w_return_none():
            return None

        assert w_return_none() is None


    def test_what_happens_after_functions_return():
        return_leaves_the_function


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'return_leaves_the_function'
               is not defined

  because Python_ does not know what I mean by ``return_leaves_the_function`` since I do not have a definition for it in this file_, yet.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``return_leaves_the_function`` to a :ref:`variable<what is a variable?>` by pointing it to :ref:`None (the simplest object)<what is None?>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 22
  :emphasize-lines: 2-3

  def test_what_happens_after_functions_return():
      # return_leaves_the_function
      return_leaves_the_function = None


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 4

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        return_leaves_the_function = None
        assert return_leaves_the_function is 'something'


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert None is 'something'

  because ``return_leaves_the_function`` points to :ref:`None<what is None?>`. Using substitution

  .. code-block:: python

    return_leaves_the_function = None
    assert return_leaves_the_function is 'something'
    assert None                       is 'something'

  which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`None is not the same object as a string<test_assertion_error_w_none>`.

* I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 4-5

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        assert return_leaves_the_function is None


    # Exceptions seen

  the test passes.

* I add parentheses to :ref:`call<how to call a function>` ``return_leaves_the_function`` inside :ref:`test_what_happens_after_functions_return`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 6

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        # assert return_leaves_the_function is None
        assert return_leaves_the_function() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because the :ref:`assertion calls<how to call a function>` ``return_leaves_the_function`` which points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`. Using substitution

  .. code-block:: python

    return_leaves_the_function = None # point the name to the object
    return_leaves_the_function()      # call the name
    None()                            # substitute the value

  ``None()`` raises :ref:`TypeError<what causes TypeError?>`.

* I change ``return_leaves_the_function`` to a :ref:`function<what is a function?>` with the def_ and return_ keywords

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 3, 6-7

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        # return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        # assert return_leaves_the_function is None
        def return_leaves_the_function():
            return None

        assert return_leaves_the_function() is None


    # Exceptions seen

  the test passes.

* I add a `return statement`_

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 7

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        # return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        # assert return_leaves_the_function is None
        def return_leaves_the_function():
            return 'something'
            return None

        assert return_leaves_the_function() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError: assert 'something' is None

  because I get ``'something'`` when I :ref:`call<how to call a function>` ``return_leaves_the_function``. The `return statement`_ is the last thing to run in a :ref:`function<what is a function?>`, it exits after the `return statement`_.

  .. code-block:: shell

    return_leaves_the_function() -> 'something'
    def return_leaves_the_function():
    └── return 'something'
        return None

  Using substitution

  .. code-block:: python

    assert return_leaves_the_function() is None
    assert 'something'                  is None

  - which raises :ref:`AssertionError<what causes AssertionError?>` because :ref:`a string is not None<test_assertion_error_w_none>`.
  - It never gets to ``return None`` because it leaves after ``return 'something'``.
  - The second `return statement`_ will never run. It is not reachable (this is called dead code).
  - This is why :ref:`I can treat a call to a function as the object it returns<test_what_happens_after_functions_return>`.

* I move ``return None``, to make it the first `return statement`_

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 7-8

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        # return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        # assert return_leaves_the_function is None
        def return_leaves_the_function():
            return None
            return 'something'

        assert return_leaves_the_function() is None


    # Exceptions seen

  the test is green again.

* I change the second `return statement`_ as a reminder

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 8-9

    def test_what_happens_after_functions_return():
        # return_leaves_the_function
        # return_leaves_the_function = None
        # assert return_leaves_the_function is 'something'
        # assert return_leaves_the_function is None
        def return_leaves_the_function():
            return None
            # return 'something'
            return 'only one way for this line to run'

        assert return_leaves_the_function() is None


    # Exceptions seen

  the second `return statement`_ is now like a comment, and the test is still green because :ref:`the return statement is the last thing to run in a function<test_what_happens_after_functions_return>`.

* I remove the commented lines

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 15

    def test_making_a_function_w_return_none():
        def w_return_none():
            return None

        assert w_return_none() is None


    def test_what_happens_after_functions_return():
        def return_leaves_the_function():
            return None
            return 'only one way for this line to run'

        assert return_leaves_the_function() is None


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_what_happens_after_functions_return'

  the terminal_ shows a summary of the changes then goes back to the command line.

----

*********************************************************************************
test_constant_function
*********************************************************************************

There are :ref:`functions<what is a function?>` that always return the same thing when they are called. They are singleton or constant :ref:`functions<what is a function?>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22
    :emphasize-lines: 9-10

    def test_what_happens_after_functions_return():
        def return_leaves_the_function():
            return None
            return 'only one way for this line to run'

        assert return_leaves_the_function() is None


    def test_constant_function():
        constant


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'constant' is not defined

  because Python_ does not know what I mean by ``constant`` since I do not have a definition for it in this file_.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``constant`` to a :ref:`variable<what is a variable?>` by pointing it to :ref:`None<what is None?>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 30
  :emphasize-lines: 2-3

  def test_constant_function():
      # constant
      constant = None


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 4

    def test_constant_function():
        # constant
        constant = None
        assert constant is 'the same thing'


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert None is 'the same thing'

  because ``constant`` points to :ref:`None<what is None?>`. Using substitution since :ref:`I can treat a call to a function as the object it returns<test_what_happens_after_functions_return>`

  .. code-block:: python

    constant = None
    assert constant is 'the same thing'
    assert None     is 'the same thing'

  which raises :ref:`AssertionError<what causes AssertionError?>` since :ref:`None is not the same object as a string (anything in quotes)<test_assertion_error_w_none>`.

* I change the :ref:`assertion<what is an assertion?>` to make the statement :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 4-5

    def test_constant_function():
        # constant
        constant = None
        # assert constant is 'the same thing'
        assert constant is None


    # Exceptions seen

  the test passes.

* I add parentheses to :ref:`call<how to call a function>` ``constant``

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 6

    def test_constant_function():
        # constant
        constant = None
        # assert constant is 'the same thing'
        # assert constant is None
        assert constant() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because the :ref:`assertion calls<how to call a function>` ``constant`` which points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`. Using substitution since :ref:`I can treat a call to a function as the object it returns<test_what_happens_after_functions_return>`

  .. code-block:: python

    constant = None # point the name to the object
    constant()      # call the name
    None()          # substitute the value for the name

  ``None()`` raises :ref:`TypeError<what causes TypeError?>`.

* I change ``constant`` to a :ref:`function<what is a function?>` with the def_ and return_ keywords

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 3, 6-7

    def test_constant_function():
        # constant
        # constant = None
        # assert constant is 'the same thing'
        # assert constant is None
        def constant():
            return None

        assert constant() is None


    # Exceptions seen

  the test passes.

  .. code-block:: shell

    constant() -> None
    def constant():
    └── return None

* I change the `return statement`_

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 7-8

    def test_constant_function():
        # constant
        # constant = None
        # assert constant is 'the same thing'
        # assert constant is None
        def constant():
            # return None
            return 'the same thing'

        assert constant() is None


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'the same thing' is None

* I change the :ref:`assertion<what is an assertion?>` to make it :ref:`True<test_what_is_true>`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 30
    :emphasize-lines: 10-11

    def test_constant_function():
        # constant
        # constant = None
        # assert constant is 'the same thing'
        # assert constant is None
        def constant():
            # return None
            return 'the same thing'

        # assert constant() is None
        assert constant() == 'the same thing'


    # Exceptions seen

  the test passes because I get ``'the same thing'`` when I call the ``constant`` :ref:`function<what is a function?>`

  .. code-block:: shell

    constant() -> 'the same thing'
    def constant():
    └── return 'the same thing'

* I remove the commented lines

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 22

    def test_what_happens_after_functions_return():
        def return_leaves_the_function():
            return None
            return 'only one way for this line to run'

        assert return_leaves_the_function() is None


    def test_constant_function():
        def constant():
            return 'the same thing'

        assert constant() == 'the same thing'


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit --all --message 'add test_constant_function'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`A constant function always returns the same thing<test_constant_function>` when :ref:`called<how to call a function>`, I can use them in place of :ref:`variables<what is a variable?>`. The number of cases where they are faster than :ref:`variables<what is a variable?>` is pretty small. It is something like if the :ref:`function<what is a function?>` is :ref:`called<how to call a function>` less than 10 times (who's counting?)

All the :ref:`functions<what is a function?>` I have written so far return the same value every time they are called.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_functions.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``functions``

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

I ran tests to show that I can make functions_ with the def_, :ref:`pass<test_making_a_function_w_pass>` and :ref:`return<test_making_a_function_w_return>` keywords.

:ref:`How many questions can you answer about functions?<questions about functions>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<what is a function?: tests>`

----

*************************************************************************************
what is next?
*************************************************************************************

* :ref:`I know how to make a Python Test Driven Development environment manually<how to make a Python Test Driven Development environment manually>`.
* :ref:`I know what a Python module is<what is a module?>`.
* :ref:`I know how to run tests automatically<how to run tests automatically>`.
* :ref:`I know what an assertion is<what is an assertion?>`.
* :ref:`I know how to make functions<what is a function?>`.

:ref:`Would you like to make a person with strings?<how to make a person with strings>`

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