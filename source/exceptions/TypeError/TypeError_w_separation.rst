.. meta::
  :description: Separate tests from solutions ("separate and equal") in the type_error project with TDD. Move function_00–function_08 from tests/test_type_error.py into src/type_error/__init__.py: import src.type_error, reroute calls to src.type_error.function_N, remove commented local calls, then delete the local defs. Real errors on the way: "NameError: name 'src' is not defined", "AttributeError: module 'src.type_error' has no attribute 'function_00'", plus TypeError while renaming signatures so keyword tests match (unexpected keyword, missing required positional, function_08 multiple values for 'argument' until def function_08(name, argument)). Three tests keep working: test_type_error_w_positional_arguments, test_type_error_w_keyword_arguments, test_type_error_w_args_and_kwargs (mixed call function_08('positional', argument='keyword')). uv run pytest-watcher . --now, git commit --all --message 'move functions to src'. Review: I can write solutions in a different module from the tests. Jacob Itegboje Pumping Python TDD.
  :keywords: Jacob Itegboje, Pumping Python, separate and equal TypeError, separate tests from solutions, src/type_error/__init__.py, import src.type_error, src.type_error.function_00, NameError name 'src' is not defined, AttributeError module 'src.type_error' has no attribute, TypeError unexpected keyword argument, TypeError missing required positional argument, TypeError multiple values for argument, function_08(name, argument), test_type_error_w_separation, remove the commented lines, uv pytest-watcher, git commit, I can write solutions in a different module from the tests, TypeError continuation, python src package

.. include:: ../../links.rst

.. _TypeError: https://docs.python.org/3/library/exceptions.html?highlight=exceptions#TypeError

#################################################################################
separate and equal TypeError
#################################################################################

----

I want to move the :ref:`functions<what is a function?>` from ``tests/test_type_error.py`` to ``src/type_error/__init__.py`` so that I can keep the tests and solutions separate.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/type_error/tests/test_type_error_w_separation.py
  :caption: type_error/tests/test_type_error.py
  :language: python
  :linenos:
  :lines: 1-13

.. literalinclude:: ../../code/type_error/tests/test_type_error_w_separation.py
  :caption: type_error/tests/test_type_error.py
  :language: python
  :lineno-start: 16
  :lines: 16-52

.. literalinclude:: ../../code/type_error/tests/test_type_error_w_separation.py
  :caption: type_error/tests/test_type_error.py
  :language: python
  :lineno-start: 55
  :lines: 55-

----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I `change directory`_ to the :ref:`type_error folder<what causes TypeError?>` in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd type_error

  the terminal_ shows I am in the :ref:`type_error folder<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    .../pumping_python/type_error

* I open ``test_type_error.py`` from the ``tests`` folder_

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    test_type_error.py ...                              [100%]

    =================== 3 passed in X.YZs ====================

----

*********************************************************************************
mass migration
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I change the :ref:`call<how to call a function with input>` to ``function_00`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_00`` of the ``type_error`` :ref:`module<what is a module?>` in the ``src`` folder_

.. code-block:: python
  :caption: type_error/tests/test_type_error.py
  :lineno-start: 43
  :emphasize-lines: 2-3

  def test_type_error_w_positional_arguments():
      # function_00('a')
      src.type_error.function_00('a')
      function_01('a', 'b')
      function_02('a', 'b', 'c')
      function_03('a', 'b', 'c', 'd')
      function_04('a')
      function_05('a', 'b')
      function_06('a', 'b', 'c')
      function_07('a', 'b', 'c', 'd')
      function_08('last', 'one')


  def test_type_error_w_keyword_arguments():

the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

.. code-block:: python
  :caption: terminal

  NameError: name 'src' is not defined

because ``src`` is not defined in ``tests/test_type_error.py``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add an `import statement`_ at the top of ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :linenos:
    :emphasize-lines: 1

    import src.type_error


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_00'

  because there is nothing in the ``type_error`` :ref:`module<what is a module?>` in the ``src`` folder_ with the name ``function_00``.

* I add :ref:`AttributeError<what causes AttributeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 130
    :emphasize-lines: 5
    :emphasize-text: AttributeError

    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

* I open ``__init__.py`` from the ``type_error`` folder_ from the ``src`` folder_

* I delete the text in the file_ then add a :ref:`definition<how to make a function>` for ``function_00`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    def function_00():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_00() takes
               0 positional arguments but 1 was given

