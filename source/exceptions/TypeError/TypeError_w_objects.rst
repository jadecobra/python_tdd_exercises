.. meta::
  :description: TypeError with objects: call methods on the class vs an instance in the type_error project (uv run pytest-watcher, src/type_error/__init__.py). test_type_error_w_object_methods builds AnObject method_00–method_09; match AnObject.method_N() vs AnObject().method_N() to the definition; instance methods take self; @staticmethod when the method needs no class state. Representative errors: AttributeError "module 'src.type_error' has no attribute 'AnObject'", "type object 'AnObject' has no attribute 'method_00'", NameError name 'method_00'/'self' not defined, TypeError "'NoneType' object is not callable", "AnObject.method_01() takes 0 positional arguments but 1 was given", "AnObject.method_02() missing 1 required positional argument: 'self'". test_type_error_w_the_uncallables shows None, bool, int, float, str, tuple, list, set, dict are not callable ("'X' object is not callable") then turns each name into a function. Red-green-refactor; remove the commented lines from tests and src. Review: self on instance call, staticmethod, objects that are not callable. Jacob Itegboje Pumping Python TDD.
  :keywords: Jacob Itegboje, Pumping Python, TypeError with objects, python TypeError methods, AnObject.method_00, AnObject().method_01, staticmethod decorator, takes 0 positional arguments but 1 was given, missing 1 required positional argument: 'self', type object 'AnObject' has no attribute, module 'src.type_error' has no attribute 'AnObject', test_type_error_w_object_methods, test_type_error_w_the_uncallables, NoneType object is not callable, bool object is not callable, int object is not callable, dict object is not callable, uv run pytest-watcher, TDD object methods, self first argument, class vs instance method call, red green refactor, remove the commented lines, src/type_error/__init__.py, src.type_error, what causes TypeError

.. include:: ../../links.rst

.. _TypeError: https://docs.python.org/3/library/exceptions.html?highlight=exceptions#TypeError

#################################################################################
TypeError with objects
#################################################################################

----

Since :ref:`methods<what is a method?>` are :ref:`functions<what is a function?>` in an :ref:`object<what is an object?>` I can assume that they have the same behavior as what I tested in the :ref:`functions project<what is a function?>`.

----

*********************************************************************************
preview
*********************************************************************************

I add these tests to ``test_type_error.py`` by the end of the chapter

.. literalinclude:: ../../code/type_error/tests/test_type_error_w_objects.py
  :caption: type_error/tests/test_type_error.py
  :language: python
  :lineno-start: 89
  :lines: 89-99

.. literalinclude:: ../../code/type_error/tests/test_type_error_w_objects.py
  :caption: type_error/tests/test_type_error.py
  :language: python
  :lineno-start: 102
  :lines: 102-

*********************************************************************************
questions about TypeError with objects
*********************************************************************************

* :ref:`How do methods behave when I call them with an object or an instance<test_type_error_w_object_methods>`?
* :ref:`Is every object callable<test_type_error_w_the_uncallables>`?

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

* I open ``test_type_error.py`` from the ``tests`` folder_

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

----

*********************************************************************************
test_type_error_w_object_methods
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a test with a :ref:`call<how to call a function with input>` to ``AnObject.method_00`` from ``tests/test_type_error.py``

.. code-block:: python
  :caption: type_error/tests/test_type_error.py
  :lineno-start: 83
  :emphasize-lines: 7-8

      src.type_error.function_08(
          'positional',
          argument='keyword',
      )


  def test_type_error_w_object_methods():
      src.type_error.AnObject.method_00()


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

.. code-block:: python
  :caption: terminal

  AttributeError: module 'src.type_error'
                  has no attribute 'AnObject'

because ``AnObject`` is not defined in ``src/type_error/__init__.py``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I open ``__init__.py`` from the ``type_error`` folder_ in the ``src`` folder_

