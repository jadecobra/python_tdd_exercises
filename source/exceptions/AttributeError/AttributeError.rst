.. meta::
  :description: What causes AttributeError in Python? Step-by-step TDD tutorial in the attribute_error project that deliberately triggers AttributeError: module 'src.attribute_error' has no attribute 'variable_00' (and with "Did you mean" suggestions in later steps). Side-effect NameError: name 'variable_00' is not defined when a bare name is not assigned yet, and TypeError: 'NoneType' object is not callable when a name assigned None is called as a function. Fix by adding 10 module variables (chained from None) then 10 functions (each returning the previous) in src/attribute_error/__init__.py (uv init already creates that package file; GREEN deletes the stub then defines names). Tests use bare attribute access and calls (no assert statement needed for the main tests; the access itself must not raise). Demonstrates that variables and functions are attributes of the module and "in Python everything is an object". Re-uses the initial test_failure from AssertionError. Covers uv init attribute_error, mkdir tests, tests/__init__.py, requirements.txt with pytest + pytest-watcher, uv add --requirement requirements.txt, uv run pytest-watcher . --now, git commit after setup and after each test, remove the commented lines on the impl. Part of the Pumping Python TDD book by Jacob Itegboje.
  :keywords: Jacob Itegboje, Pumping Python, python AttributeError, what causes AttributeError, AttributeError: module 'src.attribute_error' has no attribute, AttributeError Did you mean, python AttributeError fix, TDD AttributeError, red green refactor attributes, uv init attribute_error, src.attribute_error, src/attribute_error/__init__.py, bare attribute access, no assert needed for AttributeError test, python module has no attribute, variables are attributes of modules, functions are attributes of modules, python everything is an object, uv src package layout, pytest-watcher AttributeError, AssertionError assert False is True, 'NoneType' object is not callable, NameError name is not defined, 10 variables 10 functions, uv add --requirement, uv run pytest-watcher . --now, git commit, remove the commented lines, Pumping Python exceptions, python TDD for beginners AttributeError

.. include:: ../../links.rst

.. _AttributeError: https://docs.python.org/3/library/exceptions.html?highlight=exceptions#AttributeError

#################################################################################
what is an attribute?
#################################################################################

----

An :ref:`attribute<what causes AttributeError?>` is a name (:ref:`variable?<what is a variable?>`) for something that belongs to :ref:`an object (a class)<what is an object?>`, for example, a human being has :ref:`attributes<what causes AttributeError?>` like height, weight, sex and color, they are also known as properties.

----

*********************************************************************************
what causes AttributeError?
*********************************************************************************

AttributeError_ happens when a name that is NOT in an :ref:`object (everything in Python is an object)<what is an object?>` is used.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/attribute_error/tests/test_attribute_error.py
  :caption: attribute_error/tests/test_attribute_error.py
  :language: python
  :linenos:
  :lines: 1-14

.. literalinclude:: ../../code/attribute_error/tests/test_attribute_error.py
  :caption: attribute_error/tests/test_attribute_error.py
  :language: python
  :lineno-start: 17
  :lines: 17-

*********************************************************************************
questions about AttributeError
*********************************************************************************

* :ref:`what causes AttributeError?`
* :ref:`what is an attribute?`

----

*********************************************************************************
start the project
*********************************************************************************

* I name this project ``attribute_error``
* I open a terminal_
* I `change directory`_ to the ``attribute_error`` folder_ in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd attribute_error

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    cd: no such file or directory: attribute_error

  there is no folder_ with the name ``attribute_error`` in this folder_.

* I use uv_ to make a directory_ for the project and initialize it

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv init attribute_error

  the terminal_ shows

  .. code-block:: shell
    :caption: terminal

    Initialized project `attribute-error`
    at `.../pumping_python/attribute_error`

  then goes back to the command line.

* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd attribute_error

  the terminal_ shows I am in the ``attribute_error`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/attribute_error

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

        touch tests/test_attribute_error.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_attribute_error.py

  the terminal_ goes back to the command line.

* I open ``test_attribute_error.py`` from the ``tests`` folder_

* I add :ref:`the first failing test<test_failure>` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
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

* I add the new files_ and folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

  the terminal_ goes back to the command line.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'setup project'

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

    test_attribute_error.py:2: AssertionError
    ================ short test summary info =================
    FAILED test_attribute_error.py::test_failure - assert False is True
    =================== 1 failed in X.YZs ====================

  because :ref:`False<test_what_is_false>` is NOT :ref:`True<test_what_is_true>`.

  .. admonition:: if the terminal_ does not show the same error, then check if

    * your ``tests/__init__.py`` has two underscores (__) before and after ``init`` for ``__init__.py`` not ``_init_.py``
    * you ran ``echo "pytest-watcher" >> requirements.txt``, to add ``pytest-watcher`` to the requirements file_

    and try ``uv run pytest-watcher . --now`` again

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :linenos:
    :emphasize-lines: 5-6
    :emphasize-text: AssertionError

    def test_failure():
        assert False is True


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :linenos:
    :emphasize-lines: 2-3

    def test_failure():
        # assert False is True
        assert False is False


    # Exceptions seen
    # AssertionError

  the test passes.

* I add an `import statement`_ at the top of ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :linenos:
    :emphasize-lines: 1

    import src.attribute_error

----

*********************************************************************************
test_attribute_error_w_variables
*********************************************************************************

:ref:`AttributeError<what causes AttributeError?>` happens when I use a :ref:`variable<what is a variable?>` that does not exist in an :ref:`object<what is an object?>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I change :ref:`test_failure` to ``test_attribute_error_w_variables``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :linenos:
    :emphasize-lines: 4-5

    import src.attribute_error


    def test_attribute_error_w_variables():
        src.attribute_error.variable_00


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_00'

  because Python_ follows this path when ``src.attribute_error.variable_00`` runs

  .. code-block:: shell

    src.attribute_error.variable_00
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_00 # does not exist

  which raises :ref:`AttributeError<what causes AttributeError?>` since there is nothing named ``variable_00`` in the ``attribute_error`` :ref:`module<what is a module?>` in the ``src`` folder_.

* I add AttributeError_ to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 8
    :emphasize-lines: 3
    :emphasize-text: AttributeError

    # Exceptions seen
    # AssertionError
    # AttributeError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I open ``__init__.py`` from the ``attribute_error`` folder_ in the ``src`` folder_

* I delete the text in the file_ then add ``variable_00`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 1

    variable_00

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: shell
    :caption: terminal

    NameError: name 'variable_00' is not defined

  because I used a name that is not defined in this file_.

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 8
    :emphasize-lines: 4
    :emphasize-text: NameError

    # Exceptions seen
    # AssertionError
    # AttributeError
    # NameError

* I point ``variable_00`` to :ref:`None<what is None?>` to define it, in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    # variable_00
    variable_00 = None

  the test passes because

  - Python_ brings in an :ref:`object<what is an object?>` for the ``src/attribute_error/__init__.py`` file_ from the ``src`` folder_ so I can use it in ``tests/test_attribute_error.py`` as ``src.attribute_error`` when ``import src.attribute_error`` runs.
  - Python_ looks at what the ``variable_00`` :ref:`variable<what is a variable?>` from the :ref:`object<what is an object?>` it imported for the ``src/attribute_error/__init__.py`` file_ from the ``src`` folder_ (``src.attribute_error``) points to when ``src.attribute_error.variable_00`` runs.

  I think of ``src.attribute_error.variable_00`` like an address

  .. code-block:: shell

    src.attribute_error.variable_00
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_00 = None

  - ``variable_00`` is something in ``attribute_error``, in this case it is a :ref:`variable<what is a variable?>` in ``attribute_error``
  - ``attribute_error`` is something in ``src``, in this case it is ``src/attribute_error/__init__.py`` (a :ref:`module<what is a module?>`) in the ``src`` folder_
  - ``src`` is something Python_ can import (a :ref:`module<what is a module?>`, `Python package`_ or folder_)
  - ``variable_00`` is now an :ref:`attribute/property<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_. I can use it from outside the file_ with ``src.attribute_error.variable_00``

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a statement for ``variable_01`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 3

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_01'.
                    Did you mean: 'variable_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``variable_01`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 3

    # variable_00
    variable_00 = None
    variable_01

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: shell
    :caption: terminal

    NameError: name 'variable_01' is not defined

* I point it to ``variable_00`` to define it

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 3-4

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00

  the test passes because ``variable_01`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_01``

  .. code-block:: shell

    src.attribute_error.variable_01
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_01 = variable_00

* I add a statement for ``variable_02`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 4

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal
    :force:

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_02'.
                    Did you mean: 'variable_00'?

* I add ``variable_02`` and point it to ``variable_01`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 5

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01

  the test passes because ``variable_02`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_02``

  .. code-block:: shell

    src.attribute_error.variable_02
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_02 = variable_01

* I add a line for ``variable_03`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 5

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_03'.
                    Did you mean: 'variable_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``variable_03`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 6

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02

  the test passes because ``variable_03`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_03``

  .. code-block:: shell

    src.attribute_error.variable_03
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_03 = variable_02

* I add a line for ``variable_04`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 6

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_04'.
                    Did you mean: 'variable_00'?

* I add ``variable_04`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 7

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03

  the test passes because ``variable_04`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_04``

  .. code-block:: shell

    src.attribute_error.variable_04
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_04 = variable_03

