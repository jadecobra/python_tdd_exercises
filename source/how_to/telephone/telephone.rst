.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): telephone — pass objects into a function and place them in a string with f-strings (string interpolation). Project telephone; uv init, tests package, uv run pytest-watcher . --now. Starts with test_failure → AssertionError: assert False is True. test_passing_none: NameError name 'text' is not defined; nested text() takes 0 positional arguments but 1 was given (TypeError); then assert None == 'I got: None'. Hoist text to module level for booleans; hardcoded returns break earlier tests until return f'I got: {the_input}'. Extracts assert_equal(a, b) and walks None, True/False, int 1234, float 5.678, string 'hello', tuple/list/set/dict, and objects (object, bool, int, …) showing Python’s string representation (e.g. "I got: <class 'object'>", set order vs same-variable f-string). REFACTOR: variables + f-strings, remove the commented lines, git commit. Ends with module-level assert_equal + text + 10 tests + # Exceptions seen AssertionError, NameError, TypeError. What is next: separate and equal (separating the tests from the solutions).
  :keywords: Jacob Itegboje, Pumping Python, telephone python tdd, f-string, string interpolation, pass objects to a function, return f'I got: {the_input}', assert_equal, test_passing_none, NameError name 'text' is not defined, TypeError takes 0 positional arguments but 1 was given, AssertionError assert None == 'I got: None', I got: False, I got: True, an_integer 1234, a_float 5.678, hello string, tuple list set dictionary class string representation, <class 'object'>, set order assertion, reality == my_expectation, uv run pytest-watcher . --now, red green refactor, remove the commented lines, git commit -am, how to place values in strings, separate and equal

.. include:: ../../links.rst

.. _f-string: https://docs.python.org/3/reference/lexical_analysis.html#formatted-string-literals
.. _f-strings: `f-string`_
.. _string interpolation: https://peps.python.org/pep-0498/

#################################################################################
telephone
#################################################################################

Part of `Computer Programming`_ is sending :ref:`input data<basic objects>` to a process and getting :ref:`output data<basic objects>` back

.. code-block:: python

    input_object -> process -> output_object

I send things (:ref:`input data<basic objects>`) to a program_ to test it, and check if what I think will happen (my expectation) is the same as the results I get (reality). This helps me answer two questions:

* what is the same?
* what is different?

The difference helps me know what to change to get what I want. I use :ref:`assertions<what is an assertion?>` to test if reality is the same as my expectation.

.. code-block:: python

  assert reality == my_expectation

where

* reality is what happens when I do something with code
* my expectation is what I think will happen when I do something with code

The exercises in this chapter show how I can pass :ref:`objects<what is an object?>` to a :ref:`function<what is a function?>` and use it to make a string_ (anything in :ref:`quotes`).

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/telephone/tests/test_telephone.py
  :caption: telephone/tests/test_telephone.py
  :language: python
  :linenos:
  :lines: 1-10

.. literalinclude:: ../../code/telephone/tests/test_telephone.py
  :caption: telephone/tests/test_telephone.py
  :language: python
  :lineno-start: 13
  :lines: 13-25

.. literalinclude:: ../../code/telephone/tests/test_telephone.py
  :caption: telephone/tests/test_telephone.py
  :language: python
  :lineno-start: 28
  :lines: 28-40

.. literalinclude:: ../../code/telephone/tests/test_telephone.py
  :caption: telephone/tests/test_telephone.py
  :language: python
  :lineno-start: 43
  :lines: 43-55

.. literalinclude:: ../../code/telephone/tests/test_telephone.py
  :caption: telephone/tests/test_telephone.py
  :language: python
  :lineno-start: 58
  :lines: 58-

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``telephone``
* I open a terminal_
* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init telephone

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Initialized project `telephone`
    at `.../pumping_python/telephone`

  then goes back to the command line.

* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd telephone

  the terminal_ shows I am in the ``telephone`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/telephone

* I `make a directory`_ for the tests

  .. code-block:: python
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

        touch tests/test_telephone.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_telephone.py

  the terminal_ goes back to the command line.

* I open ``test_telephone.py`` from the ``tests`` folder_

* I add :ref:`the first failing test<test_failure>` to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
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

    test_telephone.py:2: AssertionError
    ================ short test summary info =================
    FAILED test_telephone.py::test_failure - assert False is True
    =================== 1 failed in X.YZs ====================

  because :ref:`False<test_what_is_false>` is NOT :ref:`True<test_what_is_true>`.

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 5-6
    :emphasize-text: AssertionError

    def test_failure():
        assert False is True


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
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
test_passing_none
*********************************************************************************

Can I pass :ref:`None (the simplest object)<what is None?>` as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I change ``test_failure`` to :ref:`test_passing_none` with an :ref:`assertion<what is an assertion?>` for a :ref:`function call<how to call a function>` with :ref:`None<what is None?>` (the simplest :ref:`Python data structure<basic objects>`) as input, to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 1-2

    def test_passing_none():
        assert text(None) == 'I got: None'


    # Exceptions seen
    # AssertionError

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'text' is not defined

  because I have not :ref:`defined the function<how to make a function that takes input>` yet.

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 5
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

* I add the :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 2-3

    def test_passing_none():
        def text():
            return None

        assert text(None) == 'I got: None'


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: test_passing_none.<locals>.text()
               takes 0 positional arguments but 1 was given

  because the :ref:`assertion<what is an assertion?>` called the ``text`` :ref:`function<what is a function?>` which belongs to :ref:`test_passing_none` with input (:ref:`None<what is None?>`) and the :ref:`function definition<how to make a function that takes input>` does not allow any inputs, the parentheses are empty.

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 8
    :emphasize-lines: 4
    :emphasize-text: TypeError

    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

* I add a name to the :ref:`function definition<how to make a function that takes input>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 2-3

    def test_passing_none():
        # def text():
        def text(the_input):
            return None

        assert text(None) == 'I got: None'


    # Exceptions seen

  - ``the_input`` is the name I used for the input, I can use any name I want.
  - the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

    .. code-block:: python
      :caption: terminal

      E       assert None == 'I got: None'

  because the :ref:`assertion<what is an assertion?>` expects ``'I got: None'`` and the ``text`` :ref:`function<what is a function?>` returns :ref:`None<what is None?>`.

