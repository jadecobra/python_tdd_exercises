.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): how to make a person with Exceptions — use try/except so the person project can raise and handle age and year_of_birth errors without skipping tests. Continues the person project after conditions (uv run pytest-watcher . --now: 7 passed, 3 skipped). RED: comment out the skip on test_when_person_is_older_than_120 (year_of_birth=self.this_year-121) → AssertionError from assert age <= 120. GREEN: raise Exception when age > 120. An if that compares the constructor to Exception still raises, because the raise stops that line. try/except pass makes the test pass. Same path for test_when_year_of_birth_is_the_future (self.this_year+1): AssertionError from assert age >= 0, then raise Exception when age < 0. REFACTOR: one if age < 0 or age > 120: raise Exception. Unskip test_when_year_of_birth_is_not_an_integer (year_of_birth=None) → AssertionError from assert isinstance(..., int); raise Exception when not an int; try/except. Same handler for float 2027.0, string '2027', tuple (2027,). Bare except is the same as except Exception. Narrow those four handlers to except TypeError (a child cannot catch its parent); raise TypeError for a non-int year_of_birth. Wrong except AssertionError / NameError / ValueError on the other cases still show TypeError. test_when_year_of_birth_is_the_future narrows to except ValueError while calculate_age still raises Exception, so the test shows Exception. Then raise ValueError when age < 0 or age > 120. REFACTOR on test_when_person_is_older_than_120: except Exception stays green, except TypeError shows ValueError, except ValueError passes. Both age tests end on except ValueError. Review: try/except in a test shows a raise; raise stops past a point; dir tests, four identical person tests, and four year_of_birth cases still need a better way. Catalog: test_person_w_exceptions.py + person_w_exceptions.py.
  :keywords: Jacob Itegboje, Pumping Python, how to make a person with Exceptions, try except, bare except, except Exception, raise Exception, raise TypeError, raise ValueError, year_of_birth not an integer, age greater than 120, age less than 0, self.this_year-121, self.this_year+1, 2027.0, '2027', (2027,), 7 passed 3 skipped, test_when_person_is_older_than_120, test_when_year_of_birth_is_the_future, test_when_year_of_birth_is_not_an_integer, except TypeError, except ValueError, child cannot catch parent Exception, Explicit is better than implicit, PEP 20 Zen of Python, calculate_age, person project, uv run pytest-watcher . --now, red green refactor, git commit -am, test_person_w_exceptions, person_w_exceptions

.. include:: ../../links.rst

.. _how to make a person with exceptions:

#################################################################################
how to make a person with Exceptions
#################################################################################

----

I had a problem when I :ref:`made a person with conditions<how to make a person with conditions>`, I :ref:`skipped<how to skip a test>` :ref:`test_when_person_is_older_than_120`, :ref:`test_when_year_of_birth_is_the_future` and :ref:`test_when_year_of_birth_is_not_an_integer` because they are always in a :red:`RED` state since they cause :ref:`Exceptions<how to test that an Exception is raised>`.

.. code-block:: python

  @unittest.skip('fails because age > 120')
  def test_when_person_is_older_than_120(self):
      ...

  @unittest.skip('fails because age < 0')
  def test_when_year_of_birth_is_the_future(self):
      ...

  @unittest.skip(
      'fails because year_of_birth is not an integer'
  )
  def test_when_year_of_birth_is_not_an_integer(self):
      ...

I can use the :ref:`try statement<how to handle Exceptions>` in programs_ to make a choice when an :ref:`Exception is raised<how to test that an Exception is raised>` so they can continue running without stopping.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 222
  :lines: 222-231

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 233
  :lines: 233-242

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 244
  :lines: 244-253

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 255
  :lines: 255-263

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 265
  :lines: 265-273

.. literalinclude:: ../../code/person/tests/test_person_w_exceptions.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 275
  :lines: 275-283

*********************************************************************************
questions about making a person with Exceptions
*********************************************************************************

* :ref:`how can I raise TypeError when an input is not an integer?<raise TypeError when year_of_birth is not an integer>`
* :ref:`how can I raise ValueError when a value is out of range?<raise ValueError when age is greater than 120 or less than 0>`

-----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd person

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ shows

  .. code-block:: python
    :caption: terminal

    tests/test_person.py .......sss                 [100%]

    ============ 7 passed, 3 skipped in T.UVs ============

----

*********************************************************************************
add exception handler to test_when_person_is_older_than_120
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I open ``test_person.py`` from the ``tests`` folder_