* I add a name to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 2-3

    # def function_00():
    def function_00(one):
        return None

  the test passes because

  - Python_ brings in an :ref:`object<what is an object?>` for the ``src/type_error/__init__.py`` file_ from the ``src`` folder_ so I can use it in ``tests/test_type_error.py`` as ``src.type_error`` when ``import src.type_error`` runs.
  - Python_ :ref:`calls<how to call a function with input>` the ``function_00`` :ref:`function<what is a function?>` from the :ref:`object<what is an object?>` it imported for the ``src/type_error/__init__.py`` file_ from the ``src`` folder_ (``src.type_error``) when ``src.type_error.function_00`` is :ref:`called<how to call a function with input>`.

  I think of ``src.type_error.function_00`` like an address

  .. code-block:: shell

    src.type_error.function_00
    src/
    └── type_error/
        └── __init__.py
            └── def function_00(one):
                └── return None

  - ``function_00`` is something in ``type_error``, in this case it is a :ref:`function<what is a function?>` in ``__init__.py`` in the ``type_error`` folder_.
  - ``type_error`` is something in ``src``, in this case it is a folder_ in the ``src`` folder_.
  - ``src`` is something Python_ can import (a :ref:`module<what is a module?>`, `Python package`_ or folder_).
  - ``function_00`` is now an :ref:`attribute/property<what is an object attribute?>` of ``src/type_error/__init__.py``. I can use it from outside the file_ with ``src.type_error.function_00``.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the :ref:`call<how to call a function with input>` to ``function_01`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_01`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 46
    :emphasize-lines: 4-5

    def test_type_error_w_positional_arguments():
        # function_00('a')
        src.type_error.function_00('a')
        # function_01('a', 'b')
        src.type_error.function_01('a', 'b')
        function_02('a', 'b', 'c')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_01'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_01`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 6-7

    # def function_00():
    def function_00(one):
        return None


    def function_01():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_01() takes
               0 positional arguments but 2 were given

* I add two names in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 6-7

    # def function_00():
    def function_00(one):
        return None


    # def function_01():
    def function_01(one, two):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_01`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_01
    src/
    └── type_error/
        └── __init__.py
            └── def function_01(one, two):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_02`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_02`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 50
    :emphasize-lines: 2-3

        src.type_error.function_01('a', 'b')
        # function_02('a', 'b', 'c')
        src.type_error.function_02('a', 'b', 'c')
        function_03('a', 'b', 'c', 'd')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_02'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_02`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 6
    :emphasize-lines: 6-7

    # def function_01():
    def function_01(one, two):
        return None


    def function_02():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_02() takes
               0 positional arguments but 3 were given

* I add three names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 6
    :emphasize-lines: 6-7

    # def function_01():
    def function_01(one, two):
        return None


    # def function_02():
    def function_02(one, two, three):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_02`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_02
    src/
    └── type_error/
        └── __init__.py
            └── def function_02(one, two, three):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_03`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_03`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 52
    :emphasize-lines: 2-3

        src.type_error.function_02('a', 'b', 'c')
        # function_03('a', 'b', 'c', 'd')
        src.type_error.function_03('a', 'b', 'c', 'd')
        function_04('a')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_03'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_03`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 11
    :emphasize-lines: 6-7

    # def function_02():
    def function_02(one, two, three):
        return None


    def function_03():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_03() takes
               0 positional arguments but 4 were given

* I add four names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 11
    :emphasize-lines: 6-7

    # def function_02():
    def function_02(one, two, three):
        return None


    # def function_03():
    def function_03(one, two, three, four):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_03`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_03
    src/
    └── type_error/
        └── __init__.py
            └── def function_03(one, two, three, four):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_04`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_04`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 54
    :emphasize-lines: 2-3

        src.type_error.function_03('a', 'b', 'c', 'd')
        # function_04('a')
        src.type_error.function_04('a')
        function_05('a', 'b')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_04'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_04`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 6-7

    # def function_03():
    def function_03(one, two, three, four):
        return None


    def function_04():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_04() takes
               0 positional arguments but 1 was given

