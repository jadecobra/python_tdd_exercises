.. meta::
  :description:
    AttributeError with objects in the attribute_error project (uv run pytest-watcher, src/attribute_error/__init__.py). Continues test_attribute_error.py after variables and functions. test_attribute_error_w_object_attributes turns a function stub into class AnObject(object) with attribute_00–attribute_09 chained from function_09(); mix AnObject.attr (type object has no attribute) and AnObject().attr ('AnObject' object has no attribute). Representative errors: module 'src.attribute_error' has no attribute 'AnObject', 'function' object has no attribute 'attribute_00', SyntaxError 'return' outside function, then class vs instance AttributeError (Did you mean: 'attribute_00' on some Pythons). test_attribute_error_w_object_methods: method_00 = attribute_09 then def; NameError name 'attribute_09'/'self' is not defined; TypeError AnObject.method_00() missing 1 required positional argument: 'self' until AnObject().method_00(); methods 01–09 on the instance. Review: a variable in an object, a function in an object (method), and a class in a module are attributes. Prepares for catching AttributeError. Jacob Itegboje Pumping Python TDD.
  :keywords:
    Jacob Itegboje, Pumping Python, AttributeError with objects, python AttributeError object attribute, type object 'AnObject' has no attribute, 'AnObject' object has no attribute, Did you mean attribute_00, SyntaxError return outside function, NameError name 'self' is not defined, TypeError missing 1 required positional argument self, AnObject.attribute_00, AnObject().method_00, src.attribute_error.AnObject, class in module is attribute, method is attribute of class, test_attribute_error_w_object_attributes, test_attribute_error_w_object_methods, uv run pytest-watcher, remove the commented lines, red green refactor class, src/attribute_error/__init__.py, Pumping Python exceptions AttributeError objects

.. include:: ../../links.rst

#################################################################################
AttributeError with objects
#################################################################################

----

:ref:`test_attribute_error_w_variables` and :ref:`test_attribute_error_w_functions` show that :ref:`variables<what is a variable?>` and :ref:`functions<what is a function?>` in a :ref:`module<what is a module?>` are :ref:`attributes<what is an object attribute?>` of the :ref:`module<what is a module?>`.

Is an :ref:`object<what is an object?>` in a :ref:`module<what is a module?>` also an :ref:`attribute<what is an object attribute?>` of the :ref:`module<what is a module?>`?

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/attribute_error/tests/test_attribute_error_w_objects.py
  :caption: attribute_error/tests/test_attribute_error.py
  :language: python
  :lineno-start: 30
  :lines: 30-40

.. literalinclude:: ../../code/attribute_error/tests/test_attribute_error_w_objects.py
  :caption: attribute_error/tests/test_attribute_error.py
  :language: python
  :lineno-start: 43
  :lines: 43-

----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I `change directory`_ to the :ref:`attribute_error<what causes AttributeError?>` folder_ in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd attribute_error

* I open ``test_attribute_error.py`` from the ``tests`` folder_

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

----

*********************************************************************************
test_attribute_error_w_object_attributes
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running

* I add a test for :ref:`object attributes<what is an object attribute?>` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 17
    :emphasize-lines: 14-15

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


    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.attribute_error'
                    has no attribute 'AnObject'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I open ``__init__.py`` from the ``attribute_error`` folder_ in the ``src`` folder_

* I add a :ref:`function<what is a function?>` to ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 22
    :emphasize-lines: 4

    def function_09(): return function_08()


    def AnObject(): return function_09()

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'function' object
                    has no attribute 'attribute_00'

* I add a :ref:`variable<what is a variable?>` for ``attribute_00`` to the :ref:`function <what is a function?>`

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 1-2, 4-5

    # def AnObject(): return function_09()
    def AnObject():

        attribute_00 = function_09()
        return function_09()

  the terminal_ still shows the same :ref:`Exception<how to test that an Exception is raised>` because I cannot get to a :ref:`variable<what is a variable?>` inside a :ref:`function<what is a function?>` from outside the :ref:`function<what is a function?>`. The :ref:`variable<what is a variable?>` is only used inside the :ref:`function<what is a function?>` when it runs.