* I comment out the :ref:`unittest.skip decorator<how to skip a test>` from :ref:`test_when_person_is_older_than_120` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 1

        # @unittest.skip('fails because age > 120')
        def test_when_person_is_older_than_120(self):
            src.person.Person(
                first_name='first_name',
                last_name='last_name',
                sex='M',
                year_of_birth=self.this_year-121,
            )

        @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I open ``__init__.py`` from the ``person`` folder_ in the ``src`` folder_
* I change ``assert age <= 120`` to an :ref:`if statement<if statements>` that :ref:`raises an Exception<how to raise an Exception>` if the age is greater than ``120`` in ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37
    :emphasize-lines: 8-10

    def calculate_age(year_of_birth):
        assert isinstance(year_of_birth, int)
        age = (
            datetime.date.today().year
          - year_of_birth
        )
        assert age >= 0
        # assert age <= 120
        if age > 120:
            raise Exception

        return age

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: shell
    :caption: terminal

    E           Exception

* I put the failing statement in an :ref:`if statement<if statements>` in :ref:`test_when_person_is_older_than_120` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 3-11

        # @unittest.skip('fails because age > 120')
        def test_when_person_is_older_than_120(self):
            if (
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            ) == Exception:
                pass

        @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):

  the terminal_ still shows :ref:`Exception<how to test that an Exception is raised>`, because an :ref:`Exception<how to test that an Exception is raised>` breaks execution of a program_, nothing past the line that caused it will run. In this case, the :ref:`Exception<how to test that an Exception is raised>` happens when the :ref:`instance of the Person object<add Person object>` is made so the :ref:`condition<if statements>` never gets checked.

* I change the :ref:`if statement<if statements>` to a :ref:`try statement<how to handle Exceptions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 3, 10

        # @unittest.skip('fails because age > 120')
        def test_when_person_is_older_than_120(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            except:
                pass

  the test passes because the :ref:`try statement<how to handle Exceptions>` is like an :ref:`if statement<if statements>` for :ref:`Exceptions<how to test that an Exception is raised>`.

  It tells the program_ what to do if an :ref:`Exception<how to test that an Exception is raised>` is :ref:`raised<how to raise an Exception>`. A simple way to think of it is

  - ``try`` **something**
  - ``except`` - if **something** raises an :ref:`Exception<how to test that an Exception is raised>` do something else

  pass_ is a special keyword that allows the :ref:`try statement<how to handle Exceptions>` to follow Python_ language rules (the :ref:`except block<how to handle Exceptions>` must have a body), it does not do anything.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented line from :ref:`test_when_person_is_older_than_120`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 219

            self.assertEqual(underage.can_vote(), False)
            self.assertEqual(underage.can_get_license(), False)

        def test_when_person_is_older_than_120(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            except:
                pass

        @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):

* I open another terminal_ and `change directories`_ to ``person``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd person

* add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add exception handler to test_when_person_is_older_than_120'

----

*********************************************************************************
add exception handler to test_when_year_of_birth_is_the_future
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I comment out the :ref:`unittest.skip decorator<how to skip a test>` from :ref:`test_when_year_of_birth_is_the_future` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 233
    :emphasize-lines: 1

        # @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):
            src.person.Person(
                first_name='first_name',
                last_name='last_name',
                sex='F',
                year_of_birth=self.this_year+1,
            )

        @unittest.skip(
            'fails because year_of_birth is not an integer'
        )
        def test_when_year_of_birth_is_not_an_integer(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change ``assert age >= 0`` to an :ref:`if statement<if statements>` that :ref:`raises an Exception<how to raise an Exception>` when ``year_of_birth`` is in the future, in the :ref:`calculate_age function<add calculate_age function>` in ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37
    :emphasize-lines: 7-9

    def calculate_age(year_of_birth):
        assert isinstance(year_of_birth, int)
        age = (
            datetime.date.today().year
          - year_of_birth
        )
        # assert age >= 0
        if age < 0:
            raise Exception
        # assert age <= 120
        if age > 120:
            raise Exception

        return age

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: terminal

    E           Exception

* I put the failing statement in an :ref:`if statement<if statements>` in :ref:`test_when_year_of_birth_is_the_future` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 233
    :emphasize-lines: 3-11

        # @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):
            if (
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=self.this_year+1,
                )
            ) == Exception:
                pass

        @unittest.skip(
            'fails because year_of_birth is not an integer'
        )
        def test_when_year_of_birth_is_not_an_integer(self):

  the terminal_ still shows :ref:`Exception<how to test that an Exception is raised>`, because an :ref:`Exception<how to test that an Exception is raised>` breaks execution of a program_, nothing past the line that caused it will run.

* I change the :ref:`if statement<if statements>` to a :ref:`try statement<how to handle Exceptions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 233
    :emphasize-lines: 3, 10

        # @unittest.skip('fails because age < 0')
        def test_when_year_of_birth_is_the_future(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=self.this_year+1,
                )
            except:
                pass

  the test passes because the :ref:`try statement<how to handle Exceptions>` is like an :ref:`if statement<if statements>` for :ref:`Exceptions<how to test that an Exception is raised>`. It tells the program_ what to do if an :ref:`Exception<how to test that an Exception is raised>` is :ref:`raised<how to raise an Exception>`.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented line from :ref:`test_when_year_of_birth_is_the_future`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 230

            except:
                pass

        def test_when_year_of_birth_is_the_future(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=self.this_year+1,
                )
            except:
                pass

        @unittest.skip(
            'fails because year_of_birth is not an integer'
        )
        def test_when_year_of_birth_is_not_an_integer(self):