* I add a line for ``variable_05`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 7

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04
        src.attribute_error.variable_05


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_05'.
                    Did you mean: 'variable_00'?

* I add ``variable_05`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 8

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04

  the test passes because ``variable_05`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_05``

  .. code-block:: shell

    src.attribute_error.variable_05
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_05 = variable_04

* I add a line for ``variable_06`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 8

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04
        src.attribute_error.variable_05
        src.attribute_error.variable_06


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_06'.
                    Did you mean: 'variable_00'?

* I add ``variable_06`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 9

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04
    variable_06 = variable_05

  the test passes because ``variable_06`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_06``

  .. code-block:: shell

    src.attribute_error.variable_06
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_06 = variable_05

* I add a line for ``variable_07`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 9

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04
        src.attribute_error.variable_05
        src.attribute_error.variable_06
        src.attribute_error.variable_07


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_07'.
                    Did you mean: 'variable_00'?

* I add ``variable_07`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 10

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04
    variable_06 = variable_05
    variable_07 = variable_06

  the test passes because ``variable_07`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_07``

  .. code-block:: shell

    src.attribute_error.variable_07
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_07 = variable_06

* I add a line for ``variable_08`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 10

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04
        src.attribute_error.variable_05
        src.attribute_error.variable_06
        src.attribute_error.variable_07
        src.attribute_error.variable_08


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_08'.
                    Did you mean: 'variable_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``variable_08`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 11

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04
    variable_06 = variable_05
    variable_07 = variable_06
    variable_08 = variable_07

  the test passes because ``variable_08`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_08``

  .. code-block:: shell

    src.attribute_error.variable_08
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_08 = variable_07

* I add a line for ``variable_09`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 4
    :emphasize-lines: 11

    def test_attribute_error_w_variables():
        src.attribute_error.variable_00
        src.attribute_error.variable_01
        src.attribute_error.variable_02
        src.attribute_error.variable_03
        src.attribute_error.variable_04
        src.attribute_error.variable_05
        src.attribute_error.variable_06
        src.attribute_error.variable_07
        src.attribute_error.variable_08
        src.attribute_error.variable_09


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'variable_09'.
                    Did you mean: 'variable_00'?

* I add ``variable_09`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:
    :emphasize-lines: 12

    # variable_00
    variable_00 = None
    # variable_01
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04
    variable_06 = variable_05
    variable_07 = variable_06
    variable_08 = variable_07
    variable_09 = variable_08

  the test passes because ``variable_09`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can use it from outside the file_ with ``src.attribute_error.variable_09``

  .. code-block:: shell

    src.attribute_error.variable_09
    └── src/
        └── attribute_error/
            └── __init__.py
                └── variable_09 = variable_08

* I remove the commented lines

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :linenos:

    variable_00 = None
    variable_01 = variable_00
    variable_02 = variable_01
    variable_03 = variable_02
    variable_04 = variable_03
    variable_05 = variable_04
    variable_06 = variable_05
    variable_07 = variable_06
    variable_08 = variable_07
    variable_09 = variable_08

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_attribute_error_w_variables'

:ref:`A variable in a module is an attribute of the module<test_attribute_error_w_variables>`.

----

*********************************************************************************
test_attribute_error_w_functions
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test with a :ref:`function call<how to call a function>`, to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 14
    :emphasize-lines: 4-5

        src.attribute_error.variable_09


    def test_attribute_error_w_functions():
        src.attribute_error.function_00()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_00'

  because there is nothing named ``function_00`` in ``src/attribute_error/__init__.py`` in the ``src`` folder_.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add the name and point it to ``variable_09`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 10
    :emphasize-lines: 4

    variable_09 = variable_08


    function_00 = variable_09

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 21
    :emphasize-lines: 5
    :emphasize-text: TypeError

    # Exceptions seen
    # AssertionError
    # AttributeError
    # NameError
    # TypeError

* I change the :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 10
    :emphasize-lines: 4-5

    variable_09 = variable_08


    # function_00 = variable_09
    def function_00(): return variable_09

  the test passes because ``function_00`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_00()``

  .. code-block:: shell

    src.attribute_error.function_00() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_00(): return variable_09

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented line

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 10

    variable_09 = variable_08


    def function_00(): return variable_09

  time to make it a drill.