* I change ``AnObject`` from a :ref:`function<what is a function?>` to an :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 2-3

    # def AnObject(): return function_09()
    # def AnObject():
    class AnObject(object):

        attribute_00 = function_09()
        return function_09()

  the terminal_ is my friend, and shows SyntaxError_

  .. code-block:: python
    :caption: terminal

    E    return function_09()
    E    ^^^^^^^^^^^^^^^^^^^^
    E  SyntaxError: 'return' outside function

  because I cannot use a :ref:`return statement<the return statement>` outside a :ref:`function<what is a function?>`.

* I add SyntaxError_ to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 34
    :emphasize-lines: 6
    :emphasize-text: SyntaxError

    # Exceptions seen
    # AssertionError
    # AttributeError
    # NameError
    # TypeError
    # SyntaxError

* I comment out :ref:`the return statement` from ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 6

    # def AnObject(): return function_09()
    # def AnObject():
    class AnObject(object):

        attribute_00 = function_09()
        # return function_09()

  - the test passes because ``attribute_00`` is now an :ref:`attribute/property<what is an object attribute?>` of the ``AnObject`` :ref:`object<what is an object?>`
  - ``AnObject`` is an :ref:`attribute<what is an object attribute?>` of the ``attribute_error`` :ref:`module<what is a module?>` in the ``src`` folder_
  - I can use ``attribute_00`` from outside the file_ with ``src.attribute_error.AnObject.attribute_00`` or ``src.attribute_error.AnObject().attribute_00``

    .. code-block:: shell

      src.attribute_error.AnObject.attribute_00
      src.attribute_error.AnObject().attribute_00
      └── src/
          └── attribute_error/
              └── __init__.py
                  └── class AnObject(object):
                      └── attribute_00 = function_09()

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 22

    def function_09(): return function_08()


    class AnObject(object):

        attribute_00 = function_09()

* I add a line for ``src.attribute_error.AnObject().attribute_01`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 3

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'attribute_01'.
                    Did you mean: 'attribute_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``attribute_01`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 4

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00

  - the test passes because in this case it does not matter if I use the :ref:`object<what is an object?>` (``AnObject``) or an :ref:`instance of the object<how to test if something is an instance>` (``AnObject()``).
  - ``attribute_01`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_01`` or ``src.attribute_error.AnObject().attribute_01``

    .. code-block:: shell

      src.attribute_error.AnObject.attribute_01
      src.attribute_error.AnObject().attribute_01
      └── src/
          └── attribute_error/
              └── __init__.py
                  └── class AnObject(object):
                      └── attribute_01 = attribute_00

* I add a line for ``src.attribute_error.AnObject.attribute_02`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 4

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'attribute_02'.
                    Did you mean: 'attribute_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``attribute_02`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 5

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01

  the test passes because ``attribute_02`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_02`` or ``src.attribute_error.AnObject().attribute_02``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_02
    src.attribute_error.AnObject().attribute_02
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_02 = attribute_01

* I add a line for ``src.attribute_error.AnObject().attribute_03`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 5

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'attribute_03'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_03`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 6

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02

  the test passes because ``attribute_03`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_03`` or ``src.attribute_error.AnObject().attribute_03``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_03
    src.attribute_error.AnObject().attribute_03
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_03 = attribute_02

* I add a line for ``src.attribute_error.AnObject.attribute_04`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 6

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'attribute_04'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_04`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 7

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03

  the test passes because ``attribute_04`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_04`` or ``src.attribute_error.AnObject().attribute_04``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_04
    src.attribute_error.AnObject().attribute_04
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_04 = attribute_03


* I add a line for ``src.attribute_error.AnObject().attribute_05`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 7

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04
        src.attribute_error.AnObject().attribute_05


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'attribute_05'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_05`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 8

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04

  the test passes because ``attribute_05`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_05`` or ``src.attribute_error.AnObject().attribute_05``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_05
    src.attribute_error.AnObject().attribute_05
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_05 = attribute_04

