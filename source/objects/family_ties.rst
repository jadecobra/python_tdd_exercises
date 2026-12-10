.. meta::
  :description: Step-by-step TDD tutorial on Python cooperative multiple inheritance (family ties chapter), Method Resolution Order (MRO), super() for parent __init__ calls, and inheriting from a Person base class built in prior chapters. Follow red-green-refactor to create Doe, Blow, Smith (class attr eye_color), Jane, Joe, Mary (Joe + Jane), John, Lil (Mary + John) with custom last_name and eye_color. Diagnose and fix real beginner errors shown: TypeError: Blow.__init__() takes 1 positional argument but 2 were given, TypeError: got an unexpected keyword argument 'last_name', TypeError: missing 1 required positional argument, AttributeError: module 'src.family_ties' has no attribute 'Blow', AssertionError: 'brown' != '', "is not an instance of", initial AssertionError: True is not false. Uses only local variables in TestFamilyTies methods (no setUp), assertIsInstance/assertNotIsInstance/assertIsSubclass on objects vs instances, dir() comparisons. Builds directly on how_to/make_person (Person + factory), objects, and inheritance ("everything is an object").
  :keywords: Jacob Itegboje, Pumping Python, python cooperative multiple inheritance tutorial, python MRO method resolution order for beginners, super __init__ cooperative inheritance python, family ties python tdd Doe Blow Smith Jane Joe Mary John Lil, python multiple inheritance order of parents matters, TypeError takes 1 positional argument but 2 were given, TypeError got an unexpected keyword argument last_name, AttributeError module src.family_ties has no attribute, AssertionError is not an instance of, python inherit from Person object TDD, no setUp needed local variables each test, assertIsSubclass assertIsInstance unittest inheritance, C3 linearization python, diamond problem python super, red green refactor multiple inheritance, python class with parent tutorial for beginners

.. include:: ../links.rst

.. _super: https://docs.python.org/3/library/functions.html#super
.. _super built-in function: super_
.. _MRO: https://docs.python.org/3/howto/mro.html#python-2-3-mro
.. _Method Resolution Order: MRO_
.. _Python's Method Resolution Order: MRO_
.. _Inheritance: https://grokipedia.com/page/Inheritance_(object-oriented_programming)

#################################################################################
family ties
#################################################################################

The tests from :ref:`what is an object?` show that in Python_ everything :ref:`inherits<test_dir_object>` from :ref:`'object'<what is an object?>`. This allows me to make new :ref:`objects<what is an object?>` that get their magic powers from other :ref:`objects<what is an object?>`.

Making new :ref:`objects<what is an object?>` can be easier with :ref:`Inheritance<test_dir_object>` because I do not have to write things that have already been written. I can :ref:`inherit<test_dir_object>` them instead and change the new :ref:`objects<what is an object?>` to do what I want.

Making new :ref:`objects<what is an object?>` can be harder with :ref:`Inheritance<test_dir_object>` when I do not know what the :ref:`objects<what is an object?>` I am :ref:`inheriting<test_dir_object>` from contains.

It can also be more complicated because I can make new :ref:`instances<how to test if something is an instance>` to :ref:`inherit<test_dir_object>` from one :ref:`object<what is an object?>` and customize it for what I need instead of making new :ref:`objects<what is an object?>` that require me to keep track of `Python's Method Resolution Order`_.

----

*********************************************************************************
what is Python's Method Resolution Order?
*********************************************************************************

When :ref:`an instance<how to test if something is an instance>` is made, Python_ :ref:`calls<how to call a function with input>` every :ref:`__init__ method<the constructor method>` of the parent and its parent going through every ancestor until it gets to the last one that is needed to make the :ref:`instance<how to test if something is an instance>`.

----

*********************************************************************************
how to make an object with a parent
*********************************************************************************

To use :ref:`inheritance<test_dir_object>` I put the "parent" in parentheses when I :ref:`make<how to make an object>` a new :ref:`object<what is an object?>` (the child) to make the relationship.

.. code-block:: python

  class Child(Parent):

      attribute = SOMETHING

      def method():
          the body of the method
          ...

----

*********************************************************************************
questions about family ties
*********************************************************************************

* :ref:`what is Python's Method Resolution Order?`
* :ref:`how can I make an object with inheritance?<test_making_an_object_w_inheritance>`
* :ref:`what is the difference between an instance and a subclass?<more about instances vs subclasses>`
* :ref:`how can I make an object with one parent?<test_objects_w_one_parent>`
* :ref:`what happens when a child calls the parent?`
* :ref:`how can I make an object with more than one parent?<test_objects_w_more_than_one_parent>`
* :ref:`how can I call a parent class from a child class?<how to call the parent from the child>`
* :ref:`what happens when a class has more than one parent?<what happens when a child has more than one parent?>`

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/person/tests/test_family_ties.py
  :language: python
  :linenos:

----

*********************************************************************************
requirements
*********************************************************************************

:ref:`how to make a person<test person with dictionaries>`

----

*********************************************************************************
start the project
*********************************************************************************

* I open a terminal_
* I open the :ref:`Person<add Person object>` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd person

* I add ``family_ties`` to the ``src`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    mkdir src/family_ties

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        touch src/family_ties/__init__.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item src/family_ties/__init__.py

* I add ``test_family_ties.py`` to the ``tests`` folder_

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        touch tests/test_family_ties.py

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        New-Item tests/test_family_ties.py

* I open ``test_family_ties.py`` from the tests folder_

* I add :ref:`the first failing test<test_failure>` to ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :linenos:
    :emphasize-lines: 1, 4, 6-7

    import unittest


    class TestFamilyTies(unittest.TestCase):

        def test_failure(self):
            self.assertFalse(True)

* I go back to the terminal_ to add the new files_ and folders_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

  the terminal_ goes back to the command line.

* I use ``pytest-watcher`` to run the tests

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

* I add :ref:`AssertionError<what causes AssertionError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 4
    :emphasize-lines: 7-8
    :emphasize-text: AssertionError

    class TestFamilyTies(unittest.TestCase):

        def test_failure(self):
            self.assertFalse(True)


    # Exceptions seen
    # AssertionError

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 1

            self.assertFalse(False)

  the test passes.

----

*********************************************************************************
test_making_an_object_w_inheritance
*********************************************************************************