* I add an :ref:`object definition<how to make an object>` for ``AnObject`` to ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 40
    :emphasize-lines: 5, 7

    def function_08(name, argument):
        return None


    class AnObject(object):

        pass

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: type object 'AnObject' has no attribute 'method_00'

  because there is nothing named ``method_00`` in ``AnObject``.

* I add the name to the :ref:`object definition<how to make an object>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 3-4

    class AnObject(object):

        # pass
        method_00

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'method_00' is not defined

* I define ``method_00`` by pointing it to :ref:`None<what is None?>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 4-5

    class AnObject(object):

        # pass
        # method_00
        method_00 = None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  because ``method_00`` points to :ref:`None<what is None?>` and :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I change ``method_00`` to a :ref:`method<what is a method?>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 5-6

    class AnObject(object):

        # pass
        # method_00
        # method_00 = None
        def method_00(): return None

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented lines from ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44

    class AnObject(object):

        def method_00(): return None

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject().method_01`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 89
    :emphasize-lines: 3

    def test_type_error_w_object_methods():
        src.type_error.AnObject.method_00()
        src.type_error.AnObject().method_01()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_01'.
                    Did you mean: 'method_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`method definition<how to make a function>` for ``method_01`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 4

    class AnObject(object):

        def method_00(): return None
        def method_01(): return None

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_01() takes
               0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add :ref:`@staticmethod<what is the staticmethod decorator?>` to ``method_01``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 5-6

    class AnObject(object):

        def method_00(): return None

        @staticmethod
        def method_01(): return None

  the test passes because I can use the :ref:`staticmethod decorator<what is the staticmethod decorator?>` if I do not want to add ``self`` to the :ref:`method definition<how to make a function>` when it does not use anything that belongs to the :ref:`object<what is an object?>`.

  Both :ref:`methods<what is a method?>` look the same. The difference is in how I :ref:`call<how to call a function>` them ``AnObject.method_00()`` vs ``AnObject().method_01()``.

  - ``AnObject.method_00()`` :ref:`calls<how to call a function>` ``method_00`` of the ``AnObject`` :ref:`object<what is an object?>`.
  - ``AnObject().method_01()`` :ref:`calls<how to call a function>` ``method_01`` of an :ref:`instance<how to test if something is an instance>` of the ``AnObject`` :ref:`object<what is an object?>`.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject().method_02`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 89
    :emphasize-lines: 4

    def test_type_error_w_object_methods():
        src.type_error.AnObject.method_00()
        src.type_error.AnObject().method_01()
        src.type_error.AnObject().method_02()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_02'.
                    Did you mean: 'method_00'?

* I add a :ref:`definition<how to make a function>` for ``method_02`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 8

    class AnObject(object):

        def method_00(): return None

        @staticmethod
        def method_01(): return None

        def method_02(): return self.method_01()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_02() takes
               0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add :ref:`@staticmethod<what is the staticmethod decorator?>` to ``method_02``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 48
    :emphasize-lines: 4

        @staticmethod
        def method_01(): return None

        @staticmethod
        def method_02(): return self.method_01()

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'self' is not defined

* I add ``self`` to the parentheses of ``method_02``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 51
    :emphasize-lines: 2-4

        @staticmethod
        # def method_02(): return self.method_01()
        def method_02(self):
            return self.method_01()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_02() missing
               1 required positional argument: 'self'

* I comment out the :ref:`staticmethod decorator<what is the staticmethod decorator?>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 51
    :emphasize-lines: 1

        # @staticmethod
        # def method_02(): return self.method_01()
        def method_02(self):
            return self.method_01()

  the test passes because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument which allows it to use things that belong to the :ref:`object<what is an object?>`.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject.method_03`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 89
    :emphasize-lines: 5

    def test_type_error_w_object_methods():
        src.type_error.AnObject.method_00()
        src.type_error.AnObject().method_01()
        src.type_error.AnObject().method_02()
        src.type_error.AnObject.method_03()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'method_03'.
                    Did you mean: 'method_00'?