* I add a line for ``src.attribute_error.AnObject().attribute_06`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 8

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04
        src.attribute_error.AnObject().attribute_05
        src.attribute_error.AnObject().attribute_06


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'attribute_06'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_06`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 9

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05

  the test passes because ``attribute_06`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_06`` or ``src.attribute_error.AnObject().attribute_06``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_06
    src.attribute_error.AnObject().attribute_06
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_06 = attribute_05

* I add a line for ``src.attribute_error.AnObject.attribute_07`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 9

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04
        src.attribute_error.AnObject().attribute_05
        src.attribute_error.AnObject().attribute_06
        src.attribute_error.AnObject.attribute_07


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'attribute_07'.
                    Did you mean: 'attribute_00'?

  .. note:: Your error message may be different because of your Python version.

* I add ``attribute_07`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 10

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06

  the test passes because ``attribute_07`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_07`` or ``src.attribute_error.AnObject().attribute_07``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_07
    src.attribute_error.AnObject().attribute_07
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_07 = attribute_06

* I add a line for ``src.attribute_error.AnObject.attribute_08`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 10

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04
        src.attribute_error.AnObject().attribute_05
        src.attribute_error.AnObject().attribute_06
        src.attribute_error.AnObject.attribute_07
        src.attribute_error.AnObject.attribute_08


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'attribute_08'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_08`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 11

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06
        attribute_08 = attribute_07

  the test passes because ``attribute_08`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_08`` or ``src.attribute_error.AnObject().attribute_08``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_08
    src.attribute_error.AnObject().attribute_08
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_08 = attribute_07

* I add a line for ``src.attribute_error.AnObject().attribute_09`` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 30
    :emphasize-lines: 11

    def test_attribute_error_w_object_attributes():
        src.attribute_error.AnObject.attribute_00
        src.attribute_error.AnObject().attribute_01
        src.attribute_error.AnObject.attribute_02
        src.attribute_error.AnObject().attribute_03
        src.attribute_error.AnObject.attribute_04
        src.attribute_error.AnObject().attribute_05
        src.attribute_error.AnObject().attribute_06
        src.attribute_error.AnObject.attribute_07
        src.attribute_error.AnObject.attribute_08
        src.attribute_error.AnObject().attribute_09


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'attribute_09'.
                    Did you mean: 'attribute_00'?

* I add ``attribute_09`` to the :ref:`object definition<how to make an object>` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 12

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06
        attribute_08 = attribute_07
        attribute_09 = attribute_08

  the test passes because ``attribute_09`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can use it from outside the file_ with ``src.attribute_error.AnObject.attribute_09`` or ``src.attribute_error.AnObject().attribute_09``

  .. code-block:: shell

    src.attribute_error.AnObject.attribute_09
    src.attribute_error.AnObject().attribute_09
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── attribute_09 = attribute_08

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_attribute_error_w_object_attributes'

* :ref:`A variable in an object is an attribute of the class<what is an object attribute?>`
* :ref:`An object in a module is an attribute of the module<what is an object attribute?>`
* :ref:`A function in a module is an attribute of the module<test_attribute_error_w_functions>`
* :ref:`A variable in a module is an attribute of the module<test_attribute_error_w_variables>`

----

*********************************************************************************
test_attribute_error_w_object_methods
*********************************************************************************

The tests show that :ref:`variables<what is a variable?>`, :ref:`functions<what is a function?>` and :ref:`objects<what is an object?>` in a :ref:`module<what is a module?>` are :ref:`attributes of the module<what is an object attribute?>`, and :ref:`variables<what is a variable?>` in an :ref:`object<what is an object?>` are :ref:`attributes of the class<what is an object attribute?>`.