* I copy the string_ from the terminal_ and paste it in :ref:`the return statement` to replace :ref:`None<what is None?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 4-5

    def test_passing_none():
        # def text():
        def text(the_input):
            # return None
            return 'I got: None'

        assert text(None) == 'I got: None'


    # Exceptions seen

  the test passes.

  .. code-block:: shell

    text(None) -> 'I got: None'
    └── def text(the_input):
        └── return 'I got: None'

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from :ref:`test_passing_none`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:

    def test_passing_none():
        def text(the_input):
            return 'I got: None'

        assert text(None) == 'I got: None'


    # Exceptions seen

* I open a new terminal_ then change directories to ``telephone``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd telephone

  the terminal_ shows I am in the ``telephone`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/telephone

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_passing_none'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass None as input to a function<test_passing_none>`.

The problem with this solution is that the ``text`` :ref:`function<what is a function?>` does not care about what it gets, it always returns ``'I got: None'`` when it is :ref:`called<how to call a function with input>`. I want it to return the :ref:`object<what is an object?>` it gets as part of the string_.

----

*********************************************************************************
test_passing_booleans
*********************************************************************************

Can I pass :ref:`booleans<what are booleans?>` from a test to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for :ref:`booleans (there are only two)<what are booleans?>`, first with an :ref:`assertion<what is an assertion?>` for :ref:`False<test_what_is_false>`, to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 8-9

    def test_passing_none():
        def text(the_input):
            return 'I got: None'

        assert text(None) == 'I got: None'


    def test_passing_booleans():
        assert text(False) == 'I got: False'


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'text' is not defined

  because the ``text`` :ref:`function<what is a function?>` belongs to the :ref:`test_passing_none function<test_passing_none>` and I cannot reach it from outside.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I move the ``text`` :ref:`function<what is a function?>` out of :ref:`test_passing_none` so that it can be called from anywhere in the file_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 1-2

    def text(the_input):
        return 'I got: None'


    def test_passing_none():
        assert text(None) == 'I got: None'


    def test_passing_booleans():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: None'
                        == 'I got: False'

  because the ``text`` :ref:`function<what is a function?>` always returns ``'I got: None'`` and this :ref:`assertion<what is an assertion?>` expects ``'I got: False'``.

* I change :ref:`the return statement` to give the test what it wants

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 2-3

    def text(the_input):
        # return 'I got: None'
        return 'I got: False'


    def test_passing_none():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: False' == 'I got: None'

  - because the ``text`` :ref:`function<what is a function?>` now always returns ``'I got: False'`` and the :ref:`assertion<what is an assertion?>` in :ref:`test_passing_none` expects ``'I got: None'``. My change broke the :ref:`assertion<what is an assertion?>` that was passing before.
  - :ref:`The return statement<the return statement>` has to use the input it gets as part of the output.

----

*********************************************************************************
what is string interpolation?
*********************************************************************************

`String Interpolation`_ is how to place :ref:`objects<what is an object?>` in strings_. It allows me to make one string_ that can have values that change.

I can use an `f-string`_ (short for formatted string literal) for `string interpolation`_.

A string_ is anything inside :ref:`quotes`, for example

* ``'single quotes'``
* ``'''triple single quotes'''``
* ``"double quotes"``
* ``"""triple double quotes"""``

----

=================================================================================
how to write an f-string
=================================================================================

----

* ``f`` before the opening :ref:`quote<quotes>`
* ``{ }`` around the :ref:`object<what is an object?>` being placed in the string_

.. code-block:: python

  f'characters {object} more characters'