* I put the two new :ref:`if statements` in the :ref:`calculate_age function<add calculate_age function>` together as one because they return the same thing, in ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37
    :emphasize-lines: 8-9, 11-13

    def calculate_age(year_of_birth):
        assert isinstance(year_of_birth, int)
        age = (
            datetime.date.today().year
          - year_of_birth
        )
        # assert age >= 0
        # if age < 0:
        #     raise Exception
        # assert age <= 120
        # if age > 120:
        if age < 0 or age > 120:
            raise Exception

        return age

  the test is still green.

* I remove the commented lines from the :ref:`calculate_age function<add calculate_age function>`

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37

    def calculate_age(year_of_birth):
        assert isinstance(year_of_birth, int)
        age = (
            datetime.date.today().year
          - year_of_birth
        )

        if age < 0 or age > 120:
            raise Exception

        return age

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add exception handler to test_when_year_of_birth_is_the_future'

----

*********************************************************************************
add exception handler to test_when_year_of_birth_is_not_an_integer
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I comment out the :ref:`unittest.skip decorator<how to skip a test>` from :ref:`test_when_year_of_birth_is_not_an_integer` and remove the comments from ``year_of_birth=None`` to test when ``year_of_birth`` is :ref:`None<what is None?>`, in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 244
    :emphasize-lines: 1-3, 9

        # @unittest.skip(
        #     'fails because year_of_birth is not an integer'
        # )
        def test_when_year_of_birth_is_not_an_integer(self):
            src.person.Person(
                first_name='first_name',
                last_name='last_name',
                sex='M',
                year_of_birth=None,
                # year_of_birth=2027.0,   # fails
                # year_of_birth='2027',   # fails
                # year_of_birth=(2027,),  # fails
            )

        def test_dir_person_object(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    E       AssertionError

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change ``assert isinstance(year_of_birth, int)`` to an :ref:`if statement<if statements>` that :ref:`raises an Exception<how to raise an Exception>` when ``year_of_birth`` is not an integer_ in the :ref:`calculate_age function<add calculate_age function>` in ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37
    :emphasize-lines: 2-4

    def calculate_age(year_of_birth):
        # assert isinstance(year_of_birth, int)
        if not isinstance(year_of_birth, int):
            raise Exception

        age = (
            datetime.date.today().year
          - year_of_birth
        )

        if age < 0 or age > 120:
            raise Exception

        return age

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: terminal

    E           Exception

* I put the failing statement in an :ref:`if statement<if statements>` in :ref:`test_when_year_of_birth_is_not_an_integer` in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 244
    :emphasize-lines: 5-16

        # @unittest.skip(
        #     'fails because year_of_birth is not an integer'
        # )
        def test_when_year_of_birth_is_not_an_integer(self):
            if (
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                    # year_of_birth=2027.0,   # fails
                    # year_of_birth='2027',   # fails
                    # year_of_birth=(2027,),  # fails
                )
            ) == Exception:
                pass

        def test_dir_person_object(self):

  the terminal_ still shows :ref:`Exception<how to test that an Exception is raised>`, because an :ref:`Exception<how to test that an Exception is raised>` breaks execution of a program_, nothing past the line that caused it will run.