I know from :ref:`test_making_an_object_w_class` that I can make :ref:`objects<what is an object?>` with :ref:`inheritance<test_dir_object>` by stating the parent :ref:`object<what is an object?>` and that :ref:`an instance (a copy)<how to test if something is an instance>` and a :ref:`subclass (child)<how to test if something is a subclass>` are different.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I change :ref:`test_failure` to :ref:`test_making_an_object_w_inheritance` with an :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 4
    :emphasize-lines: 3-7

    class TestFamilyTies(unittest.TestCase):

        def test_making_an_object_w_inheritance(self):
            self.assertIsInstance(
                src.family_ties.Doe,
                src.person.Person
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'src' is not defined

  because ``src`` is not defined in this file_.

* I add :ref:`NameError<test_catching_name_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 13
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

* I add an `import statement`_ for the ``family_ties`` :ref:`module<what is a module?>` at the top of the file_

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :linenos:
    :emphasize-lines: 1

    import src.family_ties
    import unittest


    class TestFamilyTies(unittest.TestCase):

  - ``import src.family_ties`` brings in an :ref:`object<what is an object?>` for the ``family_ties`` :ref:`module<what is a module?>` from the ``src`` folder_ so I can use it in ``tests/test_family_ties.py``
  - the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

    .. code-block:: python
      :caption: terminal

      AttributeError: module 'src.family_ties'
                      has no attribute 'Doe'

    because there is no definition for ``Doe`` in ``src/family_ties/__init__.py``.

* I add :ref:`AttributeError<what causes AttributeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 14
    :emphasize-lines: 4

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError

* I open ``family_ties/__init__.py`` from the ``src`` folder_

* I add an :ref:`object definition<how to make an object>` definition to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :linenos:
    :emphasize-lines: 1

    class Doe(object): pass

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.Doe'> is not
        an instance of <class 'src.person.Person'>

  because ``Doe`` is not an :ref:`instance (a copy)<how to test if something is an instance>` of :ref:`Person<add Person object>`.

* I change the :ref:`assertion<what is an assertion?>` in :ref:`test_making_an_object_w_inheritance` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 2

        def test_making_an_object_w_inheritance(self):
            self.assertNotIsInstance(
                src.family_ties.Doe,
                src.person.Person
            )


    # Exceptions seen

  the test passes. ``Doe`` is NOT an :ref:`instance<how to test if something is an instance>` of the :ref:`Person object<add Person object>`, they are siblings - both are :ref:`children (subclasses)<how to test if something is a subclass>` of :ref:`object<what is an object?>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add :ref:`assertIsSubclass<test_assertIs_subclass>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 7-10

        def test_making_an_object_w_inheritance(self):
            self.assertNotIsInstance(
                src.family_ties.Doe,
                src.person.Person
            )

            self.assertIsSubclass(
                src.family_ties.Doe,
                src.person.Person
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.Doe'> is not a
        subclass of <class 'src.person.Person'>

  because ``Doe`` is not a :ref:`child<how to test if something is a subclass>` of :ref:`Person<add Person object>`, yet.

* I change the parent of ``Doe`` from ``object`` to :ref:`Person<add Person object>` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :linenos:
    :emphasize-lines: 1

    class Doe(person.Person): pass

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'person' is not defined

  because there is no definition for :ref:`Person<add Person object>` in ``src/family_ties/__init__.py``

* I add an `import statement`_ at the top of ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :linenos:
    :emphasize-lines: 1

    import person


    class Doe(person.Person): pass

  the terminal_ is my friend, and shows :ref:`ModuleNotFoundError<what causes ModuleNotFoundError?>`

  .. code-block:: python
    :caption: terminal

    E   ModuleNotFoundError: No module named 'person'

  because Python_ cannot find ``src/person/__init__.py`` in the main project folder_ (the parent of ``src`` and ``tests``) where I run the tests from, so it cannot :ref:`import the Module<test_module_not_found_error>`.

* I add :ref:`ModuleNotFoundError<what causes ModuleNotFoundError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 19
    :emphasize-lines: 5
    :emphasize-text: ModuleNotFoundError

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # ModuleNotFoundError

* I add the path of ``src/person/__init__.py`` from the main project folder_ (the parent of ``src`` and ``tests``) to the `import statement`_, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :linenos:
    :emphasize-lines: 1

    import src.person


    class Doe(person.Person): pass

  the terminal_ shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: terminal

    NameError: name 'person' is not defined

  because there is no definition for :ref:`Person<add Person object>` in this file_.

* I add ``src.`` to the parent of ``Doe``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :linenos:
    :emphasize-lines: 4

    import src.person


    class Doe(src.person.Person): pass

  - ``import src.person`` brings in an :ref:`object<what is an object?>` for the ``src/person/__init__.py`` :ref:`module<what is a module?>` from the ``src`` folder_ so I can use it in ``src/family_ties/__init__.py``.
  - I have to use ``src.person.Person`` in ``src/family_ties/__init__.py`` because I am testing from the root folder_ of the project (the parent folder_ of ``src`` and ``tests``).

    .. code-block:: shell

      . # where I ran 'uv run pytest-watcher . --now'
      ├── src
      │   ├── family_ties
      │   │   └── __init__.py # src.family_ties from '.'
      │   └── person
      │       └── __init__.py # src.person from `.'
      └── tests
          ├── __init__.py
          ├── test_family_ties.py
          └── test_person.py


  - The test needs to know where ``src/person/__init__.py`` is in relation to where I ran the tests from.
  - This is a problem because if ``src/family_ties/__init__.py`` is run from inside ``src`` the `import statement`_ will not be able to find ``src.person`` from inside ``src``. Same thing if I run the tests from inside ``tests`` :ref:`(a problem for another time)<test_module_not_found_error>`.
  - The test passes because ``Doe`` is now a :ref:`child (subclass)<how to test if something is a subclass>` of :ref:`Person<add Person object>`.

----

*********************************************************************************
more about instances vs subclasses
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add :ref:`assertIsInstance<test_assertIs_instance>` to show that ``src.family_ties.Doe`` is not an :ref:`instance<how to test if something is an instance>`

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 7
  :emphasize-lines: 7-10

      def test_making_an_object_w_inheritance(self):
          self.assertNotIsInstance(
              src.family_ties.Doe,
              src.person.Person
          )

          self.assertIsInstance(
              src.family_ties.Doe,
              src.family_ties.Doe
          )

          self.assertIsSubclass(
              src.family_ties.Doe,
              src.person.Person
          )

the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <class 'src.family_ties.Doe'> is not
      an instance of <class 'src.family_ties.Doe'>

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsInstance<test_assertIs_instance>` to :ref:`assertNotIsInstance<test_assertNotIsInstance>`

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 7
  :emphasize-lines: 7

      def test_making_an_object_w_inheritance(self):
          self.assertNotIsInstance(
              src.family_ties.Doe,
              src.person.Person
          )

          self.assertNotIsInstance(
              src.family_ties.Doe,
              src.family_ties.Doe
          )

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a :ref:`variable<what is a variable?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 2

        def test_making_an_object_w_inheritance(self):
            doe_object = src.familt_ties.Doe

            self.assertNotIsInstance(

* I use the :ref:`variable<what is a variable?>` to remove repetition of ``src.family_ties.Doe`` from the test

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 5, 10, 14

        def test_making_an_object_w_inheritance(self):
            doe_object = src.family_ties.Doe

            self.assertNotIsInstance(
                doe_object,
                src.person.Person
            )

            self.assertNotIsInstance(
                doe_object, doe_object
            )

            self.assertIsSubclass(
                doe_object,
                src.person.Person
            )


    # Exceptions seen

  the test is still green.

----

*********************************************************************************
what happens when a child calls the parent?
*********************************************************************************

* I add a :ref:`call<how to call a function with input>` to the :ref:`assertIsInstance method<test_assertIs_instance>`, this time with an :ref:`instance<how to test if something is an instance>` of ``Doe``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 15
    :emphasize-lines: 5-8

            self.assertNotIsInstance(
                doe_object, doe_object
            )

            self.assertIsInstance(
                doe_object(),
                src.person.Person
            )

            self.assertIsSubclass(
                doe_object,
                src.person.Person
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing 3
               required positional argument:
               'first_name', 'last_name', and 'sex'

  I tried to make an :ref:`instance<how to test if something is an instance>` of ``Doe``. How did ``Person.__init__`` get :ref:`called<how to call a function with input>`?

  From the tests and the error we can see that when when ``src.family_ties.Doe()`` runs, this happens

  .. code-block:: python

    src.family_ties.Doe()
    Doe # has no __init__
    # call the parent of Doe (Person)
    Person.__init__()

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` of the :ref:`Person object<add Person object>` takes three required :ref:`positional arguments<test_positional_arguments>`.

* I add :ref:`TypeError<what causes TypeError?>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 30
    :emphasize-lines: 6
    :emphasize-text: TypeError

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # ModuleNotFoundError
    # TypeError

----

*********************************************************************************
how to call the parent from the child
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add the `super built-in function`_ to ``Doe`` to call the parent :ref:`__init__ method<the constructor method>` (``Parent.__init__``) directly from ``Doe``, in ``src/family_ties/__init__.py``

.. code-block:: python
  :caption: person/src/family_ties/__init__.py
  :lineno-start: 4
  :emphasize-lines: 3-4, 6-7

  class Doe(src.person.Person):

      def __init__(self):
          super().__init__()

- the `super built-in function`_ calls the :ref:`__init__ method<the constructor method>` of the parent :ref:`object<what is an object?>`
- ``super()`` is the parent - ":ref:`super class<how to call the parent from the child>`" for parent, ":ref:`subclass<how to test if something is a subclass>`" for child
- ``super`` is :ref:`Person<add Person object>` in this case
- ``super().__init__()`` is ``Person.__init__()`` in this case
- the terminal_ still shows :ref:`TypeError<what causes TypeError?>` because this now happens when ``src.family_ties.Doe()`` runs

  .. code-block:: python

    src.family_ties.Doe()
    Doe.__init__()
        super().__init__()
    # super is the parent (Person)
    Person.__init__()

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` of the :ref:`Person object<add Person object>` has three required arguments.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add a value for ``first_name``, ``last_name`` and ``sex`` for the :ref:`instance<how to test if something is an instance>` of the ``Doe`` :ref:`object<what is an object?>` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 19
    :emphasize-lines: 2-4

            self.assertIsInstance(
                doe_object(
                    'the_first', 'doe', 'M',
                ),
                src.person.Person
            )

            self.assertIsSubclass(
                doe_object,
                src.person.Person
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Doe.__init__() takes
               1 positional argument but 4 were given

  because this happens when ``src.family_ties.Doe('the_first', 'doe', 'M')`` runs

  .. code-block:: python

    src.family_ties.Doe('the_first', 'doe', 'M')
        Doe.__init__('the_first', 'doe', 'M')

  - which raises :ref:`TypeError<what causes TypeError?>` since the definition for the :ref:`__init__ method<the constructor method>` of ``Doe`` only takes one :ref:`positional argument<test_positional_arguments>` (``self``) and it was :ref:`called<how to call a function with input>` with four (``self``, ``'the_first'``, ``'doe'`` and ``'M'``)
  - ``self`` is the :ref:`instance of the object<how to test if something is an instance>`.

* I add parameters for ``first_name``, ``last_name`` and ``sex`` to the :ref:`__init__ method<the constructor method>` of ``Doe`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 3-6

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name, sex,
            ):
            super().__init__()

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing 3
               required positional argument:
               'first_name', 'last_name', and 'sex'

  because this happens when ``src.family_ties.Doe('the_first', 'doe', 'M')`` runs

  .. code-block:: python

    src.family_ties.Doe('the_first', 'doe', 'M')
        Doe.__init__('the_first', 'doe', 'M')
            super().__init__() # call the parent
        Person.__init__()

  - which raises :ref:`TypeError<what causes TypeError?>` since the definition of the :ref:`__init__ method<the constructor method>` of :ref:`Person<add Person object>` requires :ref:`positional arguments<test_positional_arguments>` for ``first_name``, ``last_name`` and ``sex``, and it was :ref:`called<how to call a function with input>` with ``self``
  - ``self`` is the :ref:`instance of the object<how to test if something is an instance>`.

* I add the required parameters to the :ref:`call<how to call a function with input>` to ``super().__init__`` in ``Doe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 5-7

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name, sex,
            ):
            super().__init__(
                first_name, last_name, sex,
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'None' is not an integer

  because it used the :ref:`default value<test_optional_arguments>` for the ``year_of_birth`` parameter since I did not give one.

* I add an integer for the ``year_of_birth`` parameter to the :ref:`instance<how to test if something is an instance>` of the ``Doe`` :ref:`object<what is an object?>` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 19
    :emphasize-lines: 3

            self.assertIsInstance(
                doe_object(
                    'the_first', 'doe', 'M', 1910,
                ),
                src.person.Person
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Doe.__init__() takes 4 positional arguments
               but 5 were given

* I add a ``year_of_birth`` parameter to the ``Doe`` :ref:`object<what is an object?>` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 4

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name, sex, year_of_birth,
            ):
            super().__init__(
                first_name, last_name, sex,
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: 'None' is not an integer

* I add ``year_of_birth`` to the :ref:`call<how to call a function with input>` to ``super().__init__`` from ``Doe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 6
    :emphasize-lines: 7

        def __init__(
                self, first_name,
                last_name, sex, year_of_birth,
            ):
            super().__init__(
                first_name, last_name, sex,
                year_of_birth,
            )

  the test passes because

  - :ref:`an instance (a copy)<how to test if something is an instance>` of ``Doe`` is :ref:`an instance (a copy)<how to test if something is an instance>` of :ref:`Person<add Person object>`
  - :ref:`Person<add Person object>` is the parent of ``Doe``
  - the test shows that this happens when ``src.family_ties.Doe('the_first', 'doe', 'M', 1910)`` runs

    .. code-block:: python

      src.family_ties.Doe('the_first', 'doe', 'M', 1910)
          Doe.__init__(
              'the_first', 'doe', 'M', 1910
          )
              super().__init__('the_first', 'doe', 'M', 1910)
          Person.__init__(
              'the_first', 'doe', 'M', 1910
          )

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add a test for the :ref:`attributes<what is an object attribute?>` and :ref:`methods<what is a method?>` of the ``Doe`` :ref:`object<what is an object?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 26
    :emphasize-lines: 6-9

            self.assertIsSubclass(
                doe_object,
                src.person.Person
            )

            self.assertEqual(
                dir(doe_object),
                []
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

* I change the expectation to the :ref:`attributes<what is an object attribute?>` and :ref:`methods<what is a method?>` of the :ref:`Person object<add Person object>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 31
    :emphasize-lines: 3

            self.assertEqual(
                dir(doe_object),
                dir(src.person.Person)
            )


    # Exceptions seen

  the test passes because ``Doe`` has the same :ref:`attributes<what is an object attribute?>` and :ref:`methods<what is a method?>` as :ref:`Person<add Person object>`, it is a :ref:`child<how to test if something is a subclass>` of ``Parent``.

* I add a :ref:`variable<what is a variable?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 2

        def test_making_an_object_w_inheritance(self):
            person_object = src.person.Person
            doe_object = src.family_ties.Doe

* I  use the :ref:`variable<what is a variable?>` to remove repetition of ``src.person.Person`` from the test

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 7
    :emphasize-lines: 6

        def test_making_an_object_w_inheritance(self):
            person_object = src.person.Person
            doe_object = src.family_ties.Doe

            self.assertNotIsInstance(
                doe_object, person_object
            )

            self.assertNotIsInstance(
                doe_object, doe_object
            )


  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 20
    :emphasize-lines: 5, 9, 14

            self.assertIsInstance(
                doe_object(
                    'the_first', 'doe', 'M', 1910,
                ),
                person_object
            )

            self.assertIsSubclass(
                doe_object, person_object
            )

            self.assertEqual(
                dir(doe_object),
                dir(person_object)
            )


    # Exceptions seen

  still green.

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_making_an_object_w_inheritance'

:ref:`I can make a class with inheritance.<test_making_an_object_w_inheritance>`

----

*********************************************************************************
test_objects_w_one_parent
*********************************************************************************

I want to test how the :ref:`attributes<what is an object attribute?>` of :ref:`objects<what is an object?>` are set if they have only one parent (super :ref:`object<what is an object?>`).

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a new test for :ref:`Inheritance<test_dir_object>` with an :ref:`assertion<what is an assertion?>`, in ``tests/test_family_ties.py``

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 30
  :emphasize-lines: 6-10

          self.assertEqual(
              dir(doe_object),
              dir(person_object)
          )

      def test_objects_w_one_parent(self):
          doe = src.family_ties.Doe(
              'the_first', 'doe', 'M', 1910,
          )
          self.assertEqual(doe.last_name, 'BOOM!!!')


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: 'doe' != 'BOOM!!!'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the expectation

.. code-block:: python
  :lineno-start: 35
  :emphasize-lines: 5

      def test_objects_w_one_parent(self):
          doe = src.family_ties.Doe(
              'the_first', 'doe', 'M', 1910,
          )
          self.assertEqual(doe.last_name, 'doe')


  # Exceptions seen

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 35
    :emphasize-lines: 6-7
    :emphasize-text: joe

        def test_objects_w_one_parent(self):
            doe = src.family_ties.Doe(
                'the_first', 'doe', 'M', 1910,
            )
            self.assertEqual(doe.last_name, 'doe')

            joe = src.family_ties.Blow('joe')
            self.assertEqual(joe.last_name, 'blow')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Blow'

  because there is no :ref:`definition<how to make an object>` for ``Blow`` in ``src/family_ties/__init__.py``

* I add a new :ref:`object definition<how to make an object>` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 13

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name, sex, year_of_birth,
            ):
            super().__init__(
                first_name, last_name, sex,
                year_of_birth,
            )


    class Blow(src.person.Person): pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               2 required positional arguments:
               'last_name' and 'sex

* I add an :ref:`object attribute<what is an object attribute?>` for ``last_name`` in the ``Blow`` :ref:`object<what is an object?>` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 16
    :emphasize-lines: 1, 3

    class Blow(src.person.Person):

        last_name = 'blow'

  the terminal_ does not feel like my friend, it still shows :ref:`AssertionError<what causes AssertionError?>` because this happens when ``joe = src.family_ties.Blow('joe')`` runs

  .. code-block:: python

    joe = src.family_ties.Blow('joe')
          Blow # has no __init__
              Blow.last_name = 'blow'
              # call the parent of Blow (Person)
          Person.__init__('joe')
              Person.__init__('joe')

* I add the :ref:`__init__ method<the constructor method>` to make ``last_name`` an :ref:`instance attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 16
    :emphasize-lines: 3-4

    class Blow(src.person.Person):

        def __init__(self):
            self.last_name = 'blow'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Blow.__init__() takes
               1 positional argument but 2 were given

  because this happens when ``joe = src.family_ties.Blow('joe')`` runs

  .. code-block:: python

    joe = src.family_ties.Blow('joe')
          Blow.__init__('joe')

  - which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` of ``Blow`` only takes one :ref:`positional argument<test_positional_arguments>` (``self``) and it got called with two (``self`` and ``first_name``).

  - ``self`` is the :ref:`instance of the object<how to test if something is an instance>`.

* I add ``first_name`` to the parentheses of the ``__init__`` :ref:`method definition<how to make a function>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 16
    :emphasize-lines: 6-7

    class Blow(src.person.Person):

        def __init__(self, first_name):
            self.last_name = 'blow'

  the test passes because this happens when ``joe = src.family_ties.Blow('joe')`` runs

  .. code-block:: python

    joe = src.family_ties.Blow('joe')
          Blow.__init__('joe')
              self.last_name = 'joe'

  I can :ref:`make objects<how to make an object>` that are related and have their own values for :ref:`attributes<what is an object attribute>`. In this test

  - the ``Blow`` :ref:`object<what is an object?>` has a fixed  value of the  ``last_name`` :ref:`attribute<what is an object attribute?>`
  - ``Doe`` and ``Blow`` are :ref:`children (subclasses)<how to test if something is a subclass>` of :ref:`Person<add Person object>`.

* In this case there is a simpler way to make ``joe`` and ``doe``. I could pass the values to the :ref:`Person object<add Person object>` directly, since all the ``Blow`` :ref:`object<what is an object?>` does is customize the ``last_name`` :ref:`attribute<what is an object attribute?>`, there is nothing special about it or the ``Doe`` :ref:`object<what is an object?>`. I add an :ref:`assertion<what is an assertion?>` to :ref:`test_objects_w_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 41
    :emphasize-lines: 4-7
    :emphasize-text: person

            joe = src.family_ties.Blow('joe')
            self.assertEqual(joe.last_name, 'blow')

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )
            self.assertEqual(doe.last_name, 'BOOM!!!')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'doe' != 'BOOM!!!'

* I change the expectation to match

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 44
    :emphasize-lines: 7
    :emphasize-text: person

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )
            self.assertEqual(doe.last_name, 'doe')


    # Exceptions seen

  the test passes.

* I add another :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 44
    :emphasize-lines: 6-9
    :emphasize-text: person

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )
            self.assertEqual(doe.last_name, 'doe')

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, 'BOOM!!!')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blow' != 'BOOM!!!'

* I change the expectation to the value of the last name for ``joe``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 49
    :emphasize-lines: 4

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, joe.last_name)


    # Exceptions seen

  the test passes. I can make :ref:`an instance<how to test if something is an instance>` and change the values of its :ref:`attributes<what is an object attribute?>` without making a new :ref:`object<what is an object?>`.

* I add an :ref:`assertion<what is an assertion?>` for ``jane``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 49
    :emphasize-lines: 6-9

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, joe.last_name)

            jane = src.person.Person(
                'jane', 'doe', 'F', 1940
            )
            self.assertEqual(jane.last_name, 'BOOM!!!')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'doe' != 'BOOM!!!'

* I change the expectation to the last name of ``doe``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 54
    :emphasize-lines: 4

            jane = src.person.Person(
                'jane', 'doe', 'F', 1940
            )
            self.assertEqual(jane.last_name, doe.last_name)


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``john``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 54
    :emphasize-lines: 6-7

            jane = src.person.Person(
                'jane', 'doe', 'F', 1940
            )
            self.assertEqual(jane.last_name, doe.last_name)

            john = src.family_ties.Smith('john')
            self.assertEqual(john.last_name, 'smith')


    # Exceptions seen

  the terminal_ shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Smith'

* I add an :ref:`object definition<how to make an object>` for ``Smith`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 16
    :emphasize-lines: 7

    class Blow(src.person.Person):

        def __init__(self, first_name):
            self.last_name = 'blow'


    class Smith(src.person.Person): pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               2 required positional arguments:
               'last_name' and 'sex'

  because this happens when ``john = src.family_ties.Smith('john')`` runs

  .. code-block:: python

    john = src.family_ties.Smith('john')
           Smith # has no __init__
           # call the parent of Smith (Person)
           Person.__init__('john')

* I add the :ref:`__init__ method<the constructor method>` to ``Smith``

  .. code-block:: Python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 22
    :emphasize-lines: 1, 3-4

    class Smith(src.person.Person):

        def __init__(self):
            self.last_name = 'smith'

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Smith.__init__() takes 1
               positional argument but 2 were given

  because this happens when ``john = src.family_ties.Smith('john')`` runs

  .. code-block:: python

    john = src.family_ties.Smith('john')
           Smith.__init__('john')

  - which raises :ref:`TypeError<what causes TypeError?>` since the definition for the :ref:`__init__ method<the constructor method>` of ``Smith`` takes only one :ref:`positional argument<test_positional_arguments>` (``self``) and it got called with two (``self`` and ``'john'``)
  - ``self`` is the :ref:`instance of the object<how to test if something is an instance>`.

* I add ``first_name`` to the parentheses of the :ref:`__init__ method<the constructor method>`

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 22
    :emphasize-lines: 3

    class Smith(src.person.Person):

        def __init__(self, first_name):
            self.last_name = 'smith'

  the test passes because this happens when ``john = src.family_ties.Smith('john')`` runs

  .. code-block:: python

    john = src.family_ties.Smith('john')
           Smith.__init__('john')
               self.last_name = 'smith'

* I add another :ref:`assertion<what is an assertion?>` to :ref:`test_objects_w_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 59
    :emphasize-lines: 4-7
    :emphasize-text: person

            john = src.family_ties.Smith('john')
            self.assertEqual(john.last_name, 'smith')

            smith = src.person.Person(
                'john', 'smith', 'M', 1912,
            )
            self.assertEqual(smith.last_name, 'BOOM!!!')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'smith' != 'BOOM!!!'

* I change the expectation to the last name of ``john``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 62
    :emphasize-lines: 4

            smith = src.person.Person(
                'john', 'smith', 'M', 1912,
            )
            self.assertEqual(smith.last_name, john.last_name)


    # Exceptions seen

  the test passes.

----

*********************************************************************************
how to see the Method Resolution Order
*********************************************************************************

* From the :ref:`object definition<how to make an object>` of ``Doe``, this happens when :ref:`an instance (a copy)<how to test if something is an instance>` of ``Doe`` is made

  .. code-block:: python

    src.family_ties.Doe('first_name', 'last_name', 'M', YYYY)
        Doe.__init__('first_name', 'last_name', 'M', YYYY)
            super().__init__(
                first_name, last_name, sex,
                year_of_birth,
            )
        Person.__init__('first_name', 'last_name', 'M', 1910)
            self.first_name = 'first_name'
            self.last_name = 'last_name'
            self.sex = 'M'

* From the :ref:`object definitions<how to make an object>` of ``Smith`` and ``Blow`` this happens when :ref:`an instance (a copy)<how to test if something is an instance>` of ``Smith`` or ``Blow`` is made

  .. code-block:: python

    src.family_ties.ClassName('first_name', 'last_name', 'M', YYYY)
        ClassName.__init__('first_name', 'last_name', 'M', YYYY)
            self.last_name = 'last_name'

  where ``ClassName`` is ``Smith`` or ``Blow``. Note that the :ref:`__init__ method<the constructor method>` of the parent those not get :ref:`called<how to call a function with input>`.

I can show `Python's Method Resolution Order`_ for each one of the :ref:`objects<what is an object?>` to see all the :ref:`calls<how to call a function with input>` that get made when making an instance of the :ref:`object<what is an object?>`

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add an :ref:`assertion<what is an assertion?>` for the `Method Resolution Order`_ of ``src.family_ties.Doe``

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 35
  :emphasize-lines: 6-9

      def test_objects_w_one_parent(self):
          doe = src.family_ties.Doe(
              'the_first', 'doe', 'M', 1910,
          )
          self.assertEqual(doe.last_name, 'doe')
          self.assertEqual(
              src.family_ties.Doe.__mro__,
              ()
          )

          joe = src.family_ties.Blow('joe')
          self.assertEqual(joe.last_name, 'blow')

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: shell
  :caption: terminal

  AssertionError: Tuples differ: (
      <class 'src.family_ties.Doe'>,
      <class 'src.person.Person'>,
      <class 'object'>
  ) != ()

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the expectation to the :ref:`objects<what is an object?>`

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 35
  :emphasize-lines: 8-12

      def test_objects_w_one_parent(self):
          doe = src.family_ties.Doe(
              'the_first', 'doe', 'M', 1910,
          )
          self.assertEqual(doe.last_name, 'doe')
          self.assertEqual(
              src.family_ties.Doe.__mro__,
              (
                  src.family_ties.Doe,
                  src.person.Person,
                  object
              )
          )

          joe = src.family_ties.Blow('joe')

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for the MRO_ of ``src.family_ties.Blow``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 49
    :emphasize-lines: 3-6

            joe = src.family_ties.Blow('joe')
            self.assertEqual(joe.last_name, 'blow')
            self.assertEqual(
                src.family_ties.Blow.__mro__,
                ()
            )

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Blow'>,
        <class 'src.person.Person'>,
        <class 'object'>
    ) != ()

* I change the expectation to match

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 49
    :emphasize-lines: 5-9

            joe = src.family_ties.Blow('joe')
            self.assertEqual(joe.last_name, 'blow')
            self.assertEqual(
                src.family_ties.Blow.__mro__,
                (
                    src.family_ties.Blow,
                    src.person.Person,
                    object
                )
            )

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )

* I add an :ref:`assertion<what is an assertion?>` for the `Method Resolution Order`_ of ``blow``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 60
    :emphasize-lines: 10-13

            doe = src.person.Person(
                'the_first', 'doe', 'M', 1910
            )
            self.assertEqual(doe.last_name, 'doe')

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, joe.last_name)
            self.assertEqual(
                blow.__mro__,
                ()
            )

            jane = src.person.Person(
                'jane', 'doe', 'F', 1940
            )

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Person' object
                    has no attribute '__mro__'

  because an :ref:`instance<how to test if something is an instance>` does not have the ``__mro__`` :ref:`attribute<what is an object attribute?>`

* I change the :ref:`assertion<what is an assertion?>` with ``src.person.Person``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 65
    :emphasize-lines: 6

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, joe.last_name)
            self.assertEqual(
                src.person.Person.__mro__,
                ()
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.person.Person'>,
        <class 'object'>
    ) != ()