* I add ``the_input`` to the string_ in :ref:`the return statement` of the ``text`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 3-4

    def text(the_input):
        # return 'I got: None'
        # return 'I got: False'
        return 'I got: {the_input}'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: {the_input}'
                        == 'I got: False'

* I change :ref:`the return statement` to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 4-5

    def text(the_input):
        # return 'I got: None'
        # return 'I got: False'
        # return 'I got: {the_input}'
        return f'I got: {the_input}'


    def test_passing_none():

  the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

  .. code-block:: shell

    text(None) -> 'I got: None'
    └── def text(the_input):
        ├── the_input = None
        └── return f'I got: {the_input}'
            return  'I got:  None      '

  .. code-block:: shell

    text(False) -> 'I got: False'
    └── def text(the_input):
        ├── the_input = False
        └── return f'I got: {the_input}'
            return  'I got:  False     '

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from the ``text`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:

    def text(the_input):
        return f'I got: {the_input}'


    def test_passing_none():

* I add an :ref:`assertion<what is an assertion?>` for :ref:`True (the other boolean)<test_what_is_true>` to :ref:`test_passing_booleans`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 9
    :emphasize-lines: 3
    :emphasize-text: "

    def test_passing_booleans():
        assert text(False) == 'I got: False'
        assert text(True) == 'I got: "True"'


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert 'I got: True'
                == 'I got: "True"'

* I remove the :ref:`quotes` around :ref:`True<test_what_is_true>` in my expectation

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 9
    :emphasize-lines: 3-4

    def test_passing_booleans():
        assert text(False) == 'I got: False'
        # assert text(True) == 'I got: "True"'
        assert text(True) == 'I got: True'


    # Exceptions seen

  the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

  .. code-block:: shell

    text(True) -> 'I got: True'
    └── def text(the_input):
        ├── the_input = True
        └── return f'I got: {the_input}'
            return  'I got:  True      '

* I add the :ref:`assert_equal function<extract assert_equal function>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :linenos:
    :emphasize-lines: 1-2

    def assert_equal(a, b):
        assert a == b


    def text(the_input):

* I use the :ref:`assert_equal function<extract assert_equal function>` in :ref:`test_passing_none`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 9
    :emphasize-lines: 2-3

    def test_passing_none():
        # assert text(None) == 'I got: None'
        assert_equal(text(None), 'I got: BOOM!!!')


    def test_passing_booleans():

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: None' == 'I got: BOOM!!!'

* I change the expectation of the :ref:`assertion<what is an assertion?>` to match reality

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 9
    :emphasize-lines: 3-4

    def test_passing_none():
        # assert text(None) == 'I got: None'
        # assert_equal(text(None), 'I got: BOOM!!!')
        assert_equal(text(None), 'I got: None')


    def test_passing_booleans():

  the test passes.

* I remove the commented lines from :ref:`test_passing_none`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 9

    def test_passing_none():
        assert_equal(text(None), 'I got: None')


    def test_passing_booleans():

* I use the :ref:`assert_equal function<extract assert_equal function>` in :ref:`test_passing_booleans`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 13
    :emphasize-lines: 2, 4-6

    def test_passing_booleans():
        # assert text(False) == 'I got: False'
        # assert text(True) == 'I got: "True"'
        # assert text(True) == 'I got: True'
        assert_equal(text(False), 'I got: False')
        assert_equal(text(True), 'I got: True')


    # Exceptions seen

  the test is still green.

* I remove the commented lines from :ref:`test_passing_booleans`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 13

    def test_passing_booleans():
        assert_equal(text(False), 'I got: False')
        assert_equal(text(True), 'I got: True')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_passing_booleans'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass booleans as input to a function<test_passing_booleans>`.

----

*********************************************************************************
test_passing_an_integer
*********************************************************************************

Can I pass an integer_ (a whole number without decimals) as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for an integer_ to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 13
    :emphasize-lines: 6-7
    :emphasize-text: "

    def test_passing_booleans():
        assert_equal(text(False), 'I got: False')
        assert_equal(text(True), 'I got: True')


    def test_passing_an_integer():
        assert_equal(text(1234), 'I got: "1234"')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert 'I got: 1234'
                == 'I got: "1234"'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I remove the :ref:`quotes` around the integer_ in my expectation

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 18
  :emphasize-lines: 2-3

  def test_passing_an_integer():
      # assert_equal(text(1234), 'I got: "1234"')
      assert_equal(text(1234), 'I got: 1234')


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text(1234) -> 'I got: 1234'
  └── def text(the_input):
      ├── the_input = 1234
      └── return f'I got: {the_input}'
          return  'I got:  1234      '

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``1234``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 18
    :emphasize-lines: 2

    def test_passing_an_integer():
        an_integer = 1234
        # assert_equal(text(1234), 'I got: "1234"')
        assert_equal(text(1234), 'I got: 1234')


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``1234``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 18
    :emphasize-lines: 4-5

    def test_passing_an_integer():
        an_integer = 1234
        # assert_equal(text(1234), 'I got: "1234"')
        # assert_equal(text(1234), 'I got: 1234')
        assert_equal(text(an_integer), 'I got: an_integer')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: 1234'
                        == 'I got: an_integer'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 18
    :emphasize-lines: 5-6

    def test_passing_an_integer():
        an_integer = 1234
        # assert_equal(text(1234), 'I got: "1234"')
        # assert_equal(text(1234), 'I got: 1234')
        # assert_equal(text(an_integer), 'I got: an_integer')
        assert_equal(text(an_integer), f'I got: {an_integer}')


    # Exceptions seen

  the test passes