* I change the :ref:`if statement<if statements>` to a :ref:`try statement<how to handle Exceptions>` for when ``year_of_birth`` is :ref:`None<what is None?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 244
    :emphasize-lines: 5, 12, 14-16

        # @unittest.skip(
        #     'fails because year_of_birth is not an integer'
        # )
        def test_when_year_of_birth_is_not_an_integer(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                )
            except:
                pass
            # year_of_birth=2027.0,   # fails
            # year_of_birth='2027',   # fails
            # year_of_birth=(2027,),  # fails

        def test_dir_person_object(self):

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I make a person with a float_ as the value for ``year_of_birth``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 255
    :emphasize-lines: 4-9

        except:
            pass

        src.person.Person(
            first_name='first_name',
            last_name='last_name',
            sex='F',
            year_of_birth=2027.0,
        )

        # year_of_birth='2027',   # fails
        # year_of_birth=(2027,),  # fails

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

* I move the failing statement for when the ``year_of_birth`` is a float_ to a :ref:`try statement<how to handle Exceptions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 255
    :emphasize-lines: 4-12

            except:
                pass

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=2027.0,
                )
            except:
                pass

            # year_of_birth='2027',  # fails

  the test passes.

* I make a person with a string_ as the value for ``year_of_birth``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 265
    :emphasize-lines: 4-9

            except:
                pass

            src.person.Person(
                first_name='first_name',
                last_name='last_name',
                sex='M',
                year_of_birth='2027',
            )

            # year_of_birth=(2027,),  # fails

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

* I move the statement for when the ``year_of_birth`` is a string_ to a :ref:`try statement<how to handle Exceptions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 265
    :emphasize-lines: 4-12

            except:
                pass

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth='2027',
                )
            except:
                pass

            # year_of_birth=(2027,),  # fails

  the test passes.

* I make a person with a tuple_ as the value for ``year_of_birth``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 275
    :emphasize-lines: 4-9

            except:
                pass

            src.person.Person(
                first_name='first_name',
                last_name='last_name',
                sex='F',
                year_of_birth=(2027,),
            )

        def test_dir_person_object(self):

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

* I move the statement for when the ``year_of_birth`` is a tuple_ to a :ref:`try statement<how to handle Exceptions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 275
    :emphasize-lines: 4-12

            except:
                pass

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=(2027,),
                )
            except:
                pass

        def test_dir_person_object(self):

  the test passes.

* I remove the commented line from the :ref:`calculate_age function<add calculate_age function>` in ``src/person/__init__.py``

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37

    def calculate_age(year_of_birth):
        if not isinstance(year_of_birth, int):
            raise Exception

        age = (
            datetime.date.today().year
          - year_of_birth
        )

        if age < 0 or age > 120:
            raise Exception

        return age

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add exception handler to test_when_year_of_birth_is_not_an_integer'

----

*********************************************************************************
raise TypeError when year_of_birth is not an integer
*********************************************************************************

The problem with using :ref:`except:<how to handle Exceptions>` is that it :ref:`catches all Exceptions<how to test that an Exception is raised>` which means it does not tell anyone that reads the code what the actual :ref:`Exception<how to test that an Exception is raised>` is.

.. code-block:: python

  try:
      something
  except:
      something else

is the same as

.. code-block:: python

  try:
      something
  except Exception:
      something else

because :ref:`Exception<how to test that an Exception is raised>` is the mother of all the :ref:`Exceptions<how to test that an Exception is raised>` covered so far, they :ref:`inherit<what is an object?>` from it.

From the :PEP:`Zen of Python <20>`: ``Explicit is better than implicit``. I want to make things clearer.

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when the ``year_of_birth`` is a tuple_ to show that it :ref:`catches Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 278
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=(2027,),
                )
            except Exception:
                pass

        def test_dir_person_object(self):

  the test is still green.

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 278
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=(2027,),
                )
            except TypeError:
                pass

        def test_dir_person_object(self):

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: terminal

    E           Exception

  because :ref:`Exception<how to test that an Exception is raised>` is not :ref:`TypeError<what causes TypeError?>` even though :ref:`TypeError<what causes TypeError?>` is an :ref:`Exception<how to test that an Exception is raised>`. I cannot use a :ref:`child Exception<how to test if something is a subclass>` to catch its parent :ref:`Exception<how to test that an Exception is raised>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`raise statement<how to raise an Exception>` in the :ref:`calculate_age function<add calculate_age function>` for when the ``year_of_birth`` is not an integer_ to make it clearer, in ``src/person/__init__.py``