* I add a :ref:`definition<how to make a function>` for ``method_03`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 51
    :emphasize-lines: 6-7

        # @staticmethod
        # def method_02(): return self.method_01()
        def method_02(self):
            return self.method_01()

        def method_03():
            return method_02()

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'method_02' is not defined

  because there is nothing named ``method_02`` inside ``method_03`` or at the :ref:`module<what is a module?>` level of ``src/type_error/__init__.py``.

* I add ``AnObject.`` before ``method_02``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 56
    :emphasize-lines: 2-3

        def method_03():
            # return method_02()
            return AnObject.method_02()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_02() missing
               1 required positional argument: 'self'

  because

  - ``method_02`` takes an :ref:`instance<how to test if something is an instance>` of the :ref:`object<what is an object?>` it belongs to as input.
  - I :ref:`called the method<how to call a function>` with the :ref:`object<what is an object?>` not an :ref:`instance of the object<how to test if something is an instance>`.

* I use an :ref:`instance of the object<how to test if something is an instance>` to :ref:`call the method<how to call a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 56
    :emphasize-lines: 3-4

        def method_03():
            # return method_02()
            # return AnObject.method_02()
            return AnObject().method_02()

  the test passes. This is a silly example because I used ``AnObject()`` inside a :ref:`method<what is a method?>` of ``AnObject``. I could just use ``self``. I would only need this if I was calling a :ref:`method<what is a method?>` of a different :ref:`object<what is an object?>`.

* Here is another silly example. I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject.method_04`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 92
    :emphasize-lines: 3

        src.type_error.AnObject().method_02()
        src.type_error.AnObject.method_03()
        src.type_error.AnObject.method_04()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'method_04'.
                    Did you mean: 'method_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`method definition<how to make a function>` for ``method_04`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 56
    :emphasize-lines: 6-7

        def method_03():
            # return method_02()
            # return AnObject.method_02()
            return AnObject().method_02()

        def method_04():
            return AnObject.method_02()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_02() missing
               1 required positional argument: 'self'

  because

  - ``method_02`` takes an :ref:`instance<how to test if something is an instance>` of the :ref:`object<what is an object?>` it belongs to as input.
  - I :ref:`called the method<how to call a function>` with the :ref:`object<what is an object?>` not an :ref:`instance of the object<how to test if something is an instance>`.

* I pass ``AnObject`` as input in the :ref:`call<how to call a function with input>` to ``method_02``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 61
    :emphasize-lines: 2-3

        def method_04():
            # return AnObject.method_02()
            return AnObject.method_02(AnObject)

  the test passes. I called a :ref:`method<what is a method?>` of ``AnObject`` and passed ``AnObject`` as input. I can use ``self``.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject().method_05`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 93
    :emphasize-lines: 3

        src.type_error.AnObject.method_03()
        src.type_error.AnObject.method_04()
        src.type_error.AnObject().method_05()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_05'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_05`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 61
    :emphasize-lines: 5-6

        def method_04():
            # return AnObject.method_02()
            return AnObject.method_02(AnObject)

        def method_05():
            return method_02()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_05() takes
               0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add ``self`` to the parentheses of ``method_05``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 65
    :emphasize-lines: 1-2

        # def method_05():
        def method_05(self):
            return method_02()

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'method_02' is not defined

  because there is no ``method_02`` at the :ref:`module<what is a module?>` level of ``src/type_error/__init__.py``. It is inside ``AnObject`` in ``src/type_error/__init__.py``, I have to be specific.