* I change the expectation

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 65
    :emphasize-lines: 7-10

            blow = src.person.Person(
                'blow', 'blow', 'M', 1915
            )
            self.assertEqual(blow.last_name, joe.last_name)
            self.assertEqual(
                src.person.Person.__mro__,
                (
                    src.person.Person,
                    object
                )
            )

* I add an :ref:`assertion<what is an assertion?>` for the MRO_ of ``src.family_ties.Smith``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 82
    :emphasize-lines: 3-6

            john = src.family_ties.Smith('john')
            self.assertEqual(john.last_name, 'smith')
            self.assertEqual(
                src.family_ties.Smith.__mro__,
                ()
            )

            smith = src.person.Person(
                'john', 'smith', 'M', 1912,
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Smith'>,
        <class 'src.person.Person'>,
        <class 'object'>
    ) != ()

* I change the expectation

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 82
    :emphasize-lines: 5-9

            john = src.family_ties.Smith('john')
            self.assertEqual(john.last_name, 'smith')
            self.assertEqual(
                src.family_ties.Smith.__mro__,
                (
                    src.family_ties.Smith,
                    src.person.Person,
                    object
                )
            )

            smith = src.person.Person(
                'john', 'smith', 'M', 1912,
            )
            self.assertEqual(smith.last_name, john.last_name)


    # Exceptions seen

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'add test_objects_w_one_parent'

:ref:`I can customize child objects with the __init__ method<test_objects_w_one_parent>`.

----

*********************************************************************************
test_objects_w_more_than_one_parent
*********************************************************************************

Can an :ref:`object<what is an object?>` have more than one parent? How are the :ref:`attributes<what is an object attribute?>` set if they have more than one parent (super :ref:`object<what is an object?>`)?

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a test with an :ref:`assertion<what is an assertion?>` for ``jane``

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 93
  :emphasize-lines: 6-8
  :emphasize-text: Jane

          smith = src.person.Person(
              'john', 'smith', 'M', 1912,
          )
          self.assertEqual(smith.last_name, john.last_name)

      def test_objects_w_more_than_one_parent(self):
          jane = src.family_ties.Jane()
          self.assertEqual(jane.first_name, 'jane')


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

.. code-block:: python
  :caption: terminal

  AttributeError: module 'src.family_ties'
                  has no attribute 'Jane'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add an :ref:`object definition<how to make an object>` for ``Jane`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 22
    :emphasize-lines: 7

    class Smith(src.person.Person):

        def __init__(self, first_name):
            self.last_name = 'smith'


    class Jane(src.person.Person): pass

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               3 required positional arguments:
               'first_name', 'last_name', and 'sex'

  because this happens when ``jane = src.family_ties.Jane()`` runs

  .. code-block:: python

    jane = src.family_ties.Jane()
           Jane # has no __init__
           # call the parent of Jane (Person)
           Person.__init__()

* I add the :ref:`__init__ method<the constructor method>` to the :ref:`definition<how to make an object>` of ``Jane``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 7, 9-10

    class Jane(src.person.Person):

        def __init__(self):
            return None

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Jane' object
                    has no attribute 'first_name'

* I add a value for ``first_name`` to the :ref:`definition<how to make an object>`

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 4

    class Jane(src.person.Person):

        def __init__(self):
            self.first_name = 'jane'
            return None

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` for the value of the  ``last_name`` :ref:`attribute<what is an object attribute?>` of ``jane`` to :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 4

        def test_objects_w_more_than_one_parent(self):
            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError:
        'Jane' object has no attribute 'last_name'.
        Did you mean: 'first_name'?

* I add a value for ``last_name`` to ``Jane`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 5

    class Jane(src.person.Person):

        def __init__(self):
            self.first_name = 'jane'
            self.last_name = 'doe'
            return None

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to :ref:`test_objects_w_more_than_one_parent` to make sure ``Jane`` is a ``Doe``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 5-7

        def test_objects_w_more_than_one_parent(self):
            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.Jane'> is not
        a subclass of <class 'src.family_ties.Doe'>

* I change the parent of ``Jane`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 1

    class Jane(Doe):

        def __init__(self):
            self.first_name = 'jane'
            self.last_name = 'doe'
            return None

  the test passes.

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 28
    :emphasize-lines: 4-7

    class Jane(Doe):

        def __init__(self):
            super().__init__()
            # self.first_name = 'jane'
            # self.last_name = 'doe'
            # return None

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Doe.__init__() missing
               4 required positional arguments:
               'first_name', 'last_name', 'sex', and 'year_of_birth'

  because this happens when ``jane = src.family_ties.Jane()`` runs

  .. code-block:: python

    jane = src.family_ties.Jane()
           Jane.__init__()
               super().__init__()
           Doe.__init__()

* I add ``jane`` as the value for ``first_name`` in the call to the parent

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 28
    :emphasize-lines: 4

    class Jane(Doe):

        def __init__(self):
            super().__init__('jane')
            # self.first_name = 'jane'
            # self.last_name = 'doe'
            # return None

* I add values for ``last_name``, ``sex`` and ``year_of_birth``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 28
    :emphasize-lines: 4-9

    class Jane(Doe):

        def __init__(self):
            super().__init__(
                'jane',
                last_name='doe',
                sex='F',
                year_of_birth=1940
            )
            # self.first_name = 'jane'

  the test is green again because this happens when ``jane = src.family_ties.Jane()`` runs

  .. code-block:: python

    jane = src.family_ties.Jane()
           Jane.__init__()
               super().__init__(
                   'jane', last_name='doe',
                   sex='F', year_of_birth=1940,
               )
           Doe.__init__('jane', 'doe', 'F', 1940)
               super().__init__(
                   first_name, last_name, sex,
                   year_of_birth,
               )
           Person.__init__('jane', 'doe', 'F', 1940)
               self.first_name = 'jane'
               self.last_name = 'doe'
               self.sex = 'F'
               self.year_of_birth = 1940