* I remove the commented lines from :ref:`test_passing_an_integer`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 18

    def test_passing_an_integer():
        an_integer = 1234
        assert_equal(text(an_integer), f'I got: {an_integer}')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_passing_an_integer'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass an integer as input to a function<test_passing_an_integer>`.

----

*********************************************************************************
test_passing_a_float
*********************************************************************************

Can I pass a float_ (binary floating point decimal number) as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for a float_ (binary floating point decimal numbers) to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 18
    :emphasize-lines: 6-7
    :emphasize-text: "

    def test_passing_an_integer():
        an_integer = 1234
        assert_equal(text(an_integer), f'I got: {an_integer}')


    def test_passing_a_float():
        assert_equal(text(5.678), 'I got: "5.678"')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert 'I got: 5.678'
                == 'I got: "5.678"'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I remove the :ref:`quotes` around the float_ in my expectation

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 23
  :emphasize-lines: 2-3

  def test_passing_a_float():
      # assert_equal(text(5.678), 'I got: "5.678"')
      assert_equal(text(5.678), 'I got: 5.678')


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text(5.678) -> 'I got: 5.678'
  └── def text(the_input):
      ├── the_input = 5.678
      └── return f'I got: {the_input}'
          return  'I got:  5.678     '

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``5.678``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 23
    :emphasize-lines: 2

    def test_passing_a_float():
        a_float = 5.678
        # assert_equal(text(5.678), 'I got: "5.678"')
        assert_equal(text(5.678), 'I got: 5.678')


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``5.678``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 23
    :emphasize-lines: 4-5

    def test_passing_a_float():
        a_float = 5.678
        # assert_equal(text(5.678), 'I got: "5.678"')
        # assert_equal(text(5.678), 'I got: 5.678')
        assert_equal(text(a_float), 'I got: a_float')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: 5.678'
                        == 'I got: a_float'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 23
    :emphasize-lines: 5-6

    def test_passing_a_float():
        a_float = 5.678
        # assert_equal(text(5.678), 'I got: "5.678"')
        # assert_equal(text(5.678), 'I got: 5.678')
        # assert_equal(text(a_float), 'I got: a_float')
        assert_equal(text(a_float), f'I got: {a_float}')


    # Exceptions seen

  the test passes.

* I remove the commented lines from :ref:`test_passing_a_float`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 23

    def test_passing_a_float():
        a_float = 5.678
        assert_equal(text(a_float), f'I got: {a_float}')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_passing_a_float'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a float as input to a function<test_passing_a_float>`.

----

*********************************************************************************
test_passing_a_string
*********************************************************************************

Can I pass a string_ as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for a string_ (anything in :ref:`quotes`) to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 23
    :emphasize-lines: 6-7

    def test_passing_a_float():
        a_float = 5.678
        assert_equal(text(a_float), f'I got: {a_float}')


    def test_passing_a_string():
        assert_equal(text('hello'), 'I got: hi')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: hello'
                        == 'I got: hi'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change my expectation to match reality

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 28
  :emphasize-lines: 2-3

  def test_passing_a_string():
      # assert_equal(text('hello'), 'I got: hi')
      assert_equal(text('hello'), 'I got: hello')


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text('hello') -> 'I got: hello'
  └── def text(the_input):
      ├── the_input = 'hello'
      └── return f'I got: {the_input}'
          return  'I got:  hello     '

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``'hello'``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 28
    :emphasize-lines: 2

    def test_passing_a_string():
        a_string = 'hello'
        # assert_equal(text('hello'), 'I got: hi')
        assert_equal(text('hello'), 'I got: hello')


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``'hello'``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 28
    :emphasize-lines: 4-5

    def test_passing_a_string():
        a_string = 'hello'
        # assert_equal(text('hello'), 'I got: hi')
        # assert_equal(text('hello'), 'I got: hello')
        assert_equal(text(a_string), 'I got: a_string')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: assert 'I got: hello'
                        == 'I got: a_string'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 28
    :emphasize-lines: 5-6

    def test_passing_a_string():
        a_string = 'hello'
        # assert_equal(text('hello'), 'I got: hi')
        # assert_equal(text('hello'), 'I got: hello')
        # assert_equal(text(a_string), 'I got: a_string')
        assert_equal(text(a_string), f'I got: {a_string}')


    # Exceptions seen

  the test passes.

* I remove the commented lines from :ref:`test_passing_a_string`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 28

    def test_passing_a_string():
        a_string = 'hello'
        assert_equal(text(a_string), f'I got: {a_string}')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_passing_a_string'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a string as input to a function<test_passing_a_string>`.

----

*********************************************************************************
test_passing_a_tuple
*********************************************************************************