* I add ``self.`` before ``method_02``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 65
    :emphasize-lines: 3-4

        # def method_05():
        def method_05(self):
            # return method_02()
            return self.method_02()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject().method_06`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 94
    :emphasize-lines: 3

        src.type_error.AnObject.method_04()
        src.type_error.AnObject().method_05()
        src.type_error.AnObject().method_06()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_06'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_06`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 65
    :emphasize-lines: 6-7

        # def method_05():
        def method_05(self):
            # return method_02()
            return self.method_02()

        def method_06():
            return self.method_01()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_06() takes
               0 positional arguments but 1 was given

  because a :ref:`method<what is a method?>` of an :ref:`instance<how to test if something is an instance>` takes the :ref:`instance of the object<how to test if something is an instance>` (``self``) it belongs to as the first argument.

* I add ``self`` to the parentheses of ``method_06``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 70
    :emphasize-lines: 1-2

        # def method_06():
        def method_06(self):
            return self.method_01()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject.method_07`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 95
    :emphasize-lines: 3

        src.type_error.AnObject().method_05()
        src.type_error.AnObject().method_06()
        src.type_error.AnObject.method_07()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'method_07'.
                    Did you mean: 'method_00'?

  .. note:: Your error message may be different because of your Python version.

* I add a :ref:`method definition<how to make a function>` for ``method_07`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 70
    :emphasize-lines: 5-6

        # def method_06():
        def method_06(self):
            return self.method_01()

        def method_07(self):
            return self.method_00()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_07() missing
               1 required positional argument: 'self'

  because

  - ``method_07`` takes an :ref:`instance<how to test if something is an instance>` of the :ref:`object<what is an object?>` it belongs to as input.
  - I :ref:`called the method<how to call a function>` with the :ref:`object<what is an object?>` not an :ref:`instance of the object<how to test if something is an instance>`.

* I use an :ref:`instance of the object<how to test if something is an instance>` to :ref:`call the method<how to call a function>` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 95
    :emphasize-lines: 3-4

        src.type_error.AnObject().method_05()
        src.type_error.AnObject().method_06()
        # src.type_error.AnObject.method_07()
        src.type_error.AnObject().method_07()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_00() takes
               0 positional arguments but 1 was given

  because

  - ``method_00`` takes no input (the parentheses are empty).
  - I called it with an :ref:`instance of the object<how to test if something is an instance>` (``AnObject()``) which passes the :ref:`instance<how to test if something is an instance>` as input.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to ``method_00`` of ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44
    :emphasize-lines: 3

    class AnObject(object):

        @staticmethod
        def method_00(): return None

  the test passes. I can use the :ref:`staticmethod decorator<what is the staticmethod decorator?>` if I do not want to add ``self`` to the :ref:`method definition<how to make a function>` when it does not use anything that belongs to the :ref:`object<what is an object?>`.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject.method_08()`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 97
    :emphasize-lines: 3

        # src.type_error.AnObject.method_07()
        src.type_error.AnObject().method_07()
        src.type_error.AnObject.method_08()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: type object 'AnObject'
                    has no attribute 'method_08'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_08`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 75
    :emphasize-lines: 4-5

        def method_07(self):
            return self.method_00()

        def method_08(self):
            return self.method_04()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_08() missing
               1 required positional argument: 'self'

  because I called ``method_08`` like a :ref:`staticmethod<what is the staticmethod decorator?>` and it is :ref:`defined<how to make a function>` as an :ref:`instance method<how to make a function>` (It expects ``self`` as input).

* I use an :ref:`instance of the object<how to test if something is an instance>` to :ref:`call the method<how to call a function>` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 97
    :emphasize-lines: 3-4

        # src.type_error.AnObject.method_07()
        src.type_error.AnObject().method_07()
        # src.type_error.AnObject.method_08()
        src.type_error.AnObject().method_08()


    # Exceptions seen

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_04() takes
               0 positional arguments but 1 was given

  because

  - ``method_04`` takes no input (the parentheses are empty).
  - I called it with an :ref:`instance of the object<how to test if something is an instance>` (``AnObject()``) which passes the :ref:`instance<how to test if something is an instance>` as input.