----

* I add an :ref:`assertion<what is an assertion?>` for ``mary``, another instance of ``Jane`` to :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 9-10

        def test_objects_w_more_than_one_parent(self):
            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )

            mary = src.family_ties.Jane('mary')
            self.assertEqual(mary.first_name, 'mary')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Jane.__init__() takes 1
               positional argument but 2 were given

  because this happens when ``mary = src.family_ties.Jane('mary')`` runs

  .. code-block:: python

    mary = src.family_ties.Jane('mary')
           Jane.__init__('mary')

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` takes one :ref:`positional argument<test_positional_arguments>` (``self``) and it was :ref:`called<how to call a function with input>` with two (``self`` and ``'mary'``)

* I add ``first_name`` to the parentheses of the :ref:`__init__ method<the constructor method>` of ``Jane`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 3

    class Jane(Doe):

        def __init__(self, first_name):
            super().__init__(
                'jane',
                last_name='doe',
                sex='F',
                year_of_birth=1940,
            )
            # self.first_name = 'jane'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Jane.__init__() missing 1
               required positional argument: 'first_name'

  I broke the :ref:`assertion<what is an assertion?>` for ``jane`` because this happens when ``jane = src.family_ties.Jane()`` runs

  .. code-block:: python

    jane = src.family_ties.Jane()
           Jane.__init__()

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` takes two required :ref:`positional arguments<test_positional_arguments>` (``self`` and ``first_name``) and the :ref:`call<how to call a function with input>` only sends one (``self``).

* I add a :ref:`default value<test_optional_arguments>` to make ``first_name`` :ref:`optional<test_optional_arguments>`

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 3

    class Jane(Doe):

        def __init__(self, first_name='jane'):
            super().__init__(
                'jane',
                last_name='doe',
                sex='F',
                year_of_birth=1940,
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'jane' != 'mary'

  because this happens when ``mary = src.family_ties.Jane('mary')`` runs

  .. code-block:: python
    :emphasize-text: jane

    mary = src.family_ties.Jane('mary')
           Jane.__init__('mary')
               super().__init__(
                   'jane',
                   last_name='doe',
                   sex='F',
                   year_of_birth=1940,
               )
           Doe.__init__('jane', 'doe', 'F', 1940)
               super().__init__(
                   first_name, last_name, sex,
                   year_of_birth,
               )
           Person.__init__('jane')
               self.first_name = 'jane'
               self.last_name = 'doe'
               self.sex = 'F'
               self.year_of_birth = 1940

  The parent of ``Jane (Doe)`` gets :ref:`called<how to call a function with input>` with a different value for the ``first_name`` parameter.

* I change the :ref:`call<how to call a function with input>` to the `super built-in function`_ to use the name instead of a fixed value

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 5

    class Jane(Doe):

        def __init__(self, first_name='jane'):
            super().__init__(
                first_name,
                last_name='doe',
                sex='F',
                year_of_birth=1940,
            )
            # self.first_name = 'jane'
            # self.last_name = 'doe'
            # return None

  the test passes.

* I remove the commented lines

* I add an :ref:`assertion<what is an assertion?>` that will fail, for the last name of ``mary`` in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 106
    :emphasize-lines: 3

            mary = src.family_ties.Jane('mary')
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, mary.first_name)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'doe' != 'mary'

* I change the expectation to match reality

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 106
    :emphasize-lines: 3

            mary = src.family_ties.Jane('mary')
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, jane.last_name)


    # Exceptions seen

  the test passes because ``mary`` and ``jane`` are :ref:`instances<how to test if something is an instance>` of ``Jane``

----

* I add an :ref:`assertion<what is an assertion?>` for ``joe``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 2-3
    :emphasize-text: Joe

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')

            jane = src.family_ties.Jane()

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Joe'.
                    Did you mean: 'Doe'?

* I add an :ref:`object definition<how to make an object>` for ``Joe`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 28
    :emphasize-lines: 12

    class Jane(Doe):

        def __init__(self, first_name='jane'):
            super().__init__(
                first_name,
                last_name='doe',
                sex='F',
                year_of_birth=1940,
            )


    class Joe(src.person.Person): pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               3 required positional arguments:
               'first_name', 'last_name', and 'sex'

  because this happens when ``joe = src.family_ties.Joe()`` runs

  .. code-block:: python

    joe = src.family_ties.Joe()
          Person.__init__()

* I add the :ref:`__init__ method<the constructor method>` to ``Joe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 39
    :emphasize-lines: 1, 3-4

    class Joe(src.person.Person):

        def __init__(self):
            return None

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Joe' object
                    has no attribute 'first_name'

* I add ``self.first_name`` to ``Joe`` with a value

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 39
    :emphasize-lines: 4

    class Joe(src.person.Person):

        def __init__(self):
            self.first_name = 'joe'
            return None

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to :ref:`test_objects_w_more_than_one_parent` to make sure that ``joe`` is a ``Blow``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 4

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')
            self.assertEqual(joe.last_name, 'blow')

            jane = src.family_ties.Jane()

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError:
        'Joe' object has no attribute 'last_name'.
        Did you mean: 'first_name'?

* I add ``last_name`` to the :ref:`__init__ method<the constructor method>` of ``Joe`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 39
    :emphasize-lines: 5

    class Joe(src.person.Person):

        def __init__(self):
            self.first_name = 'joe'
            self.last_name = 'blow'
            return None

  the test passes. I cheated because I wrote the value I know for the ``last_name`` of ``Blow``, which means I need a better test.

* I add :ref:`assertIsSubclass<test_assertIs_subclass>` to :ref:`test_objects_w_more_than_one_parent` to make sure ``Joe`` is a :ref:`child (subclass)<how to test if something is a subclass>` of ``Blow``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 98
    :emphasize-lines: 5-7

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')
            self.assertEqual(joe.last_name, 'blow')
            self.assertIsSubclass(
                src.family_ties.Joe, src.family_ties.Blow
            )

            jane = src.family_ties.Jane()

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.Joe'> is
        not a subclass of <class 'src.family_ties.Blow'>

* I change the parent of ``Joe`` to ``Blow`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 39
    :emphasize-lines: 1

    class Joe(Blow):

        def __init__(self):
            self.first_name = 'joe'
            self.last_name = 'blow'
            return None

  the test passes.

* I no longer need ``self.last_name = 'blow'`` because it is a repetition. I add a :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 39
    :emphasize-lines: 3

    class Joe(Blow):

        def __init__(self):
            super().__init__('joe')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError:
        'Joe' object has no attribute 'first_name'.
        Did you mean: 'last_name'?

  because this happens when ``joe = src.family_ties.Joe()`` runs

  .. code-block:: python

    joe = src.family_ties.Joe()
          Joe.__init__()
              super().__init__('joe')
          Blow.__init__('joe')
              self.last_name = 'blow'

  there is no assignment of a value to the ``first_name`` :ref:`attribute<what is an object attribute?>` in ``Blow``.

* I add ``self.first_name`` to ``Blow``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 16
    :emphasize-lines: 4

    class Blow(src.person.Person):

        def __init__(self, first_name):
            self.first_name = first_name
            self.last_name = 'blow'


    class Smith(src.person.Person):

  the test passes because this happens when ``joe = src.family_ties.Joe()`` runs

  .. code-block:: python

    joe = src.family_ties.Joe()
          Joe.__init__()
              super().__init__('joe')
          Blow.__init__('joe')
              self.first_name = 'joe'
              self.last_name = 'blow'

----

* I change ``mary`` to be an :ref:`instance<how to test if something is an instance>` of ``Mary``, a :ref:`child (subclass)<how to test if something is a subclass>` of ``Jane`` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 106
    :emphasize-lines: 8

            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, jane.last_name)

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Mary'

* I add an :ref:`object definition<how to make an object>` for ``Mary`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 40
    :emphasize-lines: 7, 9-10

    class Joe(Blow):

        def __init__(self):
            super().__init__('joe')


    class Mary(Jane): pass

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: 'jane' != 'mary'

  because this happens when ``mary = src.family_ties.Mary()`` runs

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary # has no __init__
           # call the parent of Mary (Jane)
           Jane.__init__()
               # use the default value
               Jane.__init__(first_name='jane')
               super().__init__(
                   first_name, last_name='doe',
                   sex='F', year_of_birth=1940,
               )
           Doe.__init__('jane', 'doe', 'F', 1940)
               super().__init__(
                   first_name, last_name,
                   sex, year_of_birth,
               )
           Person.__init__('jane', 'doe', 'F', 1940)
               self.first_name = 'jane'
               self.last_name = 'doe'
               self.sex = 'F'
               self.year_of_birth = 1940

* I add the :ref:`__init__ method<the constructor method>` to ``Mary``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 46
    :emphasize-lines: 1, 3-4

    class Mary(Jane):

        def __init__(self):
            self.first_name = 'mary'

  the terminal_ shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError:
        'Mary' object has no attribute 'last_name'.
        Did you mean: 'first_name'?

  because this happens when ``mary = src.family_ties.Mary()`` runs

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary.__init__()
               self.first_name = 'mary'

* I add a value for ``last_name``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 46
    :emphasize-lines: 5

    class Mary(Jane):

        def __init__(self):
            self.first_name = 'mary'
            self.last_name = 'doe'

  the test passes. This is a repetition because

  - ``Mary`` is a ``Jane``
  - ``Jane`` is a ``Doe``
  - the ``last_name`` for ``Mary``, ``Jane`` and ``Doe`` is ``'doe'``

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ to remove the repetition

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 46
    :emphasize-lines: 4

    class Mary(Jane):

        def __init__(self):
            super().__init__('mary')

  the test is still green.

* ``Jane`` sends a value for ``last_name`` which is not necessary since ``Doe`` is the parent. I remove the value for ``last_name`` from ``Jane``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 29

    class Jane(Doe):

        def __init__(self, first_name='jane'):
            super().__init__(
                first_name,
                sex='F',
                year_of_birth=1940,
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Doe.__init__() missing
               1 required positional argument: 'last_name'

* I make ``last_name`` an :ref:`optional arguments<test_optional_arguments>` in ``Doe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 5

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name=None, sex,
                year_of_birth,
            ):
            super().__init__(
                first_name, last_name, sex,
                year_of_birth,
            )

  the terminal_ is my friend, and shows SyntaxError_

  .. code-block:: python
    :caption: terminal

    SyntaxError: parameter without a default
                 follows parameter with a default

* I add SyntaxError_ to the list of :ref:`Exceptions<how to raise an Exception>` seen, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 118
    :emphasize-lines: 7

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # ModuleNotFoundError
    # TypeError
    # SyntaxError

* I add :ref:`default values<test_optional_arguments>` for the other parameters in ``Doe``, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 5-6

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(
                first_name, last_name, sex,
                year_of_birth,
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: None != 'doe'

  I broke the test for ``jane`` that was passing before, because this now happens when ``jane = src.family_ties.Jane()`` runs

  .. code-block:: python

    jane = src.family_ties.Jane()
           Jane.__init__()
               # use the default value
               Jane.__init__(first_name='jane')
               super().__init__(
                  first_name,
                  sex='F',
                  year_of_birth=1940,
               )
           Doe.__init__(
               'jane', sex='F',
               year_of_birth=1940
           )
               # use the default value
               Doe.__init__(
                   'jane', last_name=None,
                   sex='F', year_of_birth=1940
               )
               super().__init__(
                   'jane', None, 'F', 1940
               )
           Person.__init__(
               'jane', None, 'F', 1940
           )
               self.first_name = 'jane'
               self.last_name = None
               self.sex = 'F'
               self.year_of_birth = 1940

* I change the value of ``last_name`` given in the :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 4
    :emphasize-lines: 9

    class Doe(src.person.Person):

        def __init__(
                self, first_name,
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(
                first_name, 'doe', sex,
                year_of_birth,
            )

  the test passes because this happens when ``mary = src.family_ties.Mary()`` runs

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary.__init__()
               super().__init__('mary')
           Jane.__init__()
               Jane.__init__(first_name='mary')
               super().__init__(
                  first_name,
                  sex='F',
                  year_of_birth=1940,
               )
           Doe.__init__(
               'mary', sex='F',
               year_of_birth=1940
           )
               # use the default value
               Doe.__init__(
                   'mary', last_name=None,
                   sex='F', year_of_birth=1940
               )
               super().__init__(
                   'mary', 'doe, 'F', 1940
               )
           Person.__init__(
               'mary', 'doe', 'F', 1940
           )
               self.first_name = 'mary'
               self.last_name = 'doe'
               self.sex = 'F'
               self.year_of_birth = 1940

  When ``Mary`` has ``Jane`` as a parent, an :ref:`instance<how to test if something is an instance>` of ``Mary`` has the values that

  - ``Jane`` sets for ``sex`` and ``year_of_birth``.
  - ``Doe`` sets for ``last_name``.

* I add a :ref:`call<how to call a function with input>` to the :ref:`assertNotIsSubclass method<test_assertNotIsSubclass>` to :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 113
    :emphasize-lines: 4-6

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, jane.last_name)
            self.assertNotIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.Mary'> is
        a subclass of <class 'src.family_ties.Jane'>

* I change :ref:`assertNotIsSubclass<test_assertNotIsSubclass>` to the :ref:`assertIsSubclass method<test_assertIs_subclass>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 113
    :emphasize-lines: 4

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, jane.last_name)
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )


    # Exceptions seen

  the test passes.

----