* I add ``one`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 6-7

    # def function_03():
    def function_03(one, two, three, four):
        return None


    # def function_04():
    def function_04(one):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_04`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_04
    src/
    └── type_error/
        └── __init__.py
            └── def function_04(one):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_05`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_05`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 56
    :emphasize-lines: 2-3

        src.type_error.function_04('a')
        # function_05('a', 'b')
        src.type_error.function_05('a', 'b')
        function_06('a', 'b', 'c')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_05'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_05`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 21
    :emphasize-lines: 6-7

    # def function_04():
    def function_04(one):
        return None


    def function_05():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_05() takes
               0 positional arguments but 2 were given

* I add two names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 21
    :emphasize-lines: 6-7

    # def function_04():
    def function_04(one):
        return None


    # def function_05():
    def function_05(one, two):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_05`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_05
    src/
    └── type_error/
        └── __init__.py
            └── def function_05(one, two):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_06`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_06`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 58
    :emphasize-lines: 2-3

        src.type_error.function_05('a', 'b')
        # function_06('a', 'b', 'c')
        src.type_error.function_06('a', 'b', 'c')
        function_07('a', 'b', 'c', 'd')


  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_06'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_06`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 26
    :emphasize-lines: 6-7

    # def function_05():
    def function_05(one, two):
        return None


    def function_06():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_06() takes
               0 positional arguments but 3 were given

* I add three names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 26
    :emphasize-lines: 6-7

    # def function_05():
    def function_05(one, two):
        return None


    # def function_06():
    def function_06(one, two, three):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_06`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_06
    src/
    └── type_error/
        └── __init__.py
            └── def function_06(one, two, three):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_07`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_07`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 60
    :emphasize-lines: 2-3

        src.type_error.function_06('a', 'b', 'c')
        # function_07('a', 'b', 'c', 'd')
        src.type_error.function_07('a', 'b', 'c', 'd')
        function_08('last', 'one')


    def test_type_error_w_keyword_arguments():

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_07'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_07`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 31
    :emphasize-lines: 6-7

    # def function_06():
    def function_06(one, two, three):
        return None


    def function_07():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_07() takes
               0 positional arguments but 4 were given

* I add four names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 31
    :emphasize-lines: 6-7

    # def function_06():
    def function_06(one, two, three):
        return None


    # def function_07():
    def function_07(one, two, three, four):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_07`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_07
    src/
    └── type_error/
        └── __init__.py
            └── def function_07(one, two, three, four):
                └── return None

* I change the :ref:`call<how to call a function with input>` to ``function_08`` in :ref:`test_type_error_w_positional_arguments` to be a :ref:`call<how to call a function with input>` to ``function_08`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 62
    :emphasize-lines: 2-3

        src.type_error.function_07('a', 'b', 'c', 'd')
        # function_08('last', 'one')
        src.type_error.function_08('last', 'one')


    def test_type_error_w_keyword_arguments():

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'function_08'.
                    Did you mean: 'function_00'?

* I add a :ref:`function definition<how to make a function>` for ``function_08`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 36
    :emphasize-lines: 6-7

    # def function_07():
    def function_07(one, two, three, four):
        return None


    def function_08():
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_08() takes
               0 positional arguments but 2 were given

* I add two names to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 36
    :emphasize-lines: 6-7

    # def function_07():
    def function_07(one, two, three, four):
        return None


    # def function_08():
    def function_08(one, two):
        return None

  the test passes because Python_ follows this path when ``src.type_error.function_08`` is :ref:`called<how to call a function with input>`

  .. code-block:: shell

    src.type_error.function_08
    src/
    └── type_error/
        └── __init__.py
            └── def function_08(one, two):
                └── return None

* I remove the commented lines from :ref:`test_type_error_w_positional_arguments` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 46

    def test_type_error_w_positional_arguments():
        src.type_error.function_00('a')
        src.type_error.function_01('a', 'b')
        src.type_error.function_02('a', 'b', 'c')
        src.type_error.function_03('a', 'b', 'c', 'd')
        src.type_error.function_04('a')
        src.type_error.function_05('a', 'b')
        src.type_error.function_06('a', 'b', 'c')
        src.type_error.function_07('a', 'b', 'c', 'd')
        src.type_error.function_08('last', 'one')


    def test_type_error_w_keyword_arguments():

----

* I change the :ref:`call<how to call a function with input>` to ``function_00`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_00`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 58
    :emphasize-lines: 2-3

    def test_type_error_w_keyword_arguments():
        # function_00(the_input=0)
        src.type_error.function_00(the_input=0)
        function_01(
            first='first',
            second={'key': 'value'},
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_00() got
               an unexpected keyword argument 'the_input'

  because the :ref:`call<how to call a function with input>` uses a :ref:`name<test_keyword_arguments>` (``the_input``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I add ``the_input`` to the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_00`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 2-3

    # def function_00():
    # def function_00(one):
    def function_00(one, the_input):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_00() missing
                   1 required positional argument: 'the_input'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_00() missing
                   1 required positional argument: 'one'

  my change broke a test that was passing.