:ref:`Methods of a class<what is a method?>` are also :ref:`attributes of the class<what is an object attribute?>`.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I add a test for :ref:`methods<what is a method?>` to ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 40
    :emphasize-lines: 4-5

        src.attribute_error.AnObject().attribute_09


    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject.method_00()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'method_00'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add the name to ``AnObject`` and point it to ``attribute_09``, in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25
    :emphasize-lines: 14

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06
        attribute_08 = attribute_07
        attribute_09 = attribute_08

        method_00 = attribute_09

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because ``method_00`` is ``attribute_09``, ``attribute_09`` is :ref:`None<what is None?>`, and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I use the def_ keyword to change it from a :ref:`variable (attribute)<what is a variable?>` to a :ref:`method<what is a method?>`

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 36
    :emphasize-lines: 3-4

        attribute_09 = attribute_08

        # method_00 = attribute_09
        def method_00(): return attribute_09

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'attribute_09' is not defined

  because there is nothing inside ``method_00`` named ``attribute_09`` and it cannot get to ``attribute_09`` of ``AnObject``, yet.

* I add ``self.`` before the name to reference the :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 2-3

        # method_00 = attribute_09
        # def method_00(): return attribute_09
        def method_00(): return self.attribute_09

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses of ``method_00``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 3-4

        # method_00 = attribute_09
        # def method_00(): return attribute_09
        # def method_00(): return self.attribute_09
        def method_00(self): return self.attribute_09

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_00() missing
               1 required positional argument: 'self'

  because I :ref:`called the method<how to call a function>` with the :ref:`object<what is an object?>` not an :ref:`instance of the object<how to test if something is an instance>`.

* I use an :ref:`instance of the object<how to test if something is an instance>` to :ref:`call the method<how to call a function>` in ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 2-3

    def test_attribute_error_w_object_methods():
        # src.attribute_error.AnObject.method_00()
        src.attribute_error.AnObject().method_00()


    # Exceptions seen

  - the test passes because ``method_00`` is now an :ref:`attribute/property<what is an object attribute?>` of the ``AnObject`` :ref:`object<what is an object?>`
  - ``AnObject`` is an :ref:`attribute<what is an object attribute?>` of the ``attribute_error`` :ref:`module<what is a module?>` in the ``src`` folder_
  - I can :ref:`call<how to call a function>` ``method_00`` from outside the file_ with ``src.attribute_error.AnObject().method_00()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_00
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_00(self):
                        └── return self.attribute_09

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06
        attribute_08 = attribute_07
        attribute_09 = attribute_08

        def method_00(self): return self.attribute_09

* I remove the commented line from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()


    # Exceptions seen

* You know the "drill", I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_01``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 3

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_01'.
                    Did you mean: 'method_00'?

* I add the :ref:`method<what is a method?>` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 2

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()

  the test passes because ``method_01`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.AnObject().method_01()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_01
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_01(self):
                        └── return self.method_00()

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_02`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 4

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_02'.
                    Did you mean: 'method_00'?