*********************************************************************************
what happens when a child has more than one parent?
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add an :ref:`assertion<what is an assertion>` to find out what happens if I make ``Joe`` and ``Jane`` both parents of ``Mary``

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 113
  :emphasize-lines: 7-9

          mary = src.family_ties.Mary()
          self.assertEqual(mary.first_name, 'mary')
          self.assertEqual(mary.last_name, jane.last_name)
          self.assertIsSubclass(
              src.family_ties.Mary, src.family_ties.Jane
          )
          self.assertIsSubclass(
              src.family_ties.Mary, src.family_ties.Joe
          )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: shell
  :caption: terminal

  AssertionError:
      <class 'src.family_ties.Mary'> is not
      a subclass of <class 'src.family_ties.Joe'>

because ``Mary`` is not a :ref:`child (subclass)<how to test if something is a subclass>` of ``Joe``.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add ``Joe`` as a parent of ``Mary`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 46
    :emphasize-lines: 1

    class Mary(Jane, Joe):

        def __init__(self):
            super().__init__('mary')

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Joe.__init__() takes 1
               positional argument but 5 were given

  because this happens when ``mary = src.family_ties.Mary()`` runs

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary.__init__()
               super().__init__('mary')
           Jane.__init__('mary')
               super().__init__(
                   first_name,
                   sex='F',
                   year_of_birth=1940,
               )
           Doe.__init__(
               'mary', sex='F',
               year_of_birth=1940
           )
               # use the default value
               Doe.__init__(
                   'mary', last_name=None,
                   sex='F', year_of_birth=1940
               )
               super().__init__(
                   'mary', 'doe, 'F', 1940
               )
               # call the next parent of Mary
           Joe.__init__('mary', 'doe', 'F', 1940)

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` of ``Joe`` only takes one :ref:`positional argument<test_positional_arguments>` (``self``) and it got called with five.

  Why did Python_ call ``Joe.__init__('mary', 'doe', 'F', 1940)`` for ``super().__init__('mary', 'doe, 'F', 1940)`` in ``Doe`` when its parent is ``src.person.Person`` not ``Joe``?

* I change the :ref:`__init__ method<the constructor method>` of ``Joe`` to take the same parameters as ``Doe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 40
    :emphasize-lines: 3-7

    class Joe(Blow):

        def __init__(
                self, first_name,
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__('joe')

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Joe.__init__() missing
               1 required positional argument: 'first_name'

* I add a :ref:`default value<test_optional_arguments>` for ``first_name``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 40
    :emphasize-lines: 4, 8

    class Joe(Blow):

        def __init__(
                self, first_name='joe',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(first_name)


    class Mary(Jane, Joe):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python

    AssertionError: 'blow' != 'doe'

  ``Mary`` now inherits ``last_name`` from ``Joe`` because this happens when ``mary = src.family_ties.Mary()`` runs

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary.__init__()
               super().__init__('mary')
           Jane.__init__('mary')
               super().__init__(
                   first_name,
                   sex='F',
                   year_of_birth=1940,
               )
           Doe.__init__(
               'mary', sex='F',
               year_of_birth=1940
           )
               # use the default value
               Doe.__init__(
                   'mary', last_name=None,
                   sex='F', year_of_birth=1940
               )
               super().__init__(
                   'mary', 'doe, 'F', 1940
               )
               # call the next parent of Mary
           Joe.__init__('mary', 'doe', 'F', 1940)
               super().__init__(first_name)
           Blow.__init__('mary')
               self.first_name = 'mary'
               self.last_name = 'blow'

  Why did Python_ call ``Joe.__init__('mary', 'doe', 'F', 1940)`` for ``super().__init__('mary', 'doe, 'F', 1940)`` in ``Doe`` when its parent is ``src.person.Person`` not ``Joe``?

* I change the expectation of the test in :ref:`test_objects_w_more_than_one_parent` for ``mary``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 113
    :emphasize-lines: 3

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, joe.last_name)
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Joe
            )

  the test passes.

  When ``Mary`` has ``Jane`` and ``Joe`` as parents, an :ref:`instance<how to test if something is an instance>` of ``Mary`` has the values that

  - ``Jane`` sets for ``sex`` and ``year_of_birth``.
  - ``Blow`` sets for ``last_name``.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add an :ref:`assertion<what is an assertion?>` to show the `Method Resolution Order`_ for ``src.family_ties.Mary``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 119
    :emphasize-lines: 4-7

            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Joe
            )
            self.assertEqual(
                src.family_ties.Mary.__mro__,
                ()
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Mary'>,
        <class 's[158 chars]ct'>
    ) != ()

* I change the expectation to match

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 122
    :emphasize-lines: 3-11

            self.assertEqual(
                src.family_ties.Mary.__mro__,
                (
                    src.family_ties.Mary,
                    src.family_ties.Jane,
                    src.family_ties.Doe,
                    src.family_ties.Joe,
                    src.family_ties.Blow,
                    src.person.Person,
                    object,
                )
            )


    # Exceptions seen

  the test passes.

Python_ :ref:`calls<how to call a function with input?>` ``Joe`` after ``Doe`` instead of :ref:`Person<add Person object>` because ``Doe`` and ``Blow`` are both :ref:`children (subclasses)<how to test if something is a subclass>` of :ref:`Person<add Person object>`, this avoids :ref:`calling<how to call a function with input?>` :ref:`Person<add Person object>` and :ref:`object<what is an object?>` twice

.. code-block:: python

    src.family_ties.Mary,
    src.family_ties.Jane,
    src.family_ties.Doe,
    src.person.Person
    object
    src.family_ties.Joe,
    src.family_ties.Blow,
    src.person.Person,
    object,

Which leads us to the :ref:`diamond problem<diamonds are forever>`.

----

*********************************************************************************
diamonds are forever
*********************************************************************************

How does the order of the parents affect the child?

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add an :ref:`assertion<what is an assertion?>`

.. code-block:: python
  :caption: family_ties/tests/test_family_ties.py
  :lineno-start: 122
  :emphasize-lines: 14-15

          self.assertEqual(
              src.family_ties.Mary.__mro__,
              (
                  src.family_ties.Mary,
                  src.family_ties.Jane,
                  src.family_ties.Doe,
                  src.family_ties.Joe,
                  src.family_ties.Blow,
                  src.person.Person,
                  object,
              )
          )

          martha = src.family_ties.Martha()
          self.assertEqual(martha.first_name, 'martha')


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

.. code-block:: python
  :caption: terminal

  AttributeError: module 'src.family_ties'
                  has no attribute 'Martha'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add an :ref:`object<what is an object?>` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 50
    :emphasize-lines: 7

    class Mary(Jane, Joe):

        def __init__(self):
            super().__init__('mary')


    class Martha(object): pass

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Martha' object has no attribute 'first_name'

* I add an :ref:`object attribute<what is an object attribute?>` for ``first_name``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 56
    :emphasize-lines: 7

    class Martha(object):

        first_name = 'martha'

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I add :ref:`assertIsSubclass<test_assertIs_subclass>` in :ref:`test_objects_w_more_than_one_parent`, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: person/tests/person/test_person.py
    :lineno-start: 135
    :emphasize-lines: 3-5

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: <class 'src.family_ties.Martha'>
                    is not a subclass of
                    <class 'src.family_ties.Joe'>

* I add ``Joe`` as a parent of ``Mary`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 56
    :emphasize-lines: 1

    class Martha(Joe):

        first_name = 'martha'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python

    AssertionError: 'joe' != 'martha'

  because this happens when ``martha = src.family_ties.Martha()`` runs

  .. code-block:: python

    martha = src.family_ties.Martha()
            # use the default value
             Joe.__init__(
                 first_name='joe',
                 last_name=None, sex=None,
                 year_of_birth=None,
             )
                 super().__init__(first_name)
             Blow.__init__('joe')
                 self.first_name = 'joe'
                 self.last_name = 'blow'

* I change ``last_name`` from an :ref:`object attribute<what is an object attribute?>` to an :ref:`instance attribute<what is an object attribute?>` with the :ref:`__init__ method<the constructor method>` in ``Martha``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 56
    :emphasize-lines: 1

    class Martha(Joe):

        def __init__(self):
            self.first_name = 'martha'

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the value of an :ref:`instance<how to test if something is an instance>` of ``Martha``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: person/tests/person/test_person.py
    :lineno-start: 135
    :emphasize-lines: 3

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, joe.last_name)
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'Martha' object
                    has no attribute 'last_name'.
                    Did you mean: 'first_name'?

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ in ``Martha`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 56
    :emphasize-lines: 4

    class Martha(Joe):

        def __init__(self):
            super().__init__('martha')

  the test passes.

* I add :ref:`assertIsSubclass<test_assertIs_subclass>` to :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: person/tests/person/test_person.py
    :lineno-start: 135
    :emphasize-lines: 7-9

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, joe.last_name)
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Jane
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: <class 'src.family_ties.Martha'>
                    is not a subclass of
                    <class 'src.family_ties.Jane'>

* I add ``Jane`` as a parent of ``Martha`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 56
    :emphasize-lines: 1

    class Martha(Joe, Jane):

        def __init__(self):
            super().__init__('martha')

  the test passes.

  When ``Mary`` has ``Jane`` and ``Joe`` as parents, an :ref:`instance<how to test if something is an instance>` of ``Mary`` has the values that

  - ``Jane`` sets for ``sex`` and ``year_of_birth``.
  - ``Blow`` sets for ``last_name``.

  When ``Martha`` has ``Joe`` and ``Jane`` as parents, an :ref:`instance<how to test if something is an instance>` of ``Martha`` has the values that

  - ``Jane`` sets for ``sex`` and ``year_of_birth``.
  - ``Blow`` sets for ``last_name``.

  it looks like the order of the parents does not matter, why?

* I add an :ref:`assertion<what is an assertion?>` for the MRO_ of ``Martha``, in ``tests/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/tests/person/test_person.py
    :lineno-start: 141
    :emphasize-lines: 4-7

            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Jane
            )
            self.assertEqual(
                src.family_ties.Martha.__mro__,
                ()
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Martha'>,
        <class [160 chars]ct'>
    ) != ()

* I add the expectation

  .. code-block:: python
    :caption: person/tests/person/test_person.py
    :lineno-start: 144
    :emphasize-lines: 3-11

            self.assertEqual(
                src.family_ties.Martha.__mro__,
                (
                    src.family_ties.Martha,
                    src.family_ties.Joe,
                    src.family_ties.Blow,
                    src.family_ties.Jane,
                    src.family_ties.Doe,
                    src.person.Person,
                    object,
                )
            )


    # Exceptions seen

  the test passes. This shows that the order the parents are given affects the `Method Resolution Order`_.

  ====================  ======================
  Jane, Joe             Joe, Jane
  ====================  ======================
  src.family_ties.Mary  src.family_ties.Martha
  src.family_ties.Jane  src.family_ties.Joe
  src.family_ties.Doe   src.family_ties.Blow
  src.family_ties.Joe   src.family_ties.Jane
  src.family_ties.Blow  src.family_ties.Doe
  src.person.Person     src.person.Person
  object                object
  ====================  ======================

  Python_ goes through the first given parent until it reaches a common ancestor then goes to the next parent until it reaches the common ancestor without :ref:`calling<how to call a function with input>` that ancestor more than once.

----

* I add an :ref:`assertion<what is an assertion?>` for a new :ref:`attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 106
    :emphasize-lines: 4

            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertEqual(jane.eye_color, 'green')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Jane' object
                    has no attribute 'eye_color'

* I add an :ref:`object attribute<what is an object attribute?>` to ``Jane`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 30
    :emphasize-lines: 9

    class Jane(Doe):

        def __init__(self, first_name='jane'):
            super().__init__(
                first_name,
                sex='F',
                year_of_birth=1940,
            )
            self.eye_color = 'green'


    class Joe(Blow):

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``mary`` in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 114
    :emphasize-lines: 4

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, joe.last_name)
            self.assertEqual(mary.eye_color, 'brown')
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'green' != 'brown

  because ``Mary`` :ref:`inherits<test_dir_object>` the ``eye_color`` :ref:`attribute<what is an object attribute?>` from ``Jane``.

* I change the expectation

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 114
    :emphasize-lines: 4

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, joe.last_name)
            self.assertEqual(mary.eye_color, jane.eye_color)
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``eye_color`` :ref:`attribute<what is a class attribute?>` of ``martha``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 137
    :emphasize-lines: 4

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, joe.last_name)
            self.assertEqual(martha.eye_color, jane.eye_color)
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Martha' object
                    has no attribute 'eye_color'

  - ``Mary`` and ``Martha`` both have ``Jane`` and ``Joe`` as parents
  - why do :ref:`instances<how to test if something is an instance>` of ``Mary`` whose parents are ``Jane, Joe`` :ref:`inherit<what is an object?>` the ``eye_color`` :ref:`attribute<what is a class attribute?>` of ``Jane``?
  - why do :ref:`instances<how to test if something is an instance>` of ``Martha`` whose parents are ``Joe, Jane`` not :ref:`inherit<what is an object?>` the ``eye_color`` :ref:`attribute<what is a class attribute?>` of ``Jane``?

* I add the ``eye_color`` :ref:`object attribute<what is an object attribute?>` to ``Joe``, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 41
    :emphasize-lines: 9

    class Joe(Blow):

        def __init__(
                self, first_name='joe',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(first_name)
            self.eye_color = 'blue'


    class Mary(Jane, Joe):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blue' != 'green'

* I change the expectation of the :ref:`assertion<what is an assertion?>` for ``martha.eye_color`` in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 137
    :emphasize-lines: 4

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, joe.last_name)
            self.assertEqual(martha.eye_color, joe.eye_color)
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )

  the test passes.

  The order of the parents matters.

  - If the order is ``(Jane, Joe)`` then :ref:`instances<how to test if something is an instance>`  of ``Mary`` get the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``Jane``.
  - If the order is ``(Joe, Jane)`` then :ref:`instances<how to test if something is an instance>` of ``Martha`` get the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``Joe``.
  - If the order of the parents matters, why do :ref:`instances<how to test if something is an instance>` of ``Martha`` and ``Mary`` both :ref:`inherit<what is an object>` the value of the ``last_name`` of ``Joe`` which comes from ``Blow``?

----

* I add ``john``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 106
    :emphasize-lines: 9-10

            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertEqual(jane.eye_color, 'green')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')

            mary = src.family_ties.Mary()

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'John'

* I add an :ref:`object definition<how to make an object>` for ``John`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 58
    :emphasize-lines: 7

    class Martha(Joe, Jane):

        def __init__(self):
            super().__init__('martha')


    class John(src.person.Person): pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               3 required positional arguments:
               'first_name', 'last_name', and 'sex'