.. code-block:: python
  :caption: person/src/person/__init__.py
  :lineno-start: 37
  :emphasize-lines: 3

  def calculate_age(year_of_birth):
      if not isinstance(year_of_birth, int):
          raise TypeError
          raise Exception

      age = (
          datetime.date.today().year
        - year_of_birth
      )

the test passes because the :ref:`try statement<how to handle Exceptions>` now only :ref:`catches/handles TypeError<what causes TypeError?>`, all other :ref:`Exceptions<how to test that an Exception is raised>` will still break execution of this program_.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when ``year_of_birth`` is a string_ to show that it :ref:`catches Exception<how to test that an Exception is raised>`, in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 268
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth='2027',
                )
            except Exception:
                pass

  the test is still green.

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 268
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth='2027',
                )
            except AssertionError:
                pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    E           TypeError

  because :ref:`TypeError<what causes TypeError?>` is not :ref:`AssertionError<what causes AssertionError?>` or a :ref:`child<how to test if something is a subclass>` of :ref:`AssertionError<what causes AssertionError?>`.

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when ``year_of_birth`` is a string_ to only :ref:`catch TypeError<how to handle Exceptions in programs>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 268
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth='2027',
                )
            except TypeError:
                pass

  the test passes.

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when ``year_of_birth`` is a float_ to show that it :ref:`catches Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 258
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=2027.0,
                )
            except Exception:
                pass

  the test is still green.

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch NameError<test_catching_name_error>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 258
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=2027.0,
                )
            except NameError:
                pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    E           TypeError

  because :ref:`TypeError<what causes TypeError?>` is not :ref:`NameError<test_catching_name_error>` or a :ref:`child<how to test if something is a subclass>` of :ref:`NameError<test_catching_name_error>`.

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when the ``year_of_birth`` is a float_ to make it only catch :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 258
    :emphasize-lines: 8

            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=2027.0,
                )
            except TypeError:
                pass

  the test passes.

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when the ``year_of_birth`` is :ref:`None<what is None?>` to show that it :ref:`catches Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 244
    :emphasize-lines: 12

        # @unittest.skip(
        #     'fails because year_of_birth is not an integer'
        # )
        def test_when_year_of_birth_is_not_an_integer(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                )
            except Exception:
                pass

  the test is still green.

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch<how to handle Exceptions in programs>` ValueError_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 247
    :emphasize-lines: 9

        def test_when_year_of_birth_is_not_an_integer(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                )
            except ValueError:
                pass

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    E           TypeError

  because :ref:`TypeError<what causes TypeError?>` is not ValueError_ or a :ref:`child<how to test if something is a subclass>` of ValueError_.

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_not_an_integer` for when the ``year_of_birth`` is :ref:`None<what is None?>` to make it :ref:`catch/handle TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 244
    :emphasize-lines: 12

        # @unittest.skip(
        #     'fails because year_of_birth is not an integer'
        # )
        def test_when_year_of_birth_is_not_an_integer(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                )
            except TypeError:
                pass

  the test passes.

* I remove the commented lines from :ref:`test_when_year_of_birth_is_not_an_integer`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 241

            except:
                pass

        def test_when_year_of_birth_is_not_an_integer(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=None,
                )
            except TypeError:
                pass

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'raise TypeError when year_of_birth is not an integer'

----