* I add the :ref:`method<what is a method?>` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 3

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()

  the test passes because ``method_02`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.AnObject().method_02()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_02
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_02(self):
                        └── return self.method_01()

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_03`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 5

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_03'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_03`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 4

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()

  the test passes because ``method_03`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.AnObject().method_03()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_03
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_03(self):
                        └── return self.method_02()

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_04`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 6

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_04'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_04`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 5

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()

  the test passes because ``method_04`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.AnObject().method_04()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_04
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_04(self):
                        └── return self.method_03()

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_05`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 7

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()
        src.attribute_error.AnObject().method_05()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_05'.
                    Did you mean: 'method_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`method definition<how to make a function>` for ``method_05`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 6

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()
        def method_05(self): return self.method_04()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_06`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 8

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()
        src.attribute_error.AnObject().method_05()
        src.attribute_error.AnObject().method_06()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_06'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_06`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 7

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()
        def method_05(self): return self.method_04()
        def method_06(self): return self.method_05()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_07`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 9

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()
        src.attribute_error.AnObject().method_05()
        src.attribute_error.AnObject().method_06()
        src.attribute_error.AnObject().method_07()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_07'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_07`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 8

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()
        def method_05(self): return self.method_04()
        def method_06(self): return self.method_05()
        def method_07(self): return self.method_06()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_08`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 10

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()
        src.attribute_error.AnObject().method_05()
        src.attribute_error.AnObject().method_06()
        src.attribute_error.AnObject().method_07()
        src.attribute_error.AnObject().method_08()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_08'.
                    Did you mean: 'method_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`method definition<how to make a function>` for ``method_08`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 9

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()
        def method_05(self): return self.method_04()
        def method_06(self): return self.method_05()
        def method_07(self): return self.method_06()
        def method_08(self): return self.method_07()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.attribute_error.AnObject().method_09`` from ``tests/test_attribute_error.py``

  .. code-block:: python
    :caption: attribute_error/tests/test_attribute_error.py
    :lineno-start: 43
    :emphasize-lines: 11

    def test_attribute_error_w_object_methods():
        src.attribute_error.AnObject().method_00()
        src.attribute_error.AnObject().method_01()
        src.attribute_error.AnObject().method_02()
        src.attribute_error.AnObject().method_03()
        src.attribute_error.AnObject().method_04()
        src.attribute_error.AnObject().method_05()
        src.attribute_error.AnObject().method_06()
        src.attribute_error.AnObject().method_07()
        src.attribute_error.AnObject().method_08()
        src.attribute_error.AnObject().method_09()


    # Exceptions seen
    # AssertionError
    # AttributeError
    # NameError
    # TypeError
    # SyntaxError

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_09'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_09`` to the :ref:`definition<how to make an object>` of ``AnObject`` in ``src/attribute_error/__init__.py``

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 25

    class AnObject(object):

        attribute_00 = function_09()
        attribute_01 = attribute_00
        attribute_02 = attribute_01
        attribute_03 = attribute_02
        attribute_04 = attribute_03
        attribute_05 = attribute_04
        attribute_06 = attribute_05
        attribute_07 = attribute_06
        attribute_08 = attribute_07
        attribute_09 = attribute_08

  .. code-block:: python
    :caption: attribute_error/src/attribute_error/__init__.py
    :lineno-start: 38
    :emphasize-lines: 10

        def method_00(self): return self.attribute_09
        def method_01(self): return self.method_00()
        def method_02(self): return self.method_01()
        def method_03(self): return self.method_02()
        def method_04(self): return self.method_03()
        def method_05(self): return self.method_04()
        def method_06(self): return self.method_05()
        def method_07(self): return self.method_06()
        def method_08(self): return self.method_07()
        def method_09(self): return self.method_08()

  the test passes because ``method_09`` is now an :ref:`attribute<what is an object attribute?>` of ``AnObject`` in ``src/attribute_error/__init__.py``, and I can :ref:`call it<how to call a function>` from outside the file_ with ``src.attribute_error.AnObject().method_09()``

  .. code-block:: shell

    src.attribute_error.AnObject().method_09
    └── src/
        └── attribute_error/
            └── __init__.py
                └── class AnObject(object):
                    └── def method_09(self):
                        └── return self.method_08()

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_attribute_error_w_object_methods'

:ref:`A function in an object is an attribute of the class and is called a method<test_attribute_error_w_object_methods>`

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

All the tests I have run for :ref:`AttributeError<what causes AttributeError?>` show that

* :ref:`A variable in an object is an attribute of the class<what is an object attribute?>`
* :ref:`A function in an object is an attribute of the class<test_attribute_error_w_object_methods>`
* :ref:`An object in a module is an attribute of the module<what is an object attribute?>`
* :ref:`A function in a module is an attribute of the module<test_attribute_error_w_functions>`
* :ref:`A variable in a module is an attribute of the module<test_attribute_error_w_variables>`

I still have the problem that the tests all show the correct way to use :ref:`attributes<what is an object attribute?>` I made in ``src/attribute_error/__init__.py``. If someone reads the file_ or runs it, there is no way for them to know how the code relates to :ref:`AttributeError<what causes AttributeError?>` unless they go through the process with me, :ref:`there has to be a better way<test_catching_attribute_error>`.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<AttributeError with objects: tests and solutions>`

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

:ref:`Would you like to test TypeError with objects?<TypeError with objects>`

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