* I add the :ref:`__init__ method<the constructor method>` to ``John``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 64
    :emphasize-lines: 1, 3-4

    class John(src.person.Person):

        def __init__(self):
            self.first_name = 'john'

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` to make sure that ``John`` is a :ref:`child (subclass)<how to test if something is a subclass>` of ``Smith``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 114
    :emphasize-lines: 3-5

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')
            self.assertIsSubclass(
                src.family_ties.John, src.family_ties.Smith
            )

            mary = src.family_ties.Mary()

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError:
        <class 'src.family_ties.John'> is
        a subclass of <class 'src.family_ties.Smith'>

  I will not cheat this time by just typing the value for ``last_name``.

* I change the parent of ``John`` to ``Smith`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 64
    :emphasize-lines: 1

    class John(Smith):

        def __init__(self):
            self.first_name = 'john'

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``last_name`` :ref:`attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 114
    :emphasize-lines: 3

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')
            self.assertEqual(john.last_name, 'smith')
            self.assertIsSubclass(
                src.family_ties.John, src.family_ties.Smith
            )

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'John' object
                    has no attribute 'last_name'.
                    Did you mean: 'first_name'?

* I add an :ref:`instance attribute<what is an object attribute?>` for ``last_name`` to ``John`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 64
    :emphasize-lines: 5

    class John(Smith):

        def __init__(self):
            self.first_name = 'john'
            self.last_name = 'smith'

  the test passes. This is a repetition because

  - ``John`` is a ``Smith``
  - the ``last_name`` :ref:`attribute<what is an object attribute?>` of :ref:`instances<how to test if something is an instance>` of ``Smith`` is ``'smith'``

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ so :ref:`instances<how to test if something is an instance>` of ``John`` can inherit the ``last_name`` :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 64
    :emphasize-lines: 4

    class John(Smith):

        def __init__(self):
            super().__init__('john')

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'John' object
                    has no attribute 'first_name'.
                    Did you mean: 'last_name'?

* I add the ``first_name`` :ref:`attribute<what is an object attribute?>` to ``Smith``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 24
    :emphasize-lines: 4

    class Smith(src.person.Person):

        def __init__(self, first_name):
            self.first_name = first_name
            self.last_name = 'smith'

----

* I add ``lil``, an :ref:`instance<how to test if something is an instance>` of a :ref:`child (subclass)<how to test if something is a subclass>` of ``John`` to :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 154
    :emphasize-lines: 14-17

            self.assertEqual(
                src.family_ties.Martha.__mro__,
                (
                    src.family_ties.Martha,
                    src.family_ties.Joe,
                    src.family_ties.Blow,
                    src.family_ties.Jane,
                    src.family_ties.Doe,
                    src.person.Person,
                    object,
                )
            )

            lil = src.family_ties.Lil()
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Lil'

* I add an :ref:`object definition<how to make an object>` for ``Lil`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 65
    :emphasize-lines: 7

    class John(Smith):

        def __init__(self):
            super().__init__('john')


    class Lil(John): pass

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``Mary`` as a parent of ``Lil``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 167
    :emphasize-lines: 5-7

            lil = src.family_ties.Lil()
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.Mary
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: <class 'src.family_ties.Lil'> is not
                    a subclass of <class 'src.family_ties.Mary'>

* I add ``Mary`` as a parent of ``Lil`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 71
    :emphasize-lines: 1

    class Lil(John, Mary): pass

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the `Method Resolution Order`_ of ``Lil``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 167
    :emphasize-lines: 8-11

            lil = src.family_ties.Lil()
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.Mary
            )
            self.assertEqual(
                src.family_ties.Lil.__mro__,
                ()
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Lil'>,
        <class 'sr[254 chars]ct'>
    ) != ()

* I change the expectation to match

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 174
    :emphasize-lines: 3-14

            self.assertEqual(
                src.family_ties.Lil.__mro__,
                (
                    src.family_ties.Lil,
                    src.family_ties.John,
                    src.family_ties.Smith,
                    src.family_ties.Mary,
                    src.family_ties.Jane,
                    src.family_ties.Doe,
                    src.family_ties.Joe,
                    src.family_ties.Blow,
                    src.person.Person,
                    object,
                )
            )


    # Exceptions seen

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``first_name`` :ref:`attribute<what is an object attribute?>` of ``lil``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 184
    :emphasize-lines: 6

                    src.family_ties.Blow,
                    src.person.Person,
                    object,
                )
            )
            self.assertEqual(lil.first_name, 'lil')


    # Exceptions seen

  the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'john' != 'lil'

* I add the :ref:`__init__ method<the constructor method>` with a value for the ``first_name`` :ref:`attribute<what is an object attribute?>` of ``Lil`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 71
    :emphasize-lines: 4

    class Lil(John, Mary):

        def __init__(self):
            self.first_name = 'lil'

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``last_name`` :ref:`attribute<what is an attribute?>` of ``lil``, in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 2

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'Lil' object
                    has no attribute 'last_name'.
                    Did you mean: 'first_name'?

* I add a value for ``last_name`` to ``Lil`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 71
    :emphasize-lines: 5

    class Lil(John, Mary):

        def __init__(self):
            self.first_name = 'lil'
            self.last_name = 'smith'

  the test passes. This is a repetition, and a problem if the value of the ``last_name`` :ref:`attribute<what is an object attribute?>` of the parent changes.

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ to remove the repetition

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 50
    :emphasize-lines: 6-8

    class Lil(John, Mary):

        def __init__(self):
            super().__init__('lil')

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: John.__init__() takes 1
               positional argument but 2 were given

  because the :ref:`__init__ method<the constructor method>` of ``John`` takes one :ref:`positional argument<test_positional_arguments>` (``self``) and it was :ref:`called<how to call a function with input>` with two (``self`` and ``'lil'``)

* I change the :ref:`__init__ method<the constructor method>` in ``John`` to take in a parameter for ``first_name`` with a :ref:`default value<test_optional_arguments>` to make it optional

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 65
    :emphasize-lines: 3-4

    class John(Smith):

        def __init__(self, first_name='john'):
            super().__init__(first_name)


    class Lil(John, Mary):

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``lil``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 3

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            self.assertEqual(lil.eye_color, 'brown')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'Lil' object
                    has no attribute 'eye_color'

  why does ``Lil`` not :ref:`inherit<what is an object?>` the ``eye_color`` :ref:`attribute<what is an object attribute?>` from ``Jane`` or ``Joe`` that are parents of ``Mary``, the parent of ``Lil``? Because this happens when ``src.family_ties.Lil()`` runs

  .. code-block:: python

    src.family_ties.Lil()
        Lil.__init__()
            super().__init__('lil')
        John.__init__('lil')
            super().__init__('lil')
        Smith.__init__('lil')
            self.first_name = 'lil'
            self.last_name = 'smith'

  ``Mary.__init__`` does not get :ref:`called<how to call a function with input>`

* I comment out the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 3

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            # self.assertEqual(lil.eye_color, 'brown')


    # Exceptions seen

----