* I add a :ref:`call<how to call a function>` to ``function_01`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 3

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_01'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_01`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 2

    def function_00(): return variable_09
    def function_01(): return function_00()

  the test passes because ``function_01`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_01()``

  .. code-block:: shell

    src.attribute_error.function_01() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_01(): return function_00()

* I add a :ref:`call<how to call a function>` to ``function_02`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 4

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_02'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_02`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 3

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()

  the test passes because ``function_02`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_02()``

  .. code-block:: shell

    src.attribute_error.function_02() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_02(): return function_01()

* I add a :ref:`call<how to call a function>` to ``function_03`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 5

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_03'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_03`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 4

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()

  the test passes because ``function_03`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_03()``

  .. code-block:: shell

    src.attribute_error.function_03() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_03(): return function_02()

* I add a :ref:`call<how to call a function>` to ``function_04`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 6

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_04'.
                    Did you mean: 'function_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`definition<how to make a function>` for ``function_04`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 5

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()

  the test passes because ``function_04`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_04()``

  .. code-block:: shell

    src.attribute_error.function_04() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_04(): return function_03()

* I add a :ref:`call<how to call a function>` to ``function_05`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 7

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()
        src.attribute_error.function_05()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_05'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_05`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 6

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()
    def function_05(): return function_04()

  the test passes because ``function_05`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_05()``

  .. code-block:: shell

    src.attribute_error.function_05() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_05(): return function_04()

* I add a :ref:`call<how to call a function>` to ``function_06`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 8

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()
        src.attribute_error.function_05()
        src.attribute_error.function_06()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_06'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_06`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 7

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()
    def function_05(): return function_04()
    def function_06(): return function_05()

  the test passes because ``function_06`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_06()``

  .. code-block:: shell

    src.attribute_error.function_06() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_06(): return function_05()

* I add a :ref:`call<how to call a function>` to ``function_07`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 9

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()
        src.attribute_error.function_05()
        src.attribute_error.function_06()
        src.attribute_error.function_07()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_07'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_07`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 8

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()
    def function_05(): return function_04()
    def function_06(): return function_05()
    def function_07(): return function_06()

  the test passes because ``function_07`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_07()``

  .. code-block:: shell

    src.attribute_error.function_07() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_07(): return function_06()

* I add a :ref:`call<how to call a function>` to ``function_08`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 10

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()
        src.attribute_error.function_05()
        src.attribute_error.function_06()
        src.attribute_error.function_07()
        src.attribute_error.function_08()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_08'.
                    Did you mean: 'function_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`definition<how to make a function>` for ``function_08`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 9

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()
    def function_05(): return function_04()
    def function_06(): return function_05()
    def function_07(): return function_06()
    def function_08(): return function_07()

  the test passes because ``function_08`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_08()``

  .. code-block:: shell

    src.attribute_error.function_08() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_08(): return function_07()

* I add a :ref:`call<how to call a function>` to ``function_09`` from :ref:`test_attribute_error_w_functions` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 11

    def test_attribute_error_w_functions():
        src.attribute_error.function_00()
        src.attribute_error.function_01()
        src.attribute_error.function_02()
        src.attribute_error.function_03()
        src.attribute_error.function_04()
        src.attribute_error.function_05()
        src.attribute_error.function_06()
        src.attribute_error.function_07()
        src.attribute_error.function_08()
        src.attribute_error.function_09()


    # Exceptions seen

  the terminal_ is my friend, and shows AttributeError_

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'function_09'.
                    Did you mean: 'function_00'?

* I add a :ref:`definition<how to make a function>` for ``function_09`` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 10

    def function_00(): return variable_09
    def function_01(): return function_00()
    def function_02(): return function_01()
    def function_03(): return function_02()
    def function_04(): return function_03()
    def function_05(): return function_04()
    def function_06(): return function_05()
    def function_07(): return function_06()
    def function_08(): return function_07()
    def function_09(): return function_08()

  the test passes because ``function_09`` is now an :ref:`attribute<what is an object attribute?>` of ``src/attribute_error/__init__.py`` in the ``src`` folder_, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.function_09()``

  .. code-block:: shell

    src.attribute_error.function_09() -> None
    └── src/
        └── attribute_error/
            └── __init__.py
                └── def function_09(): return function_08()

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_attribute_error_w_functions'

:ref:`A function in a module is an attribute of the module<test_attribute_error_w_functions>`.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``src/attribute_error/__init__.py`` and ``tests/test_attribute_error.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``attribute_error``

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

I ran tests for :ref:`AttributeError<what causes AttributeError?>` that showed

* :ref:`A function in a module is an attribute of the module<test_attribute_error_w_functions>`.
* :ref:`A variable in a module is an attribute of the module<test_attribute_error_w_variables>`.

My problem with the tests is that they all show the correct way to use :ref:`attributes<what is an object attribute?>` I made in ``src/attribute_error/__init__.py``. If someone reads the file_ or runs it, there is no way for them to know how the code relates to :ref:`AttributeError<what causes AttributeError?>` unless they go through the process with me, :ref:`there has to be a better way<another way to test if an Exception is raised>`.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<what causes AttributeError?: tests and solutions>`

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
* :ref:`I know how to separate tests from solutions<separate and equal>`.
* :ref:`I know what causes AttributeError<what causes AttributeError?>`.

:ref:`Would you like to test making a person with f-strings?<how to make a person with f-strings>`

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