Can I pass a tuple_ (anything in parentheses ``( )`` separated by a comma) as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for a tuple_ to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 28
    :emphasize-lines: 6-10

    def test_passing_a_string():
        a_string = 'hello'
        assert_equal(text(a_string), f'I got: {a_string}')


    def test_passing_a_tuple():
        assert_equal(
            text((0, 1, 2, 'n')),
            "I got: (0, 1, 2, n)"
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-text: "

    E       assert "I got: (0, 1, 2, 'n')"
                == 'I got: (0, 1, 2, n)'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the tuple_ in my expectation to match reality

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 33
  :emphasize-lines: 4-5
  :emphasize-text: '

  def test_passing_a_tuple():
      assert_equal(
          text((0, 1, 2, 'n')),
          # "I got: (0, 1, 2, n)"
          "I got: (0, 1, 2, 'n')"
      )


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text((0, 1, 2, 'n')) -> "I got: (0, 1, 2, 'n')"
  └── def text(the_input):
      ├── the_input = (0, 1, 2, 'n')
      └── return f'I got: {  the_input  }'
          return  "I got:  (0, 1, 2, 'n')"

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``(0, 1, 2, 'n')``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 33
    :emphasize-lines: 2

    def test_passing_a_tuple():
        a_tuple = (0, 1, 2, 'n')
        assert_equal(
            text((0, 1, 2, 'n')),
            # "I got: (0, 1, 2, n)"
            "I got: (0, 1, 2, 'n')"
        )


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``(0, 1, 2, 'n')``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 33
    :emphasize-lines: 4, 6-7

    def test_passing_a_tuple():
        a_tuple = (0, 1, 2, 'n')
        assert_equal(
            # text((0, 1, 2, 'n')),
            # "I got: (0, 1, 2, n)"
            # "I got: (0, 1, 2, 'n')"
            text(a_tuple), "I got: a_tuple"
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    assert "I got: (0, 1, 2, 'n')"
        == 'I got: a_tuple'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 33
    :emphasize-lines: 7-8

    def test_passing_a_tuple():
        a_tuple = (0, 1, 2, 'n')
        assert_equal(
            # text((0, 1, 2, 'n')),
            # "I got: (0, 1, 2, n)"
            # "I got: (0, 1, 2, 'n')"
            # text(a_tuple), "I got: a_tuple"
            text(a_tuple), f"I got: {a_tuple}"
        )


    # Exceptions seen

  the test passes.

* I remove the commented lines from :ref:`test_passing_a_tuple`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 33

    def test_passing_a_tuple():
        a_tuple = (0, 1, 2, 'n')
        assert_equal(text(a_tuple), f"I got: {a_tuple}")


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_passing_a_tuple'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a tuple as input to a function<test_passing_a_tuple>`.

----

*********************************************************************************
test_passing_a_list
*********************************************************************************

Can I pass a :ref:`list<what is a list?>` (anything in square brackets ``[ ]``) from a test to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for a :ref:`list<what is a list?>` to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 33
    :emphasize-lines: 6-10

    def test_passing_a_tuple():
        a_tuple = (0, 1, 2, 'n')
        assert_equal(text(a_tuple), f"I got: {a_tuple}")


    def test_passing_a_list():
        assert_equal(
            text([0, 1, 2, 'n']),
            'I got: [0, 1, 2, "n"]'
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: [0, 1, 2, 'n']"
                == 'I got: [0, 1, 2, "n"]'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`list<what is a list?>` in my expectation to match reality

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 38
  :emphasize-lines: 4-5
  :emphasize-text: " '

  def test_passing_a_list():
      assert_equal(
          text([0, 1, 2, 'n']),
          # 'I got: [0, 1, 2, "n"]'
          "I got: [0, 1, 2, 'n']"
      )


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text([0, 1, 2, 'n']) -> "I got: [0, 1, 2, 'n']"
  └── def text(the_input):
      ├── the_input = [0, 1, 2, 'n']
      └── return f'I got: {  the_input  }'
          return  "I got:  [0, 1, 2, 'n']"

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``[0, 1, 2, 'n']``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 38
    :emphasize-lines: 2

    def test_passing_a_list():
        a_list = [0, 1, 2, 'n']
        assert_equal(
            text([0, 1, 2, 'n']),
            # 'I got: [0, 1, 2, "n"]'
            "I got: [0, 1, 2, 'n']"
        )


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``[0, 1, 2, 'n']``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 38
    :emphasize-lines: 4, 6-7

    def test_passing_a_list():
        a_list = [0, 1, 2, 'n']
        assert_equal(
            # text([0, 1, 2, 'n']),
            # 'I got: [0, 1, 2, "n"]'
            # "I got: [0, 1, 2, 'n']"
            text(a_list), 'I got: a_list'
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: [0, 1, 2, 'n']"
                == 'I got: a_list'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 38
    :emphasize-lines: 7-8

    def test_passing_a_list():
        a_list = [0, 1, 2, 'n']
        assert_equal(
            # text([0, 1, 2, 'n']),
            # 'I got: [0, 1, 2, "n"]'
            # "I got: [0, 1, 2, 'n']"
            # text(a_list), 'I got: a_list'
            text(a_list), f'I got: {a_list}'
        )


    # Exceptions seen

  the test is still green.

* I remove the commented lines from :ref:`test_passing_a_list`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 38

    def test_passing_a_list():
        a_list = [0, 1, 2, 'n']
        assert_equal(text(a_list), f'I got: {a_list}')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_passing_a_list'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a list as input to a function<test_passing_a_list>`.

----

*********************************************************************************
test_passing_a_set
*********************************************************************************

Can I pass a set_ (anything in curly braces ``{ }``, not :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`) from a test to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for a set_ to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 38
    :emphasize-lines: 6-10
    :emphasize-text: '

    def test_passing_a_list():
        a_list = [0, 1, 2, 'n']
        assert_equal(text(a_list), f'I got: {a_list}')


    def test_passing_a_set():
        assert_equal(
            text({0, 1, 2, 'n'}),
            'I got: {0, 1, 2, "n"}'
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: {0, 1, 2, 'n'}"
                == 'I got: {0, 1, 2, "n"}'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the set_ in my expectation to match reality

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43
    :emphasize-lines: 4-5
    :emphasize-text: " '

    def test_passing_a_set():
        assert_equal(
            text({0, 1, 2, 'n'}),
            # 'I got: {0, 1, 2, "n"}'
            "I got: {0, 1, 2, 'n'}"
        )


    # Exceptions seen

* I use :kbd:`ctrl/command+s` (Windows_ & Linux_/MacOS_) to run the test a few times

  - if the result of ``text({0, 1, 2, 'n'})`` is equal to ``"I got: {0, 1, 2, 'n'}"`` the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

    .. code-block:: shell

      text({0, 1, 2, 'n'}) -> "I got: {0, 1, 2, 'n'}"
      └── def text(the_input):
          ├── the_input = {0, 1, 2, 'n'}
          └── return f'I got: {  the_input  }'
              return  "I got:  {0, 1, 2, 'n'}"

  - if the result of ``text({0, 1, 2, 'n'})`` is NOT equal to ``"I got: {0, 1, 2, 'n'}"``, the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`, for example

    .. code-block:: python
      :caption: terminal

      E       assert "I got: {0, 'n', 2, 1}"
                  == "I got: {0, 1, 2, 'n'}"

  Python_ cannot guarantee the order of the things in the set_ and the order matters for the :ref:`assertion<what is an assertion?>` that is comparing the strings_ because

  - these two are the same set

    .. code-block:: python

      {0, 'n', 2, 1} == {0, 1, 2, 'n'}

  - these two are not the same string_

    .. code-block:: python

      "{0, 'n', 2, 1}" != "{0, 1, 2, 'n'}"

* I add a :ref:`variable<what is a variable?>` for ``{0, 1, 2, 'n'}``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43
    :emphasize-lines: 2

    def test_passing_a_set():
        a_set = {0, 1, 2, 'n'}
        assert_equal(
            text({0, 1, 2, 'n'}),
            # 'I got: {0, 1, 2, "n"}'
            "I got: {0, 1, 2, 'n'}"
        )


    # Exceptions seen

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``{0, 1, 2, 'n'}``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43
    :emphasize-lines: 4, 6-7

    def test_passing_a_set():
        a_set = {0, 1, 2, 'n'}
        assert_equal(
            # text({0, 1, 2, 'n'}),
            # 'I got: {0, 1, 2, "n"}'
            # "I got: {0, 1, 2, 'n'}"
            text(a_set), 'I got: a_set'
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: {0, 1, 2, 'n'}"
                == 'I got: a_set'

* I change my expectation to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43
    :emphasize-lines: 7-8

    def test_passing_a_set():
        a_set = {0, 1, 2, 'n'}
        assert_equal(
            # text({0, 1, 2, 'n'}),
            # 'I got: {0, 1, 2, "n"}'
            # "I got: {0, 1, 2, 'n'}"
            # text(a_set), 'I got: a_set'
            text(a_set), f'I got: {a_set}'
        )


    # Exceptions seen

  - I use :kbd:`ctrl/command+s` (Windows_ & Linux_/MacOS_) to run the test a few times and the test stays green with no random failures because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``.
  - It can guarantee the order when I use a :ref:`variable<what is a variable?>` and the :ref:`f-string<what is string interpolation?>` to refer to the same exact set_.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from :ref:`test_passing_a_set`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43

    def test_passing_a_set():
        a_set = {0, 1, 2, 'n'}
        assert_equal(text(a_set), f'I got: {a_set}')


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_passing_a_set'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a set as input to a function<test_passing_a_set>`.

----

*********************************************************************************
test_passing_a_dictionary
*********************************************************************************

Can I pass a :ref:`dictionary<what is a dictionary?>` (any key-value pairs in curly braces ``{ }`` separated by commas) as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for a :ref:`dictionary<what is a dictionary?>` to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 43
    :emphasize-lines: 6-15
    :emphasize-text: "

    def test_passing_a_set():
        a_set = {0, 1, 2, 'n'}
        assert_equal(text(a_set), f'I got: {a_set}')


    def test_passing_a_dictionary():
        reality = text({
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        })
        my_expectation = (
            "I got: "
            "{key0: value0, keyN: [0, 1, 2, n]}"
        )
        assert_equal(reality, my_expectation)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: {'key..., 1, 2, 'n']}"
                == 'I got: {key0...[0, 1, 2, n]}'

  :ref:`I want more detail in my error messages<another way to write tests>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change ``my_expectation`` to match ``reality``

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 48
  :emphasize-lines: 8-9
  :emphasize-text: '

  def test_passing_a_dictionary():
      reality = text({
          'key0': 'value0',
          'keyN': [0, 1, 2, 'n'],
      })
      my_expectation = (
          "I got: "
          # "{key0: value0, keyN: [0, 1, 2, n]}"
          "{'key0': 'value0', 'keyN': [0, 1, 2, 'n']}"
      )
      assert_equal(reality, my_expectation)


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text({
      'key0': 'value0', 'keyN': [0, 1, 2, 'n'],}
  ) -> ("I got: {'key0': 'value0',"
  │              'keyN': [0, 1, 2, 'n']}")
  └── def text(the_input):
      ├── the_input = {
      │       'key0': 'value0', 'keyN': [0, 1, 2, 'n']
      │   }
      └── return f'I got: {       the_input        }'
          return ("I got: {'key0': 'value0',"
                           'keyN': [0, 1, 2, 'n']}")

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>` for ``{'key0': 'value0', 'keyN': [0, 1, 2, 'n'],}``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 48
    :emphasize-lines: 2-5

    def test_passing_a_dictionary():
        a_dictionary = {
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        }
        reality = text({
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        })

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``{'key0': 'value0', 'keyN': [0, 1, 2, 'n'],}``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 48
    :emphasize-lines: 6-16

    def test_passing_a_dictionary():
        a_dictionary = {
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        }
        # reality = text({
        #     'key0': 'value0',
        #     'keyN': [0, 1, 2, 'n'],
        # })
        # my_expectation = (
        #     "I got: "
        #     # "{key0: value0, keyN: [0, 1, 2, n]}"
        #     "{'key0': 'value0', 'keyN': [0, 1, 2, 'n']}"
        # )
        reality = text(a_dictionary)
        my_expectation = 'I got: {a_dictionary}'
        assert_equal(reality, my_expectation)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: {'key..., 1, 2, 'n']}"
                == 'I got: {a_dictionary}'

* I change ``my_expectation`` to an :ref:`f-string<what is string interpolation?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 48
    :emphasize-lines: 16-17

    def test_passing_a_dictionary():
        a_dictionary = {
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        }
        # reality = text({
        #     'key0': 'value0',
        #     'keyN': [0, 1, 2, 'n'],
        # })
        # my_expectation = (
        #     "I got: "
        #     # "{key0: value0, keyN: [0, 1, 2, n]}"
        #     "{'key0': 'value0', 'keyN': [0, 1, 2, 'n']}"
        # )
        reality = text(a_dictionary)
        # my_expectation = 'I got: {a_dictionary}'
        my_expectation = f'I got: {a_dictionary}'
        assert_equal(reality, my_expectation)


    # Exceptions seen

  the test passes.

* I remove the commented lines from :ref:`test_passing_a_dictionary`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 48

    def test_passing_a_dictionary():
        a_dictionary = {
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        }
        reality = text(a_dictionary)
        my_expectation = f'I got: {a_dictionary}'
        assert_equal(reality, my_expectation)


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_passing_a_dictionary'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass a dictionary as input to a function<test_passing_a_dictionary>`.

----

*********************************************************************************
test_passing_an_object
*********************************************************************************

Can I pass any :ref:`object<what is an object?>` as input to a :ref:`function<what is a function?>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a failing test to see what happens when I pass a :ref:`class <what is an object?>` from a test to the ``text`` :ref:`function<what is a function?>`, to ``test_telephone.py``

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 48
    :emphasize-lines: 11-12

    def test_passing_a_dictionary():
        a_dictionary = {
            'key0': 'value0',
            'keyN': [0, 1, 2, 'n'],
        }
        reality = text(a_dictionary)
        my_expectation = f'I got: {a_dictionary}'
        assert_equal(reality, my_expectation)


    def test_passing_an_object():
        assert_equal(text(object), 'I got: object')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'object'>"
                == 'I got: object'

  :ref:`object<what is an object?>` is the :ref:`mother class<what is an object?>` that all :ref:`Python objects<what is an object?>` come from because :ref:`everything in Python is an object<what is an object?>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change my expectation to match reality

.. code-block:: python
  :caption: telephone/tests/test_telephone.py
  :lineno-start: 58
  :emphasize-lines: 2-5
  :emphasize-text: " '

  def test_passing_an_object():
      # assert_equal(text(object), 'I got: object')
      assert_equal(
          text(object), "I got: <class 'object'>"
      )


  # Exceptions seen

the test passes because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

.. code-block:: shell

  text(object) -> "I got: <class 'object'>"
  └── def text(the_input):
      ├── the_input = object
      └── return f'I got: {   the_input   }'
          return  "I got:  <class 'object'>"

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for :ref:`bool<what are booleans?>` (the class for booleans)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 6

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        assert_equal(text(bool), 'I got: bool')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'bool'>"
                == 'I got: bool'

* I change my expectation to match reality for :ref:`bool<what are booleans?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 6-7

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for int_ (the :ref:`object<what is an object?>` for whole numbers without decimals)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 8

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        assert_equal(text(int), 'I got: int')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'int'>"
                == 'I got: int'

* I change my expectation to match reality for int_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 8-9

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for float_ (the :ref:`object<what is an object?>` for binary floating point decimal numbers)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 10

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        assert_equal(text(float), 'I got: float')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'float'>"
                == 'I got: float'

* I change my expectation to match reality for float_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 10-11

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for str_ (the :ref:`object<what is an object?>` for anything in :ref:`quotes`)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 12

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        assert_equal(text(str), 'I got: str')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'str'>"
                == 'I got: str'

* I change my expectation to match reality for str_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 12-13

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for tuple_ (the :ref:`object<what is an object?>` for anything in parentheses ``( )`` separated by a comma)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 14

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        assert_equal(text(tuple), 'I got: tuple')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'tuple'>"
                == 'I got: tuple'

* I change my expectation to match reality for tuple_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 14-15

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for :ref:`list<what is a list?>`  (the :ref:`object<what is an object?>` for anything in square brackets ``[ ]``)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 16

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        assert_equal(text(list), 'I got: list')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'list'>"
                == 'I got: list'

* I change my expectation to match reality for :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 16-17

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        # assert_equal(text(list), 'I got: list')
        assert_equal(text(list), "I got: <class 'list'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for set_ (the :ref:`object<what is an object?>` for anything in curly braces ``{ }``, not :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 18

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        # assert_equal(text(list), 'I got: list')
        assert_equal(text(list), "I got: <class 'list'>")
        assert_equal(text(set), 'I got: set')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'set'>"
                == 'I got: set'

* I change my expectation to match reality for set_

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 18-19

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        # assert_equal(text(list), 'I got: list')
        assert_equal(text(list), "I got: <class 'list'>")
        # assert_equal(text(set), 'I got: set')
        assert_equal(text(set), "I got: <class 'set'>")


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for :ref:`dict<what is a dictionary?>` (the :ref:`object<what is an object?>` for key-value pairs in curly braces ``{ }`` separated by commas)

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 20

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        # assert_equal(text(list), 'I got: list')
        assert_equal(text(list), "I got: <class 'list'>")
        # assert_equal(text(set), 'I got: set')
        assert_equal(text(set), "I got: <class 'set'>")
        assert_equal(text(dict), 'I got: dict')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       assert "I got: <class 'dict'>"
                == 'I got: dict'

* I change my expectation to match reality for :ref:`dict<what is a dictionary?>`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58
    :emphasize-lines: 20-21

    def test_passing_an_object():
        # assert_equal(text(object), 'I got: object')
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        # assert_equal(text(bool), 'I got: bool')
        assert_equal(text(bool), "I got: <class 'bool'>")
        # assert_equal(text(int), 'I got: int')
        assert_equal(text(int), "I got: <class 'int'>")
        # assert_equal(text(float), 'I got: float')
        assert_equal(text(float), "I got: <class 'float'>")
        # assert_equal(text(str), 'I got: str')
        assert_equal(text(str), "I got: <class 'str'>")
        # assert_equal(text(tuple), 'I got: tuple')
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        # assert_equal(text(list), 'I got: list')
        assert_equal(text(list), "I got: <class 'list'>")
        # assert_equal(text(set), 'I got: set')
        assert_equal(text(set), "I got: <class 'set'>")
        # assert_equal(text(dict), 'I got: dict')
        assert_equal(text(dict), "I got: <class 'dict'>")


    # Exceptions seen

  all the tests are passing because Python_ uses the string_ representation of the :ref:`object<what is an object?>` in the curly braces ``{ }``

  .. code-block:: shell

    text(any object) ->  "I got: <class 'any object'>"
    └── def text(the_input):
        ├── the_input = dict
        └── return f'I got: {     the_input      }'
            return  "I got:  <class 'any object'> "

* I remove the commented lines from :ref:`test_passing_an_object`

  .. code-block:: python
    :caption: telephone/tests/test_telephone.py
    :lineno-start: 58

    def test_passing_an_object():
        assert_equal(
            text(object), "I got: <class 'object'>"
        )
        assert_equal(text(bool), "I got: <class 'bool'>")
        assert_equal(text(int), "I got: <class 'int'>")
        assert_equal(text(float), "I got: <class 'float'>")
        assert_equal(text(str), "I got: <class 'str'>")
        assert_equal(text(tuple), "I got: <class 'tuple'>")
        assert_equal(text(list), "I got: <class 'list'>")
        assert_equal(text(set), "I got: <class 'set'>")
        assert_equal(text(dict), "I got: <class 'dict'>")


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_passing_an_object'

  the terminal_ shows a summary of the changes then goes back to the command line.

:ref:`I can pass any object as input to a function<test_passing_an_object>`.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_telephone.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``telephone``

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

* I ran tests to see what happens when I pass :ref:`objects<what is an object?>` from a test to a program_ and place them in an :ref:`f-string<what is string interpolation?>` which is one way to do :ref:`string interpolation<what is string interpolation?>`.
* I still have the problem where I wrote the :ref:`assert_equal function<extract assert_equal function>` in this project, even though I wrote it in previous projects. There has to be a better way where I can write the :ref:`function<what is a function?>` once, then use it any time or anywhere I want.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<telephone tests>`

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

:ref:`would you like to test separating the tests from the solutions?<separate and equal>`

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