*********************************************************************************
raise ValueError when age is greater than 120 or less than 0
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I go back to the terminal_ where the tests are running
* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_year_of_birth_is_the_future` to catch ValueError_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 233
    :emphasize-lines: 9

        def test_when_year_of_birth_is_the_future(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='F',
                    year_of_birth=self.this_year+1,
                )
            except ValueError:
                pass

        def test_when_year_of_birth_is_not_an_integer(self):

  the terminal_ is my friend, and shows :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: terminal

    E           Exception

  because :ref:`Exception<how to test that an Exception is raised>` is not ValueError_ even though ValueError_ is an :ref:`Exception<how to test that an Exception is raised>`. I cannot use a :ref:`child Exception<how to test if something is a subclass>` to catch its parent :ref:`Exception<how to test that an Exception is raised>`.

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change the :ref:`raise statement<how to raise an Exception>` in the :ref:`calculate_age function<add calculate_age function>` for when the age is greater than ``120`` or less than ``0`` to make it clearer, in ``src/person/__init__.py``


.. code-block:: python
  :caption: person/src/person/__init__.py
  :lineno-start: 37
  :emphasize-lines: 12

  def calculate_age(year_of_birth):
      if not isinstance(year_of_birth, int):
          raise TypeError
          raise Exception

      age = (
          datetime.date.today().year
        - year_of_birth
      )

      if age < 0 or age > 120:
          raise ValueError
          raise Exception

      return age

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove ``raise Exception`` from the :ref:`calculate_age function<add calculate_age function>`

  .. code-block:: python
    :caption: person/src/person/__init__.py
    :lineno-start: 37

    def calculate_age(year_of_birth):
        if not isinstance(year_of_birth, int):
            raise TypeError

        age = (
            datetime.date.today().year
          - year_of_birth
        )

        if age < 0 or age > 120:
            raise ValueError

        return age

* I change the :ref:`except clause<how to handle Exceptions>` in :ref:`test_when_person_is_older_than_120` to show that it :ref:`catches Exception<how to test that an Exception is raised>`, in ``tests/test_person.py``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 9

        def test_when_person_is_older_than_120(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            except Exception:
                pass

  the test is still green.

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 9

        def test_when_person_is_older_than_120(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            except TypeError:
                pass

  the terminal_ is my friend, and shows ValueError_

  .. code-block:: python
    :caption: terminal

    E           ValueError

* I change the :ref:`except clause<how to handle Exceptions>` to make it only :ref:`catch<how to handle Exceptions in programs>` ValueError_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 222
    :emphasize-lines: 9

        def test_when_person_is_older_than_120(self):
            try:
                src.person.Person(
                    first_name='first_name',
                    last_name='last_name',
                    sex='M',
                    year_of_birth=self.this_year-121,
                )
            except ValueError:
                pass

  the test is green again.

* I add a git_ commit message in the other terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'raise ValueError when age > 120 or age < 0'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_person.py`` and ``src/person/__init__.py``
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.
* I `change directory`_ to the parent of ``person``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

----

*************************************************************************************
review
*************************************************************************************

* :ref:`Exceptions<how to test that an Exception is raised>` break execution of a program_, nothing past the line that causes an :ref:`Exception<how to test that an Exception is raised>` will run.
* I can use the :ref:`try statement<how to handle Exceptions>` to make sure a program_ can make a decision when an :ref:`Exception is raised<how to test that an Exception is raised>`.
* I can use the :ref:`try statement<how to handle Exceptions>` in a test to show that a :ref:`program raises an Exception<how to raise an Exception>` when certain conditions are met.
* I can use the :ref:`raise statement<how to raise an Exception>` to make an :ref:`Exception<how to test that an Exception is raised>` happen to stop a program_ from running past a certain point.

My tests still have problems:

* The attribute tests - :ref:`test_dir_person_object` and :ref:`test_dir_person_instance` catch changes to the :ref:`attributes and methods of the Person object<test_dir_person_instance>` and they are a problem to maintain. There has to be a better way.
* :ref:`test_joe`, :ref:`test_jane`, :ref:`test_john` and :ref:`test_mary` all still have the same three tests. :ref:`There has to be a better way<how to make a person with loops>`.
* :ref:`test_when_year_of_birth_is_not_an_integer` has four tests that are basically the same, :ref:`there has to be a better way<how to make a person with loops>`.
* The :ref:`exception handlers<how to handle Exceptions>` also have a problem

  - If the code raises the expected :ref:`Exception<how to test that an Exception is raised>`, the test passes
  - If the code does not raise an :ref:`Exception<how to test that an Exception is raised>`, the test passes
  - The only time those tests fail is if the code raises an :ref:`Exception<how to test that an Exception is raised>` that the test is not expecting

  :ref:`there has to be a better way<another way to test if an Exception is raised>`

:ref:`How many questions can you answer after going through this chapter?<questions about making a person with Exceptions>`

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<how to make a person with Exceptions: tests and solutions>`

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
* :ref:`I know how Python groups objects into False or True<what are booleans?>`.
* :ref:`I know how to make a Python Test Driven Development environment automatically<how to make a Python Test Driven Development environment automatically>`.
* :ref:`I know how to write programs that make decisions<truth table>`.
* :ref:`I know how to make a Python Test Driven Development environment automatically with variables<how to make a Python Test Driven Development environment automatically with variables>`.
* :ref:`I know how to make a person with Exceptions<how to make a person with Exceptions>`.

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../../exceptions/exception_handling/exception_handling_tests
  ../../exceptions/exception_handling/exception_handling_programs

:ref:`Would you like to test handling Exceptions in tests?<how to test that an Exception is raised>`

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