* I add the :ref:`staticmethod decorator<what is the staticmethod decorator?>` to ``method_04`` of ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 57
    :emphasize-lines: 6

        def method_03():
            # return method_02()
            # return AnObject.method_02()
            return AnObject().method_02()

        @staticmethod
        def method_04():
            # return AnObject.method_02()
            return AnObject.method_02(AnObject)

        # def method_05():
        def method_05(self):
            # return method_02()
            return self.method_02()

  the test passes.

* I add a :ref:`call<how to call a function>` to ``src.type_error.AnObject().method_09()`` from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 99
    :emphasize-lines: 3

        # src.type_error.AnObject.method_08()
        src.type_error.AnObject().method_08()
        src.type_error.AnObject().method_09()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'AnObject' object
                    has no attribute 'method_09'.
                    Did you mean: 'method_00'?

* I add a :ref:`method definition<how to make a function>` for ``method_09`` to ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 79
    :emphasize-lines: 4-5

        def method_08(self):
            return self.method_04()

        def method_09(self):
            return self.method_03()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: AnObject.method_03() takes
               0 positional arguments but 1 was given

  because

  - ``method_03`` takes no input (the parentheses are empty).
  - I called it with an :ref:`instance of the object<how to test if something is an instance>` (``AnObject()``) which passes the :ref:`instance<how to test if something is an instance>` as input.

* I add the :ref:`@staticmethod<what is the staticmethod decorator?>` to ``method_03`` of ``AnObject`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 52
    :emphasize-lines: 6

        # @staticmethod
        # def method_02(): return self.method_01()
        def method_02(self):
            return self.method_01()

        @staticmethod
        def method_03():
            # return method_02()
            # return AnObject.method_02()
            return AnObject().method_02()

        @staticmethod
        def method_04():
            # return AnObject.method_02()
            return AnObject.method_02(AnObject)

  the test passes.

* I remove the commented lines from ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 44

    class AnObject(object):

        @staticmethod
        def method_00(): return None

        @staticmethod
        def method_01(): return None

        def method_02(self):
            return self.method_01()

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 55

        @staticmethod
        def method_03():
            return AnObject().method_02()

        @staticmethod
        def method_04():
            return AnObject.method_02(AnObject)

        def method_05(self):
            return self.method_02()

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 66

        def method_06(self):
            return self.method_01()

        def method_07(self):
            return self.method_00()

        def method_08(self):
            return self.method_04()

        def method_09(self):
            return self.method_03()

* I remove the commented lines from ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 89

    def test_type_error_w_object_methods():
        src.type_error.AnObject.method_00()
        src.type_error.AnObject().method_01()
        src.type_error.AnObject().method_02()
        src.type_error.AnObject.method_03()
        src.type_error.AnObject.method_04()
        src.type_error.AnObject().method_05()
        src.type_error.AnObject().method_06()
        src.type_error.AnObject().method_07()
        src.type_error.AnObject().method_08()
        src.type_error.AnObject().method_09()


    # Exceptions seen

* I open a new terminal_ then make sure I am in the ``type_error`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd type_error

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_type_error_w_object_methods'

----

*********************************************************************************
test_type_error_w_the_uncallables
*********************************************************************************

Is every :ref:`object callable<how to make a function>`?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ that is running the tests.
* I add a test to ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 99
    :emphasize-lines: 4-5

        src.type_error.AnObject().method_09()


    def test_type_error_w_the_uncallables():
        src.type_error.none()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error' has no attribute 'none'

  there is nothing named ``none`` in ``src/type_error/__init__.py`` in the ``src`` folder_, yet.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add ``none`` and point it to :ref:`None<what is None?>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 1

    none = None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'NoneType' object is not callable

  - the ``()`` to the right of ``src.type_error.none`` makes it a call
  - the name ``none`` points to :ref:`None<what is None?>` which is NOT :ref:`callable<how to make a function>`. Using substitution

    .. code-block:: python

      none = None   # point the name to the object
      none()        # call the name
      None()        # substitute the value for the name

    ``None()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call None like a function<test_type_error_w_the_uncallables>`.