* I remove ``one`` from the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 3-4

    # def function_00():
    # def function_00(one):
    # def function_00(one, the_input):
    def function_00(the_input):
        return None


    # def function_01():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_01`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_01`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 58
    :emphasize-lines: 4-5

    def test_type_error_w_keyword_arguments():
        # function_00(the_input=0)
        src.type_error.function_00(the_input=0)
        # function_01(
        src.type_error.function_01(
            first='first',
            second={'key': 'value'},
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_01() got
               an unexpected keyword argument 'first'

  because the :ref:`call<how to call a function with input>` uses a :ref:`name<test_keyword_arguments>` (``first``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I add ``first`` to the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_01`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 8
    :emphasize-lines: 2-3

    # def function_01():
    # def function_01(one, two):
    def function_01(one, two, first):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_01() missing
                   1 required positional argument: 'first'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_01() got
                   an unexpected keyword argument 'second'

  another change that broke a test that was passing.

* I add ``second`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 8
    :emphasize-lines: 3-4

    # def function_01():
    # def function_01(one, two):
    # def function_01(one, two, first):
    def function_01(one, two, first, second):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_01() missing
                   2 required positional arguments:
                   'first' and 'second'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_01() missing
                   2 required positional arguments:
                   'one' and 'two'

* I remove ``one`` and ``two`` from the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 8
    :emphasize-lines: 4-5

    # def function_01():
    # def function_01(one, two):
    # def function_01(one, two, first):
    # def function_01(one, two, first, second):
    def function_01(first, second):
        return None


    # def function_02():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_02`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_02`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 62
    :emphasize-lines: 5-6

        src.type_error.function_01(
            first='first',
            second={'key': 'value'},
        )
        # function_02(
        src.type_error.function_02(
            third=(0, 1, 2, 'n'),
            second=[0, 1, 2, 'n'],
            first={0, 1, 2, 'n'},
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_02() got
               an unexpected keyword argument 'third'

  because the :ref:`call<how to call a function with input>` uses a :ref:`name<test_keyword_arguments>` (``third``) that ...

* I add ``third`` to the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_02`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 2-3

    # def function_02():
    # def function_02(one, two, three):
    def function_02(one, two, three, third):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_02() missing
                   1 required positional argument: 'third'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_02() got
                   an unexpected keyword argument 'second'

  I broke a test that was passing.

* I add ``second`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 3-4

    # def function_02():
    # def function_02(one, two, three):
    # def function_02(one, two, three, third):
    def function_02(one, two, three, third, second):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_02() missing
                   2 required positional arguments:
                   'third' and 'second'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_02() got
                   an unexpected keyword argument 'first'

* I add ``first`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 4-8

    # def function_02():
    # def function_02(one, two, three):
    # def function_02(one, two, three, third):
    # def function_02(one, two, three, third, second):
    def function_02(
            one, two, three,
            third, second, first,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_02() missing
                   3 required positional arguments:
                   'third', 'second', and 'first'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_02() missing
                   3 required positional arguments:
                   'one', 'two', and 'three'

* I remove ``one``, ``two`` and ``three`` from the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 16
    :emphasize-lines: 7

    # def function_02():
    # def function_02(one, two, three):
    # def function_02(one, two, three, third):
    # def function_02(one, two, three, third, second):
    def function_02(
            # one, two, three,
            third, second, first,
        ):
        return None


    # def function_03():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_03`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_03`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 67
    :emphasize-lines: 6-7

        src.type_error.function_02(
            third=(0, 1, 2, 'n'),
            second=[0, 1, 2, 'n'],
            first={0, 1, 2, 'n'},
        )
        # function_03(
        src.type_error.function_03(
            first=None,
            second=False,
            third=True,
            fourth=4,
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_03() got
               an unexpected keyword argument 'first'

  because ...

* I add ``first`` to the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_03`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 27
    :emphasize-lines: 2-3

    # def function_03():
    # def function_03(one, two, three, four):
    def function_03(one, two, three, four, first):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_03() missing
                   1 required positional argument: 'first'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_03() got
                   an unexpected keyword argument 'second'

* I add ``second`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 27
    :emphasize-lines: 3-7

    # def function_03():
    # def function_03(one, two, three, four):
    # def function_03(one, two, three, four, first):
    def function_03(
            one, two, three, four,
            first, second,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_03() missing
                   2 required positional arguments:
                   'first' and 'second'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_03() got
                   an unexpected keyword argument 'third'

  because there is a

  - :ref:`call<how to call a function with input>` that does not have the same number of arguments as the parentheses of its :ref:`definition<how to make a function that takes input>`.
  - :ref:`call<how to call a function with input>` that uses a :ref:`name<test_keyword_arguments>` (``third``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I add ``third`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 27
    :emphasize-lines: 6-7

    # def function_03():
    # def function_03(one, two, three, four):
    # def function_03(one, two, three, four, first):
    def function_03(
            one, two, three, four,
            # first, second,
            first, second, third,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_03() missing
                   3 required positional arguments:
                   'first', 'second', and 'third'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_03() got
                   an unexpected keyword argument 'fourth'.
                   Did you mean 'four'?

  because there is a

  - :ref:`call<how to call a function with input>` that does not have the same number of arguments as the parentheses of its :ref:`definition<how to make a function that takes input>`.
  - :ref:`call<how to call a function with input>` that uses a :ref:`name<test_keyword_arguments>` (``fourth``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I add ``fourth`` to the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 27
    :emphasize-lines: 7-8

    # def function_03():
    # def function_03(one, two, three, four):
    # def function_03(one, two, three, four, first):
    def function_03(
            one, two, three, four,
            # first, second,
            # first, second, third,
            first, second, third, fourth,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    FAILED ...::test_type_error_w_positional_arguments -
        TypeError: function_03() missing
                   4 required positional arguments:
                   'first', 'second', 'third', and 'fourth'
    FAILED ...::test_type_error_w_keyword_arguments -
        TypeError: function_03() missing
                   4 required positional arguments:
                   'one', 'two', 'three', and 'four'

* I remove ``one``, ``two``, ``three`` and ``four`` from the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 27
    :emphasize-lines: 8

    # def function_03():
    # def function_03(one, two, three, four):
    # def function_03(one, two, three, four, first):
    def function_03(
            # one, two, three, four,
            # first, second,
            # first, second, third,
            first, second, third, fourth
        ):
        return None


    # def function_04():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_04`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_04`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 73
    :emphasize-lines: 7-8

        src.type_error.function_03(
            first=None,
            second=False,
            third=True,
            fourth=4,
        )
        # function_04(argument='value')
        src.type_error.function_04(argument='value')
        function_05(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_04() got
               an unexpected keyword argument 'argument'

* I change ``one`` to ``argument`` in the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_04`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 39
    :emphasize-lines: 2-3

    # def function_04():
    # def function_04(one):
    def function_04(argument):
        return None


    # def function_05():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_05`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_05`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 80
    :emphasize-lines: 2-3

        src.type_error.function_04(argument='value')
        # function_05(
        src.type_error.function_05(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_05() got
               an unexpected keyword argument 'argument_0'

* I change ``one`` to ``argument_0`` in the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_05`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 45
    :emphasize-lines: 2-3

    # def function_05():
    # def function_05(one, two):
    def function_05(argument_0, two):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_05() got
                an unexpected keyword argument 'argument_1'.
                Did you mean 'argument_0'?

* I change ``two`` to ``argument_1`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 45
    :emphasize-lines: 3-4

    # def function_05():
    # def function_05(one, two):
    # def function_05(argument_0, two):
    def function_05(argument_0, argument_1):
        return None


    # def function_06():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_06`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_06`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 82
    :emphasize-lines: 5-6

        src.type_error.function_05(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
        )
        # function_06(
        src.type_error.function_06(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
            argument_2=[0, 1, 2, 'n'],
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_06() got
               an unexpected keyword argument 'argument_0'

* I change ``one`` to ``argument_0`` in the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_06`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 52
    :emphasize-lines: 2-3

    # def function_06():
    # def function_06(one, two, three):
    def function_06(argument_0, two, three):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_06() got
                an unexpected keyword argument 'argument_1'.
                Did you mean 'argument_0'?

* I change ``two`` to ``argument_1`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 52
    :emphasize-lines: 3-4

    # def function_06():
    # def function_06(one, two, three):
    # def function_06(argument_0, two, three):
    def function_06(argument_0, argument_1, three):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_06() got
                an unexpected keyword argument 'argument_2'.
                Did you mean 'argument_0'?

* I change ``three`` to ``argument_2`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 52
    :emphasize-lines: 4-5

    # def function_06():
    # def function_06(one, two, three):
    # def function_06(argument_0, two, three):
    # def function_06(argument_0, argument_1, three):
    def function_06(argument_0, argument_1, argument_2):
        return None


    # def function_07():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_07`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_07`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 87
    :emphasize-lines: 6-7

        src.type_error.function_06(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
            argument_2=[0, 1, 2, 'n'],
        )
        # function_07(
        src.type_error.function_07(
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
            argument_2={0, 1, 2, 'n'},
            argument_n={'key': 'value'},
        )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_07() got
               an unexpected keyword argument 'argument_0'

  because there is a :ref:`call<how to call a function with input>` that uses a :ref:`name<test_keyword_arguments>` (``argument_0``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I change ``one`` to ``argument_0`` in the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_07`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 60
    :emphasize-lines: 2-3

    # def function_07():
    # def function_07(one, two, three, four):
    def function_07(argument_0, two, three, four):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_07() got
                an unexpected keyword argument 'argument_1'.
                Did you mean 'argument_0'?

  because ...

* I change ``two`` to ``argument_1`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 60
    :emphasize-lines: 3-6

    # def function_07():
    # def function_07(one, two, three, four):
    # def function_07(argument_0, two, three, four):
    def function_07(
            argument_0, argument_1, three, four,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_07() got
                an unexpected keyword argument 'argument_2'.
                Did you mean 'argument_0'?

  because there is a :ref:`call<how to call a function with input>` that uses a :ref:`name<test_keyword_arguments>` (``argument_2``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I change ``three`` to ``argument_2`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 60
    :emphasize-lines: 5-7

    # def function_07():
    # def function_07(one, two, three, four):
    # def function_07(argument_0, two, three, four):
    def function_07(
            # argument_0, argument_1, three, four
            argument_0, argument_1,
            argument_2, four,
        ):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

     TypeError: function_07() got
                an unexpected keyword argument 'argument_n'.
                Did you mean 'argument_0'?

* I change ``four`` to ``argument_n`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 60
    :emphasize-lines: 7-8

    # def function_07():
    # def function_07(one, two, three, four):
    # def function_07(argument_0, two, three, four):
    def function_07(
            # argument_0, argument_1, three, four
            argument_0, argument_1,
            # argument_2, four
            argument_2, argument_n
        ):
        return None


    # def function_08():

  the test passes.

* I change the :ref:`call<how to call a function with input>` to ``function_08`` in :ref:`test_type_error_w_keyword_arguments` to be a :ref:`call<how to call a function with input>` to ``function_08`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 93
    :emphasize-lines: 7-8

        src.type_error.function_07(
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
            argument_2={0, 1, 2, 'n'},
            argument_n={'key': 'value'},
        )
        # function_08(
        src.type_error.function_08(
            argument='positional',
            name='keyword',
        )


    def test_type_error_w_args_and_kwargs():

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_08() got
               an unexpected keyword argument 'argument'

  because there is a :ref:`call<how to call a function with input>` that uses a :ref:`name<test_keyword_arguments>` (``argument``) that is not in the parentheses of its :ref:`definition<how to make a function that takes input>`.

* I change ``one`` to ``argument`` in the parentheses of the :ref:`definition<how to make a function that takes input>` of ``function_08`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 72
    :emphasize-lines: 2-3

    # def function_08():
    # def function_08(one, two):
    def function_08(argument, two):
        return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

     TypeError: function_08() got
                an unexpected keyword argument 'name'

* I change ``two`` to ``name`` in the parentheses

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 72
    :emphasize-lines: 3-4

    # def function_08():
    # def function_08(one, two):
    # def function_08(argument, two):
    def function_08(argument, name):
        return None

  the test passes.

* I remove the commented lines from :ref:`test_type_error_w_keyword_arguments` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 58

    def test_type_error_w_keyword_arguments():
        src.type_error.function_00(the_input=0)
        src.type_error.function_01(
            first='first',
            second={'key': 'value'},
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 64

        src.type_error.function_02(
            third=(0, 1, 2, 'n'),
            second=[0, 1, 2, 'n'],
            first={0, 1, 2, 'n'}
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 69

        src.type_error.function_03(
            first=None,
            second=False,
            third=True,
            fourth=4,
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 75

        src.type_error.function_04(argument='value')
        src.type_error.function_05(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n')
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 80

        src.type_error.function_06(
            argument_0='value_1',
            argument_1=(0, 1, 2, 'n'),
            argument_2=[0, 1, 2, 'n'],
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 85

        src.type_error.function_07(
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
            argument_2={0, 1, 2, 'n'},
            argument_n={'key': 'value'},
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 91

        src.type_error.function_08(
            argument='positional',
            name='keyword',
        )


    def test_type_error_w_args_and_kwargs():

----

* I change the :ref:`call<how to call a function with input>` to ``function_00`` in :ref:`test_type_error_w_args_and_kwargs` to be a :ref:`call<how to call a function with input>` to ``function_00`` of ``src/type_error/__init__.py``, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 97
    :emphasize-lines: 2-3

    def test_type_error_w_args_and_kwargs():
        # function_00('argument')
        src.type_error.function_00('argument')

  the test is still green.

* I change the :ref:`call<how to call a function with input>` to ``function_01`` to ``src.type_error.function_01``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 97
    :emphasize-lines: 4-5

    def test_type_error_w_args_and_kwargs():
        # function_00('argument')
        src.type_error.function_00('argument')
        # function_01(1, 0)
        src.type_error.function_01(1, 0)

  still green.

* I change the :ref:`call<how to call a function with input>` to ``function_02`` to ``src.type_error.function_02``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 101
    :emphasize-lines: 2-3

        src.type_error.function_01(1, 0)
        # function_02(
        src.type_error.function_02(
            third=True, second=False,
            first=None,
        )

  green.

* I change the :ref:`call<how to call a function with input>` to ``function_03`` to ``src.type_error.function_03``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 103
    :emphasize-lines: 5-6

        src.type_error.function_02(
            third=True, second=False,
            first=None,
        )
        # function_03(
        src.type_error.function_03(
            second=[0, 1, 2, 'n'],
            first=(0, 1, 2, 'n'),
            third={0, 1, 2, 'n'},
            fourth={'key': 'value'},
        )

  still green.

* I change the :ref:`call<how to call a function with input>` to ``function_04`` to ``src.type_error.function_04``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 108
    :emphasize-lines: 7-8

        src.type_error.function_03(
            second=[0, 1, 2, 'n'],
            first=(0, 1, 2, 'n'),
            third={0, 1, 2, 'n'},
            fourth={'key': 'value'},
        )
        # function_04(argument='value_2')
        src.type_error.function_04(argument='value_2')

  the test is still green.

* I change the :ref:`call<how to call a function with input>` to ``function_05`` to ``src.type_error.function_05``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 115
    :emphasize-lines: 2-5

        src.type_error.function_04(argument='value_2')
        # function_05((0, 1, 2, 'n'), [0, 1, 2, 'n'])
        src.type_error.function_05(
            (0, 1, 2, 'n'), [0, 1, 2, 'n'],
        )

  still green.

* I change the :ref:`call<how to call a function with input>` to ``function_06`` to ``src.type_error.function_06``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 117
    :emphasize-lines: 4-5

        src.type_error.function_05(
            (0, 1, 2, 'n'), [0, 1, 2, 'n'],
        )
        # function_06(
        src.type_error.function_06(
            argument_2=(0, 1, 2, 'n'),
            argument_0=[0, 1, 2, 'n'],
            argument_1={0, 1, 2, 'n'},
        )

  green.

* I change the :ref:`call<how to call a function with input>` to ``function_07`` to ``src.type_error.function_07``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 121
    :emphasize-lines: 6-7

        src.type_error.function_06(
            argument_2=(0, 1, 2, 'n'),
            argument_0=[0, 1, 2, 'n'],
            argument_1={0, 1, 2, 'n'},
        )
        # function_07(
        src.type_error.function_07(
            argument_n={'key': 'value'},
            argument_2={0, 1, 2, 'n'},
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
        )

  still green.

* I change the :ref:`call<how to call a function with input>` to ``function_08`` to ``src.type_error.function_08``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 127
    :emphasize-lines: 7-8

        src.type_error.function_07(
            argument_n={'key': 'value'},
            argument_2={0, 1, 2, 'n'},
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
        )
        # function_08(
        src.type_error.function_08(
            'positional',
            argument='keyword',
        )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: function_08() got
               multiple values for argument 'argument'

* I change the order of the arguments in the :ref:`definition<how to make a function that takes input>` of ``function_08`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 72

    # def function_08():
    # def function_08(one, two):
    # def function_08(argument, two):
    # def function_08(argument, name):
    def function_08(name, argument):
        return None

  the test passes.

* I remove the commented lines from ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:

    def function_00(the_input):
        return None


    def function_01(first, second):
        return None


    def function_02(
            third, second, first,
        ):
        return None

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 15

    def function_03(
            first, second, third, fourth
        ):
        return None


    def function_04(argument):
        return None


    def function_05(argument_0, argument_1):
        return None

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 29

    def function_06(argument_0, argument_1, argument_2):
        return None


    def function_07(
            argument_0, argument_1,
            argument_2, argument_n,
        ):
        return None


    def function_08(name, argument):
        return None

* I remove the commented lines from :ref:`test_type_error_w_args_and_kwargs` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 97

    def test_type_error_w_args_and_kwargs():
        src.type_error.function_00('argument')
        src.type_error.function_01(1, 0)
        src.type_error.function_02(
            third=True, second=False,
            first=None,
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 104

        src.type_error.function_03(
            second=[0, 1, 2, 'n'],
            first=(0, 1, 2, 'n'),
            third={0, 1, 2, 'n'},
            fourth={'key': 'value'},
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 110

        src.type_error.function_04(argument='value_2')
        src.type_error.function_05(
            (0, 1, 2, 'n'), [0, 1, 2, 'n']
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 114

        src.type_error.function_06(
            argument_2=(0, 1, 2, 'n'),
            argument_0=[0, 1, 2, 'n'],
            argument_1={0, 1, 2, 'n'},
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 119

        src.type_error.function_07(
            argument_n={'key': 'value'},
            argument_2={0, 1, 2, 'n'},
            argument_0=(0, 1, 2, 'n'),
            argument_1=[0, 1, 2, 'n'],
        )

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 125

        src.type_error.function_08(
            'positional',
            argument='keyword',
        )


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

* I remove ``function_00`` to ``function_08`` from ``tests/test_type_error.py`` because they are no longer :ref:`called<how to call a function with input>`

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :linenos:

    import src.type_error


    def test_type_error_w_positional_arguments():

  all the tests are passing because ``function_00`` to ``function_08`` are now :ref:`attributes<what is an object attribute?>` of ``src/type_error/__init__.py`` and I can :ref:`call<how to call a function with input>` them from outside the file_ with ``src.type_error.function_name()``

  .. code-block:: shell

    src.type_error.function_name()
    src/
    └── type_error/
        └── __init__.py
            └── def function_name(): return None

  where ``function_name`` is the name of the :ref:`function<what is a function?>`.

* I open a terminal_ then `change directory`_ to the :ref:`type_error folder<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd type_error

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'move functions to src'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_type_error.py`` and ``src/type_error/__init__.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``type_error``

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

:ref:`I can write solutions in a different module from the tests<separate and equal>`.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<separate and equal TypeError: tests and solutions>`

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

:ref:`AttributeError<what causes AttributeError?>` happened when separating the solutions from the tests, :ref:`Would you like to test AttributeError?<what causes AttributeError?>`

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