* I add ``big``, an :ref:`instance<how to test if something is an instance>` of a :ref:`child (subclass)<how to test if something is a subclass>` of ``Mary``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 5-8

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            # self.assertEqual(lil.eye_color, 'brown')

            big = src.family_ties.Big()
            self.assertIsSubclass(
                src.family_ties.Big, src.family_ties.Mary
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: module 'src.family_ties'
                    has no attribute 'Big'

* I add an :ref:`object definition<how to make an object>` for ``Big`` to ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 71
    :emphasize-lines: 7

    class Lil(John, Mary):

        def __init__(self):
            super().__init__('lil')


    class Big(Mary): pass

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``John`` as a parent of ``Big``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 193
    :emphasize-lines: 5-7

            big = src.family_ties.Big()
            self.assertIsSubclass(
                src.family_ties.Big, src.family_ties.Mary
            )
            self.assertIsSubclass(
                src.family_ties.Big, src.family_ties.John
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: <class 'src.family_ties.Big'> is not
                    a subclass of <class 'src.family_ties.John'>

* I add ``John`` as a parent of ``Big`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 77
    :emphasize-lines: 1

    class Big(Mary, John): pass

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the `Method Resolution Order`_ of ``Big``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 197
    :emphasize-lines: 4-7

            self.assertIsSubclass(
                src.family_ties.Big, src.family_ties.John
            )
            self.assertEqual(
                src.family_ties.Big.__mro__,
                ()
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: shell
    :caption: terminal

    AssertionError: Tuples differ: (
        <class 'src.family_ties.Big'>,
        <class 'sr[254 chars]ct'>
    ) != ()

* I change the expectation to match

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 174
    :emphasize-lines: 3-14

            self.assertEqual(
                src.family_ties.Big.__mro__,
                (
                    src.family_ties.Big,
                    src.family_ties.Mary,
                    src.family_ties.Jane,
                    src.family_ties.Doe,
                    src.family_ties.Joe,
                    src.family_ties.Blow,
                    src.family_ties.John,
                    src.family_ties.Smith,
                    src.person.Person,
                    object,
                )
            )


    # Exceptions seen

  the test passes.

  Compare the :ref:`Method Resolution Order`_ for ``Big`` whose parents are ``Mary, John`` with ``Lil`` whose parents are ``John, Mary``

  ======================  ======================
  Mary, John              John, Mary
  ======================  ======================
  src.family_ties.Big     src.family_ties.Lil
  src.family_ties.Mary    src.family_ties.John
  src.family_ties.Jane    src.family_ties.Smith
  src.family_ties.Doe     src.family_ties.Mary
  src.family_ties.Joe     src.family_ties.Jane
  src.family_ties.Blow    src.family_ties.Doe
  src.family_ties.John    src.family_ties.Joe
  src.family_ties.Smith   src.family_ties.Blow
  src.person.Person       src.person.Person
  object                  object
  ======================  ======================

* I add an :ref:`assertion<what is an assertion?>` for the ``first_name`` :ref:`attribute<what is an object attribute?>` of ``big``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 210
    :emphasize-lines: 6

                    src.family_ties.Smith,
                    src.person.Person,
                    object,
                )
            )
            self.assertEqual(big.first_name, 'big')


    # Exceptions seen

  the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'mary' != 'big'

* I add the :ref:`__init__ method<the constructor method>` with a value for the ``first_name`` :ref:`attribute<what is an object attribute?>` of ``Big`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 77
    :emphasize-lines: 4

    class Big(Mary, John):

          def __init__(self):
              self.first_name = 'big'

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for the ``last_name`` :ref:`attribute<what is an attribute?>` of ``big``, in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 215
    :emphasize-lines: 2

            self.assertEqual(big.first_name, 'big')
            self.assertEqual(big.last_name, john.last_name)


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: 'Big' object
                    has no attribute 'last_name'.
                    Did you mean: 'first_name'?

* I add a value for ``last_name`` to ``Big`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 77
    :emphasize-lines: 5

    class Big(Mary, John):

          def __init__(self):
              self.first_name = 'big'
              self.last_name = 'smith'

  the test passes.

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 50
    :emphasize-lines: 6-8

    class Big(Mary, John):

          def __init__(self):
              super().__init__('big')

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Mary.__init__() takes 1
               positional argument but 2 were given

* I change the :ref:`__init__ method<the constructor method>` in ``Mary`` to take in a parameter for ``first_name`` with a :ref:`default value<test_optional_arguments>` to make it :ref:`optional<test_optional_arguments>`

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 53
    :emphasize-lines: 3-4

    class Mary(Jane, Joe):

        def __init__(self, first_name='mary'):
            super().__init__(first_name)


    class Martha(Joe, Jane):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blow' != 'smith'

  because ``Big`` :ref:`inherits<test_dir_object>` the value of the ``last_name`` :ref:`attribute<what is an object attribute?>` from ``Blow``. Why does it not :ref:`inherit<test_dir_object>` it from ``Smith``? Because this happens when ``big = src.family_ties.Big()`` runs

  .. code-block:: python

    big = src.family_ties.Big()
              super().__init__('big')
          Mary.__init__('big')
              super().__init__(first_name)
          Jane.__init__('big')
              super().__init__(
                  'big',
                  sex='F',
                  year_of_birth=1940,
              )
          Doe.__init__(
              'big', last_name=None,
              sex='F', year_of_birth=1940,
          )
              super().__init__(
                  'big', 'doe', 'F', 1940,
              )
          Joe.__init__('big', 'doe', 'F', 1940)
              super().__init__('big')
              self.eye_color = 'bluw'
          Blow.__init__('big')
              self.first_name = first_name
              self.last_name = 'blow' <>

  ``John.__init__`` does not get :ref:`called<how to call a function with input>`

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ in ``Blow``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 17
    :emphasize-lines: 4-6

    class Blow(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name, last_name='blow'
            )


    class Smith(src.person.Person):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: Person.__init__() missing
               1 required positional argument: 'sex

* I change the :ref:`__init__ method<the constructor method>` of ``Blow`` to match ``Doe``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 17
    :emphasize-lines: 4-6

    class Blow(src.person.Person):

        def __init__(
                self, first_name,
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(
                first_name, 'blow', sex,
                year_of_birth,
            )


    class Smith(src.person.Person):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    FAILED ...test_objects_w_more_than_one_parent -
        TypeError: 'None' is not an integer
    FAILED ...test_objects_w_one_parent -
        TypeError: 'None' is not an integer

* I change the :ref:`default value<test_optional_arguments>` for the ``year_of_birth`` parameter of ``Blow``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 17
    :emphasize-lines: 4

    class Blow(src.person.Person):

        def __init__(
                self, first_name,
                last_name=None, sex=None,
                year_of_birth=1911,
            ):
            super().__init__(
                first_name, 'blow', sex,
                year_of_birth,
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python

    TypeError: Jane.__init__() takes
               from 1 to 2 positional arguments
               but 5 were given

  because this now happens when ``src.family_ties.Martha()`` runs

  .. code-block:: python

    src.family_ties.Martha()
        Martha.__init__()
            super().__init__('martha')
        Joe.__init__(
            'martha', last_name=None,
            sex=None, year_of_birth=None,
        )
            super().__init__(first_name)
            self.eye_color = 'blue'
        Blow.__init__(
            'martha', last_name=None,
            sex=None, year_of_birth=1911,
        )
            super().__init__(
                first_name, 'blow',
                sex, year_of_birth
            )
        Jane.__init__(
            'martha', 'blow', None, 1911
        )

  which raises :ref:`TypeError<what causes TypeError?>`

* I change the :ref:`__init__ method<the constructor method>` of ``Jane`` to match the :ref:`__init__ method<the constructor method>` of ``src.person.Person`` for cases like this where the next parent in the `Method Resolution Order`_ could be ``src.person.Person`` or ``Jane``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 37
    :emphasize-lines: 4

    class Jane(Doe):

        def __init__(
                self, first_name='jane',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(
                first_name,
                sex='F',
                year_of_birth=1940,
            )
            self.eye_color = 'green'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'doe' != 'blow'

  for the value of the ``last_name`` :ref:`attribute<what is an object attribute?>` of an :ref:`instance<how to test if something is an instance>` of ``Martha``.

* I change the expectation of the :ref:`assertion<what is an assertion?>` for the value ``last_name`` :ref:`attribute<what is an object attribute?>` of an :ref:`instance<how to test if something is an instance>` of ``Martha``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 144
    :emphasize-lines: 3

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, jane.last_name)
            self.assertEqual(martha.eye_color, joe.eye_color)

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal_

    TypeError: John.__init__() takes
               from 1 to 2 positional arguments
               but 5 were given

  because this now happens when ``src.family_ties.Big()`` runs

  .. code-block:: python

    src.family_ties.Big()
            super().__init__('big')
        Mary.__init__('big')
            super().__init__(first_name)
        Jane.__init__('big')
            super().__init__(
                'big', sex='F',
                year_of_birth=1940,
            )
        Doe.__init__(
            'big', last_name=None,
            sex=None, year_of_birth=None,
        )
            super().__init__(
                first_name, 'doe',
                sex, year_of_birth
            )
        Joe.__init__(
            'big', 'doe',
            sex=None, year_of_birth=None,
        )
            super().__init__('big')
            self.eye_color = 'blue'
        Blow.__init__(
            'big', last_name=None,
            sex=None, year_of_birth=1911,
        )
            super().__init__(
                first_name, 'blow',
                sex, year_of_birth,
            )
        John.__init__(
            'big', 'blow', None, 1911,
        )

  which causes :ref:`TypeError<what causes TypeError?>`

* I change the :ref:`__init__ method<the constructor method>` of ``John`` to match the :ref:`__init__ method<the constructor method>` of ``src.person.Person`` for cases like this where the next parent in the `Method Resolution Order`_ could be ``src.person.Person`` or ``John``, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 75
    :emphasize-lines: 3-7

    class John(Smith):

        def __init__(
                self, first_name='john',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(first_name)


    class Lil(John, Mary):

  the test passes.

----

The order of the parent matters

When an :ref:`object<what is an object?>` has ``Jane, Joe`` as parents, its :ref:`instances<how to test if something is an instance>` have the values that

- ``Blow`` sets for ``last_name`` because of ``Joe``.
- ``Jane`` sets for ``eye_color``. Why not the value set by ``Joe`` for ``eye_color``?

When an :ref:`object<what is an object?>` has ``Joe, Jane`` as parents, its :ref:`instance<how to test if something is an instance>` have the values that

- ``Doe`` sets for ``last_name`` because of ``Jane``.
- ``Joe`` sets for ``eye_color``. Why not the value set by ``Jane`` for ``eye_color``?

When an :ref:`object<what is an object?>` has ``John, Mary`` as parents, its :ref:`instance<how to test if something is an instance>` have the values that ``Smith`` sets for ``last_name`` because of ``John``. What value does it get for the ``eye_color`` :ref:`attribute?<what is an object attribute?>`

When an :ref:`object<what is an object?>` has ``Mary, John`` as parents, its :ref:`instance<how to test if something is an instance>` have the values that ``Smith`` sets for ``last_name`` because of ``John``. Why does it not get the value for the ``last_name`` :ref:`attribute<what is an object attribute?>` of ``Doe`` through ``Jane``? What value does it get for the ``eye_color`` :ref:`attribute?<what is an object attribute?>`

* I remove the comment from the :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``lil``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 3

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            self.assertEqual(lil.eye_color, 'brown')

            big = src.family_ties.Big()

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python

    AttributeError: 'Lil' object
                    has no attribute 'eye_color'

  because this happens when ``src.family_ties.Lil()`` runs

  .. code-block:: python

    src.family_ties.Lil()
            super().__init__('lil')
        John.__init__(
            'lil', last_name=None,
            sex=None, year_of_birth=None
        )
            super().__init__('lil')
        Smith.__init__()
            self.first_name = 'lil'
            self.last_name = 'smith'

  None of the other parents get :ref:`called<how to call a function with input>`

* I add :ref:`assertRaises<another way to test if an Exception is raised>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 189
    :emphasize-lines: 4-5

            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)

            with self.assertRaises(AttributeError):
                lil.eye_color

            big = src.family_ties.Big()

  the test passes. The order of the parents matters.

* I add an :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``big``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 217
    :emphasize-lines: 3

            self.assertEqual(big.first_name, 'big')
            self.assertEqual(big.last_name, john.last_name)
            self.assertEqual(big.eye_color, 'red')


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'green' != 'red'

  Why does ``Big`` :ref:`inherit<what is an object?>` the ``eye_color`` :ref:`attribute<what is an object attribute?>` from ``Jane``, one parent of ``Mary`` and not ``Joe`` the other parent of ``Mary``, one of the parents of ``Big``? Because this happens when ``src.family_ties.Big()`` runs

  .. code-block:: python

    src.family_ties.Big()
            super().__init__('big')
        Mary.__init__('big')
            super().__init__(first_name)
        Jane.__init__('big')
            super().__init__(
                'big', sex='F',
                year_of_birth=1940,
            )
            self.eye_color = 'green'
        Doe.__init__(
            'big', last_name=None,
            sex='F', year_of_birth=1940,
        )
            super().__init__(
                first_name, 'blow',
                sex, year_of_birth,
            )
        Joe.__init__(
            'big', 'blow', 'F', 1940
        )
            super().__init__('big')
        Blow.__init__(
            'big', last_name=None,
            sex=None, year_of_birth=1911
        )
            super().__init__(
                first_name, 'blow',
                sex, year_of_birth,
            )
        John.__init__(
            'big', 'blow',
            sex=None, year_of_birth=1911,
        )
            super().__init__(first_name)
        Smith.__init__('big')
            self.first_name = first_name
            self.last_name = 'smith'

* I change the expectation of the :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``big``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 217
    :emphasize-lines: 3

            self.assertEqual(big.first_name, 'big')
            self.assertEqual(big.last_name, john.last_name)
            self.assertEqual(big.eye_color, jane.eye_color)


    # Exceptions seen

  the test passes.

* I set the value for the ``eye_color`` :ref:`attribute<what is an object attribute?>` in ``Joe`` before the :ref:`call<how to call a function with input>` to the `super built-in function`_, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: family_ties/src/family_ties/__init__.py
    :lineno-start: 52
    :emphasize-lines: 8

    class Joe(Blow):

        def __init__(
                self, first_name='joe',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            self.eye_color = 'blue'
            super().__init__(first_name)


    class Mary(Jane, Joe):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python

    AssertionError: 'green' != 'blue'

* I change the expectation of the :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``martha``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 144
    :emphasize-lines: 4

            martha = src.family_ties.Martha()
            self.assertEqual(martha.first_name, 'martha')
            self.assertEqual(martha.last_name, jane.last_name)
            self.assertEqual(martha.eye_color, jane.eye_color)
            self.assertIsSubclass(
                src.family_ties.Martha, src.family_ties.Joe
            )

  the test passes. Placing :ref:`attributes<what is an object attribute?>` before or after the `super built-in function`_ has an effect on the :ref:`objects<what is an object?>` that :ref:`inherit<test_dir_object>` from it.

* I set the value for the ``eye_color`` :ref:`attribute<what is an object attribute?>` in ``Jane`` before the :ref:`call<how to call a function with input>` to the `super built-in function`_, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: family_ties/src/family_ties/__init__.py
    :lineno-start: 52
    :emphasize-lines: 8

    class Jane(Doe):

        def __init__(
                self, first_name='jane',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            self.eye_color = 'green'
            super().__init__(
                first_name,
                sex='F',
                year_of_birth=1940,
            )


    class Joe(Blow):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blue' != 'green'

* I change the expectation of the :ref:`assertion<what is an assertion?>` for the value of the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``mary``, in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 144
    :emphasize-lines: 4

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, joe.last_name)
            self.assertEqual(mary.eye_color, joe.eye_color)
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blue' != 'green'

* I change the expectation of the :ref:`assertion<what is an assertion?>` for the value fo the ``eye_color`` :ref:`attribute<what is an object attribute?>` of ``big``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 217
    :emphasize-lines: 3

            self.assertEqual(big.first_name, 'big')
            self.assertEqual(big.last_name, john.last_name)
            self.assertEqual(big.eye_color, joe.eye_color)


    # Exceptions seen

  the test passes. :ref:`Instances<how to test if something is an instance>` of ``Lil`` still do not :ref:`inherit<test_dir_object>` the ``eye_color`` :ref:`attribute<what is an object attribute?>` even though :ref:`instances<how to test if something is an instance>` two of its ancestors ``Jane`` and ``Joe`` do.

----

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ in ``Smith``, in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: family_ties/src/family_ties/__init__.py
    :lineno-start: 30
    :emphasize-lines: 4-6

    class Smith(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name, last_name='smith',
            )


    class Jane(Doe):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: Person.__init__() missing
               1 required positional argument: 'sex'

* I add ``sex`` with a value to the :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: family_ties/src/family_ties/__init__.py
    :lineno-start: 30
    :emphasize-lines: 6

    class Smith(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name, last_name='smith',
                sex='M',
            )

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: 'None' is not an integer

* I add ``year_of_birth`` with a value to the :ref:`call<how to call a function with input>` to the `super built-in function`_

  .. code-block:: python
    :caption: family_ties/src/family_ties/__init__.py
    :lineno-start: 30
    :emphasize-lines: 6

    class Smith(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name, last_name='smith',
                sex='M', year_of_birth=1915,
            )

  the terminal_ shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError: Mary.__init__() got an
               unexpected keyword argument 'last_name'.
               Did you mean 'first_name'?

* I change the :ref:`__init__ method<the constructor method>` of ``Mary`` to match the :ref:`__init__ method<the constructor method>` of ``src.person.Person`` for cases like this where the next parent in the `Method Resolution Order`_ could be ``src.person.Person`` or ``Mary``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 42
    :emphasize-lines: 5-9

    class Mary(Jane, Joe):

        def __init__(
                self, first_name='mary',
                last_name=None, sex=None,
                year_of_birth=None,
            ):
            super().__init__(first_name)


    class Martha(Joe, Jane):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption:



* I change the

  the test passes because this happens when ``lil = src.family_ties.Lil()`` runs

  .. code-block:: python

    lil = src.family_ties.Lil()
          Lil.__init__()
              super().__init__('lil')
          John.__init__('lil')
              super().__init__(first_name)
          Smith.__init__('lil')
              super().__init__(
                  first_name=first_name,
                  last_name='smith',
              )
          Mary.__init__('lil', 'smith')
              super().__init__(first_name)
              # no last_name passed to Parent
          Joe.__init__('lil')
              super().__init__(first_name)
              self.eye_color = 'blue'
          Blow.__init__('lil')
              self.first_name = 'lil'
              self.last_name = 'blow'

  the :ref:`__init__ method<the constructor method>` of ``Jane`` did not get called.

* I change the order of the parents of ``Lil`` to ``(Mary, John)`` to see if the value will change to ``john.last_name``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 63
    :emphasize-lines: 3-4

    # class Lil(John): pass
    # class Lil(John, Mary): pass
    # class Lil(John, Mary):
    class Lil(Mary, John):

        def __init__(self):
            super().__init__('lil')
            # self.first_name = 'lil'
            # self.last_name = 'smith'

  the test is still green because this happens when ``lil = src.family_ties.Lil()`` runs

  .. code-block:: python

    lil = src.family_ties.Lil()
          Lil.__init__()
              super().__init__('lil')
          Mary.__init__('lil')
              Mary.__init__('lil', last_name=None)
              # use the default value
              super().__init__(first_name)
              # no last_name passed to Parent
          Joe.__init__('lil')
              super().__init__(first_name)
              self.eye_color = 'blue'
          Blow.__init__('lil')
              self.first_name = 'lil'
              self.last_name = 'blow'

  the :ref:`__init__ method<the constructor method>` of ``Jane`` did not get called.

* I add a :ref:`call<how to call a function with input>` to the `super built-in function`_ in ``Blow``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 10
    :emphasize-lines: 4-7

    class Blow(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name=first_name,
                last_name='blow',
            )
            # self.first_name = first_name
            # self.last_name = 'blow'

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: shell
    :caption: terminal

    TypeError:
        Jane.__init__() got
        an unexpected keyword argument 'last_name'.
        Did you mean 'first_name'?

  because this happens when ``lil = src.family_ties.Lil()`` runs

  .. code-block:: python

    lil = src.family_ties.Lil()
          Lil.__init__()
              super().__init__('lil')
          Mary.__init__('lil')
              Mary.__init__('lil', last_name=None)
              # use the default value
              super().__init__(first_name)
              # no last_name passed to Parent
          Joe.__init__('lil')
              super().__init__(first_name)
              self.eye_color = 'blue'
          Blow.__init__('lil')
              super().__init__(
                  first_name=first_name,
                  last_name='blow'
              )
          # call the next parent of Mary
          Jane.__init__('lil', last_name='blow')

  which raises :ref:`TypeError<what causes TypeError?>` since the :ref:`__init__ method<the constructor method>` of ``Jane`` does not have a parameter named ``last_name``. Confused?

* I add ``last_name`` to ``Jane``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 32
    :emphasize-lines: 3-4

    class Jane(Doe):

        # def __init__(self, first_name='jane'):
        def __init__(self, first_name='jane', last_name):
            super().__init__(first_name)
            self.eye_color = 'green'

  the terminal_ is my friend, and shows SyntaxError_

  .. code-block:: python
    :caption: terminal

    SyntaxError: parameter without a default
                 follows parameter with a default

  because :ref:`parameters without default values must come before parameters with default values<test_args_and_kwargs>`.

* I give ``last_name`` a :ref:`default value<test_optional_arguments>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 75
    :emphasize-lines: 7-11

    # class John(src.person.Person): pass
    # class John(src.person.Person):
    class John(Smith):

        # def __init__(self):
        # def __init__(self, first_name='john'):
        # def __init__(self, first_name='john', last_name):
        def __init__(
                self, first_name='john',
                last_name=None,
            ):
            # super().__init__('john')
            super().__init__(first_name)
            # self.first_name = 'john'
            # self.last_name = 'smith'

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'doe' != 'blow'

  for the expectation of ``mary.last_name`` because this happens when ``mary = src.family_ties.Mary()`` runs, if the parents of ``Mary`` are ``(Joe, Jane)``

  .. code-block:: python

    mary = src.family_ties.Mary()
           Mary.__init__(
               first_name='mary',
               last_name=None,
           )
               super().__init__(first_name)
           Joe.__init__('mary')
               super().__init__(first_name)
               self.eye_color = 'blue'
           Blow.__init__('mary')
               super().__init__(
                   first_name=first_name,
                   last_name='blow'
               )
           # call the next parent of Mary
           Jane.__init__('mary', last_name='blow')
               super().__init__('mary')
               self.eye_color = 'green'
           Doe.__init__('mary')
               super().__init__('mary')
           Person.__init__('mary')
               Person.__init__('mary', last_name='doe')
               self.first_name = 'mary'
               self.last_name = 'doe' # use the default value

* I change the expectation of the :ref:`assertion<what is an assertion?>` for ``mary.last_name`` in :ref:`test_objects_w_more_than_one_parent`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 67
    :emphasize-lines: 4-5

            # mary = src.family_ties.Jane('mary')
            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            # self.assertEqual(mary.last_name, mary.first_name)
            self.assertEqual(mary.last_name, jane.last_name)
            # self.assertEqual(mary.last_name, joe.last_name)
            # self.assertEqual(mary.eye_color, jane.eye_color)
            self.assertEqual(mary.eye_color, joe.eye_color)
            # self.assertNotIsSubclass(
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Joe
            )

  the test passes because this happens when ``lil = src.family_ties.Lil()`` runs

  .. code-block:: python

    lil = src.family_ties.Lil()
          Lil.__init__()
              super().__init__('lil')
          Mary.__init__(
              first_name='lil',
              last_name=None,
          )
              super().__init__(first_name)
          Joe.__init__('lil')
              super().__init__(first_name)
              self.eye_color = 'blue'
          Blow.__init__('lil')
              super().__init__(
                  first_name=first_name,
                  last_name='blow'
              )
          # call the next parent of Mary
          Jane.__init__(
              first_name='lil',
              last_name='blow',
          )
              super().__init__('lil')
              # last_name does not get passed to parent
              self.eye_color = 'green'
          Doe.__init__('lil')
              super().__init__('lil')
          # call the next parent of Lil
          John.__init__('lil')
              super().__init__(first_name)
          Smith.__init__('lil')
              super().__init__(
                  first_name=first_name,
                  last_name='smith',
              )
          Person.__init__(
              first_name='lil',
              last_name='smith',
          )
              self.first_name = 'lil'
              self.last_name = 'smith'

  the order of the parents matters.

* I remove the commented lines from ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 10

    class Blow(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name=first_name,
                last_name='blow',
            )


    class Smith(src.person.Person):

        def __init__(self, first_name):
            super().__init__(
                first_name=first_name,
                last_name='smith',
            )


    class Jane(Doe):

        def __init__(
                self, first_name='jane',
                last_name=None
            ):
            super().__init__(first_name)
            self.eye_color = 'green'


    class Joe(Blow):

        def __init__(self, first_name='joe'):
            super().__init__(first_name)
            self.eye_color = 'blue'


    class Mary(Joe, Jane):

        def __init__(
                self, first_name='mary',
                last_name=None,
            ):
            super().__init__(first_name)


    class John(Smith):

        def __init__(self, first_name='john'):
            super().__init__(first_name)


    class Lil(Mary, John):

        def __init__(self):
            super().__init__('lil')

----

* I add an :ref:`assertion<what is an assertion?>` for ``lil.eye_color`` to test if :ref:`instances<how to test if something is an instance>` of ``Lil`` inherit ``eye_color`` from ``Jane`` or ``Joe``, in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 90
    :emphasize-lines: 4

            lil = src.family_ties.Lil()
            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            self.assertEqual(lil.eye_color, jane.eye_color)
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.Mary
            )


    # Exceptions seen

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blue' != 'green'

* I change the expectation of the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 90
    :emphasize-lines: 4-5

            lil = src.family_ties.Lil()
            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            # self.assertEqual(lil.eye_color, jane.eye_color)
            self.assertEqual(lil.eye_color, mary.eye_color)
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.Mary
            )


    # Exceptions seen

  - :ref:`instances<how to test if something is an instance>` of ``Lil`` :ref:`inherit<test_dir_object>` ``eye_color`` from ``Mary``
  - :ref:`instances<how to test if something is an instance>` of ``Mary`` :ref:`inherit<test_dir_object>` ``eye_color`` from ``Joe``
  - :ref:`instances<how to test if something is an instance>` of ``Lil`` :ref:`inherit<test_dir_object>` ``last_name`` from ``John``
  - :ref:`instances<how to test if something is an instance>` of ``John`` :ref:`inherit<test_dir_object>` ``last_name`` from ``Smith``

----

* I add an :ref:`assertion<what is an assertion?>` for ``joe.eye_color`` that will fail

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 51
    :emphasize-lines: 5

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')
            self.assertEqual(joe.last_name, 'blow')
            self.assertEqual(joe.eye_color, '')
            self.assertIsSubclass(
                src.family_ties.Joe, src.family_ties.Blow
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'blue' != ''

* I change the expectation of the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 51
    :emphasize-lines: 5-6

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')
            self.assertEqual(joe.last_name, 'blow')
            # self.assertEqual(joe.eye_color, '')
            self.assertEqual(joe.eye_color, 'blue')
            self.assertIsSubclass(
                src.family_ties.Joe, src.family_ties.Blow
            )

  the test passes.

* I add an :ref:`assertion<what is an assertion?>` for ``john.eye_color``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 85
    :emphasize-lines: 4

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')
            self.assertEqual(john.last_name, 'smith')
            self.assertEqual(john.eye_color, '')
            self.assertIsSubclass(
                src.family_ties.John, src.family_ties.Smith
            )

  the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: python
    :caption: terminal

    AttributeError: 'John' object has no attribute 'eye_color'

* I add the ``eye_color`` :ref:`attribute<what is an object attribute?>` to ``Smith`` in ``src/family_ties/__init__.py``

  .. code-block:: python
    :caption: person/src/family_ties/__init__.py
    :lineno-start: 19
    :emphasize-lines: 3

    class Smith(src.person.Person):

        eye_color = 'brown'

        def __init__(self, first_name):
            super().__init__(
                first_name=first_name,
                last_name='smith',
            )

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: 'brown' != ''

* I change the expectation of the :ref:`assertion<what is an assertion?>` for ``john.eye_color`` in :ref:`test_objects_w_more_than_one_parent` in ``tests/test_family_ties.py``

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 85
    :emphasize-lines: 4-5

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')
            self.assertEqual(john.last_name, 'smith')
            # self.assertEqual(john.eye_color, '')
            self.assertEqual(john.eye_color, 'brown')
            self.assertIsSubclass(
                src.family_ties.John, src.family_ties.Smith
            )

  the test passes.

* I remove the commented lines

  .. code-block:: python
    :caption: family_ties/tests/test_family_ties.py
    :lineno-start: 51

        def test_objects_w_more_than_one_parent(self):
            joe = src.family_ties.Joe()
            self.assertEqual(joe.first_name, 'joe')
            self.assertEqual(joe.last_name, 'blow')
            self.assertEqual(joe.eye_color, 'blue')
            self.assertIsSubclass(
                src.family_ties.Joe, src.family_ties.Blow
            )

            jane = src.family_ties.Jane()
            self.assertEqual(jane.first_name, 'jane')
            self.assertEqual(jane.last_name, 'doe')
            self.assertEqual(jane.eye_color, 'green')
            self.assertIsSubclass(
                src.family_ties.Jane, src.family_ties.Doe
            )

            mary = src.family_ties.Mary()
            self.assertEqual(mary.first_name, 'mary')
            self.assertEqual(mary.last_name, jane.last_name)
            self.assertEqual(mary.eye_color, joe.eye_color)
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Jane
            )
            self.assertIsSubclass(
                src.family_ties.Mary, src.family_ties.Joe
            )

            john = src.family_ties.John()
            self.assertEqual(john.first_name, 'john')
            self.assertEqual(john.last_name, 'smith')
            self.assertEqual(john.eye_color, 'brown')
            self.assertIsSubclass(
                src.family_ties.John, src.family_ties.Smith
            )

            lil = src.family_ties.Lil()
            self.assertEqual(lil.first_name, 'lil')
            self.assertEqual(lil.last_name, john.last_name)
            self.assertEqual(lil.eye_color, mary.eye_color)
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.John
            )
            self.assertIsSubclass(
                src.family_ties.Lil, src.family_ties.Mary
            )


    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # ModuleNotFoundError
    # TypeError

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_objects_w_more_than_one_parent'

.. NOTE:: All the instances could have been made with only the :ref:`Person object<add Person object>` because there was nothing unique about the :ref:`objects<what is an object?>` I made in ``src/family_ties/__init__.py`` and it would not have given me the chance to practice making objects with multiple parents and seeing how Python_ resolves them.

  .. code-block:: python

    joe = src.family_ties.Joe()
    joe = src.person.Person('joe', last_name='blow')
    joe.eye_color = 'blue'

  .. code-block:: python

    jane = src.family_ties.Jane()
    jane = src.person.Person('jane')
    jane.eye_color = 'green'

  .. code-block:: python

    mary = src.family_ties.Mary()
    mary = src.person.Person('mary', joe.last_name)
    mary.eye_color = joe.eye_color

  .. code-block:: python

    john = src.family_ties.John()
    john = src.person.Person('john', 'smith')
    john.eye_color = 'brown'

  .. code-block:: python

    lil = src.family_ties.Lil()
    lil = src.person.Person('lil', john.last_name)
    lil.eye_color = mary.eye_color

  which would have just been Python_ making these calls to make :ref:`instances (copies)<how to test if something is an instance>` of the :ref:`Person object<add Person object>`

  .. code-block:: python

    a_name = src.person.Person(first_name, last_name=last_name)
             Person.__init__(first_name, last_name=last_name)
             self.first_name = first_name
             self.last_name = last_name
    a_name.eye_color = color

:ref:`I can make objects with multiple parents<test_objects_w_more_than_one_parent>`

----

*********************************************************************************
review
*********************************************************************************

I can make an :ref:`object<what is an object?>` with

* :ref:`pass<test_making_an_object_w_pass>`
* :ref:`parentheses<test_making_an_object_w_parentheses>`
* :ref:`object<test_making_an_object_w_class>`
* :ref:`its parent<test_making_an_object_w_inheritance>`
* :ref:`multiple parents<test_objects_w_more_than_one_parent>`
* :ref:`all objects inherit from 'object'<test_making_an_object_w_class>`

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_family_ties.py`` and ``src/family_ties/__init__.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of :ref:`Person<add Person object>`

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
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<objects: tests and solutions>`

----

*************************************************************************************
what is next?
*************************************************************************************

* :ref:`I know how to make a Python Test Driven Development environment manually<how to make a Python Test Driven Development environment manually>`.
* :ref:`I know what an assertion is<what is an assertion?>`.
* :ref:`I know how to make functions<what is a function?>`.
* :ref:`how to pass values from tests to functions<telephone>`
* :ref:`how to make dictionaries with functions<how to make a person>`
* :ref:`how to make objects<objects>`
* :ref:`how to use object attributes to remove repetition<AssertionError 2: use object attributes>`
* :ref:`what happens when objects have one or more parents<family ties>`


:ref:`Would you like to use object attributes with the 'functions' project?<test functions with None>`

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