* I make ``none`` a :ref:`function<what is a function?>` in ``src/type_error/__init__.py`` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 1-2

    # none = None
    def none(): return None


    def function_00(the_input):
        return None

  the test passes.

I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call None<test_type_error_w_the_uncallables>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`call<how to call a function>` to ``false`` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 102
    :emphasize-lines: 3

    def test_type_error_w_the_uncallables():
        src.type_error.none()
        src.type_error.false()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'false'

  ``false`` is not in ``src/type_error/__init__.py``.

* I add ``false`` to ``src/type_error/__init__.py`` and point it to :ref:`False<test_what_is_false>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 3

    # none = None
    def none(): return None
    false = False


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'bool' object is not callable

  ``false`` points to :ref:`False<test_what_is_false>` which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    false = False
    false()
    False()

  ``False()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a boolean like a function<test_type_error_w_the_uncallables>`.

* I change ``false`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:
    :emphasize-lines: 3-4

    # none = None
    def none(): return None
    # false = False
    def false(): return False


    def function_00(the_input):
        return None

  the test is green again.

* I add a :ref:`call<how to call a function>` to the other :ref:`boolean<what are booleans?>` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 102
    :emphasize-lines: 4

    def test_type_error_w_the_uncallables():
        src.type_error.none()
        src.type_error.false()
        src.type_error.true()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'true'

  there is nothing named ``true`` in ``src/type_error/__init__.py``.

* I add ``true`` and point it to :ref:`True<test_what_is_true>` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 3
    :emphasize-lines: 3

    # false = False
    def false(): return False
    true = True


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'bool' object is not callable

* I change ``true`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 3
    :emphasize-lines: 3-4

    # false = False
    def false(): return False
    # true = True
    def true(): return True


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a boolean or None<test_type_error_w_the_uncallables>`.

----

* I add a :ref:`call<how to call a function>` to an integer_, in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 104
    :emphasize-lines: 3

        src.type_error.false()
        src.type_error.true()
        src.type_error.an_integer()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'an_integer'

* I add ``an_integer`` and point it to ``1234`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 5
    :emphasize-lines: 3

    # true = True
    def true(): return True
    an_integer = 1234


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: python
    :caption: terminal

    TypeError: 'int' object is not callable

  the name ``an_integer`` points to an integer_ (``1234``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    an_integer = 1234  # point the name to the object
    an_integer()       # call the name
    1234()             # substitute the value for the name

  ``1234()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call an integer like a function<test_type_error_w_the_uncallables>`.

* I change ``an_integer`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 5
    :emphasize-lines: 3-4

    # true = True
    def true(): return True
    # an_integer = 1234
    def an_integer(): return 1234


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call an integer, a boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a float_ in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 105
    :emphasize-lines: 3

        src.type_error.true()
        src.type_error.an_integer()
        src.type_error.a_float()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_float'

* I add ``a_float`` and point it to ``5.678`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 7
    :emphasize-lines: 3

    # an_integer = 1234
    def an_integer(): return 1234
    a_float = 5.678


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'float' object is not callable

  ``a_float`` points to a float_ (``5.678``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_float = 5.678
    a_float()
    5.678()

  ``5.678()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a float like a function<test_type_error_w_the_uncallables>`.

* I change ``a_float`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 7
    :emphasize-lines: 3-4

    # an_integer = 1234
    def an_integer(): return 1234
    # a_float = 5.678
    def a_float(): return 5.678


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a string_ (anything in :ref:`quotes`) in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 106
    :emphasize-lines: 3

        src.type_error.an_integer()
        src.type_error.a_float()
        src.type_error.a_string()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_string'

* I add ``a_string`` and point it to ``'a string'`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 9
    :emphasize-lines: 3

    # a_float = 5.678
    def a_float(): return 5.678
    a_string = 'a string'


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'str' object is not callable

  the name ``a_string`` points to a string_ (``'a string'``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_string = 'a string' # point the name to the object
    a_string()            # call the name
    'a string'()          # substitute the value for the name

  ``'a string'()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a string like a function<test_type_error_w_the_uncallables>`.

* I change ``a_string`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 9
    :emphasize-lines: 3-4

    # a_float = 5.678
    def a_float(): return 5.678
    # a_string = 'a string'
    def a_string(): return 'a string'


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a string, float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a tuple_ (anything in parentheses ``()``, separated by a comma) in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 107
    :emphasize-lines: 3

        src.type_error.a_float()
        src.type_error.a_string()
        src.type_error.a_tuple()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_tuple'

* I add ``a_tuple`` and point it to ``(0, 1, 2, 'n')`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 11
    :emphasize-lines: 3

    # a_string = 'a string'
    def a_string(): return 'a string'
    a_tuple = (0, 1, 2, 'n')


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'tuple' object is not callable

  the name ``a_tuple`` points to a tuple_ (``(0, 1, 2, 'n')``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_tuple = (0, 1, 2, 'n')
    a_tuple()
    (0, 1, 2, 'n')()

  ``(0, 1, 2, 'n')()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a tuple like a function<test_type_error_w_the_uncallables>`.

* I change ``a_tuple`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 11
    :emphasize-lines: 3-4

    # a_string = 'a string'
    def a_string(): return 'a string'
    # a_tuple = (0, 1, 2, 'n')
    def a_tuple(): return (0, 1, 2, 'n')


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a tuple, string, float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a :ref:`list<what is a list?>` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 108
    :emphasize-lines: 3

        src.type_error.a_string()
        src.type_error.a_tuple()
        src.type_error.a_list()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_list'

* I add ``a_list`` and point it to ``[0, 1, 2, 'n']`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 3

    # a_tuple = (0, 1, 2, 'n')
    def a_tuple(): return (0, 1, 2, 'n')
    a_list = [0, 1, 2, 'n']


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'list' object is not callable

  ``a_list`` points to a :ref:`list<what is a list?>` (``[0, 1, 2, 'n']``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_list = [0, 1, 2, 'n']
    a_list()
    [0, 1, 2, 'n']()

  ``[0, 1, 2, 'n']()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a list like a function<test_type_error_w_the_uncallables>`.

* I change ``a_list`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 13
    :emphasize-lines: 3-4

    # a_tuple = (0, 1, 2, 'n')
    def a_tuple(): return (0, 1, 2, 'n')
    # a_list = [0, 1, 2, 'n']
    def a_list(): return [0, 1, 2, 'n']


    def function_00(the_input):
        return None


  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a list, tuple, string, float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a set_ in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 109
    :emphasize-lines: 3

        src.type_error.a_tuple()
        src.type_error.a_list()
        src.type_error.a_set()


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_set'

* I add ``a_set`` and point it to ``{0, 1, 2, 'n'}`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 15
    :emphasize-lines: 3

    # a_list = [0, 1, 2, 'n']
    def a_list(): return [0, 1, 2, 'n']
    a_set = {0, 1, 2, 'n'}


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'set' object is not callable

  ``a_set`` points to a set_ (``{0, 1, 2, 'n'}``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_set = {0, 1, 2, 'n'}
    a_set()
    {0, 1, 2, 'n'}()

  ``{0, 1, 2, 'n'}()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a set like a function<test_type_error_w_the_uncallables>`.

* I change ``a_set`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 15
    :emphasize-lines: 3-4

    # a_list = [0, 1, 2, 'n']
    def a_list(): return [0, 1, 2, 'n']
    # a_set = {0, 1, 2, 'n'}
    def a_set(): return {0, 1, 2, 'n'}


    def function_00(the_input):
        return None

  the test passes. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a set, list, tuple, string, float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I add a :ref:`call<how to call a function>` to a :ref:`dictionary<what is a dictionary?>` in ``tests/test_type_error.py``

  .. code-block:: python
    :caption: type_error/tests/test_type_error.py
    :lineno-start: 110
    :emphasize-lines: 3

        src.type_error.a_list()
        src.type_error.a_set()
        src.type_error.a_dictionary()


    # Exceptions seen
    # AssertionError
    # NameError
    # TypeError
    # AttributeError

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.type_error'
                    has no attribute 'a_dictionary'

* I add ``a_dictionary`` and point it to ``{'key': 'value'}`` in ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 17
    :emphasize-lines: 3

    # a_set = {0, 1, 2, 'n'}
    def a_set(): return {0, 1, 2, 'n'}
    a_dictionary = {'key': 'value'}


    def function_00(the_input):
        return None

  the terminal_ is my friend, and shows TypeError_

  .. code-block:: shell
    :caption: terminal

    TypeError: 'dict' object is not callable

  ``a_dictionary`` points to a :ref:`dictionary<what is a dictionary?>` (``{'key': 'value'}``) which is NOT :ref:`callable<how to make a function>`. Using substitution

  .. code-block:: python

    a_dictionary = {'key': 'value'}
    a_dictionary()
    {'key': 'value'}()

  ``{'key': 'value'}()`` raises :ref:`TypeError<what causes TypeError?>` because :ref:`I cannot call a dictionary like a function<test_type_error_w_the_uncallables>`.

* I change ``a_dictionary`` from a :ref:`variable<what is a variable?>` to a :ref:`function<what is a function?>` to make it :ref:`callable<how to make a function>`

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :lineno-start: 17
    :emphasize-lines: 3-4

    # a_set = {0, 1, 2, 'n'}
    def a_set(): return {0, 1, 2, 'n'}
    # a_dictionary = {'key': 'value'}
    def a_dictionary(): return {'key': 'value'}


    def function_00(the_input):
        return None

  the test is green again. I can :ref:`call a function<how to call a function with input>`, :ref:`I cannot call a dictionary, set, list, tuple, string, float, integer, boolean or None<test_type_error_w_the_uncallables>`.

* I remove the commented lines from ``src/type_error/__init__.py``

  .. code-block:: python
    :caption: type_error/src/type_error/__init__.py
    :linenos:

    def none(): return None
    def false(): return False
    def true(): return True
    def an_integer(): return 1234
    def a_float(): return 5.678
    def a_string(): return 'a string'
    def a_tuple(): return (0, 1, 2, 'n')
    def a_list(): return [0, 1, 2, 'n']
    def a_set(): return {0, 1, 2, 'n'}
    def a_dictionary(): return {'key': 'value'}


    def function_00(the_input):
        return None

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit --all --message \
    'add test_type_error_w_the_uncallables'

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

The tests show that

* If I :ref:`call a method<how to call a function>` with an :ref:`instance<how to test if something is an instance>`, it takes the :ref:`instance<how to test if something is an instance>` as the first argument (``self``).
* I can use the :ref:`staticmethod decorator<what is the staticmethod decorator?>` if the :ref:`method<what is a method?>` does not use anything that belongs to the :ref:`object<what is an object?>` it is part of.
* :ref:`There are objects that are not callable<test_type_error_w_the_uncallables>`.


All the tests so far show that I get :ref:`TypeError<what causes TypeError?>` when I :ref:`call an object<what is an object?>` in a way that is different from its :ref:`definition<how to make a function>`.

:ref:`How many questions can you answer about TypeError with objects?<questions about TypeError with objects>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<TypeError with objects: tests and solutions>`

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

:ref:`Would you like to see another way to write tests?<another way to write tests>`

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
