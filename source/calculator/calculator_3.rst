.. meta::
  :description: Learn Test-Driven Development in Python by building a calculator from scratch. This tutorial covers writing tests, handling exceptions, and refactoring.
  :keywords: Jacob Itegboje, python tdd calculator tutorial, test driven development python example, python calculator tutorial for beginners, python tdd workflow, python unit testing tutorial, how to build a calculator 1n python step-by-step, python test driven development with pytest, python programming projects for beginners

.. include:: ../links.rst

#################################################################################
how to make a calculator 3
#################################################################################

I want the :ref:`divide function<test_division>` in the :ref:`calculator project<how to make a calculator>` to return a message when ``0`` is given as the second number, so that the program can continue to work after :ref:`ZeroDivisionError<test_catching_zero_division_error>` is raised.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/calculator/tests/test_calculator_3.py
  :language: python
  :linenos:

----

*********************************************************************************
open the project
*********************************************************************************

* I `change directory`_ to the ``calculator`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd calculator

  the terminal_ shows I am in the ``calculator`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/calculator

* I use ``pytest-watcher`` to run the tests

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ is my friend, and shows

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 5

    rootdir: .../pumping_python/calculator
    configfile: pyproject.toml
    collected 4 items

    tests/test_calculator.py ....                                 [100%]

    ======================== 4 passed in X.YZs =========================

* I hold :kbd:`ctrl` on the keyboard, then click on ``tests/test_calculator.py`` to open it

----

*********************************************************************************
test_division_handles_zero_division_error
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I change the :ref:`assertRaises<another way to test if an Exception is raised>` to :ref:`assertEqual method<test_assertEqual>` in :ref:`test_division`

.. code-block:: python
  :caption:
  :lineno-start: 42
  :emphasize-lines: 9, 11-12

        def test_division(self):
            self.assertEqual(
                src.calculator.divide(
                    self.random_first_number,
                    self.random_second_number
                ),
                self.random_first_number/self.random_second_number
            )
            self.assertEqual(
                src.calculator.divide(self.random_first_number, 0),
                'brmph?! I cannot divide by 0. Try again...'
            )


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`ZeroDivisionError<test_catching_zero_division_error>`

.. code-block:: python
  :caption: terminal

  ZeroDivision: float division by zero

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add :ref:`ZeroDivisionError<test_catching_zero_division_error>` to the list of :ref:`Exceptions<how to test that an Exception is raised>` seen, in ``test_calculator.py``

  .. code-block:: python
    :caption:
    :lineno-start: 58
    :emphasize-lines: 6
    :emphasize-text: ZeroDivisionError

    # Exceptions seen
    # AssertionError
    # NameError
    # AttributeError
    # TypeError
    # ZeroDivisionError

* I open ``calculator/__init__.py`` from the ``src`` folder_

* I add an :ref:`exception handler<how to use try...except...else>` to the ``divide`` :ref:`function<what is a function?>`

  .. code-block:: python
    :caption:
    :lineno-start: 9
    :emphasize-lines: 2-5

    def divide(first_input, second_input):
        try:
            return first_input / second_input
        except ZeroDivisionError:
            return 'brmph?! I cannot divide by 0. Try again...'

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

There is a problem, the test uses random numbers, which means at some point ``random_second_number`` will have a value of ``0`` and the first :ref:`assertion<what is an assertion?>` of :ref:`test_division` will raise :ref:`ZeroDivisionError<test_catching_zero_division_error>`

* I add a :ref:`return statement<the return statement>` to the ``a_random_number`` :ref:`function<what is a function?>` in ``test_calculator.py`` to make it happen

  .. code-block:: python
    :caption:
    :lineno-start: 6
    :emphasize-lines: 2

    def a_random_number():
        return 0
        return random.triangular(-1000.0, 1000.0)

  the terminal_ is my friend, and shows :ref:`ZeroDivisionError<test_catching_zero_division_error>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 7

        def test_division(self):
            self.assertEqual(
                src.calculator.divide(
                    self.random_first_number,
                    self.random_second_number
                ),
    >           self.random_first_number/self.random_second_number
            )
    E       ZeroDivisionError: division by zero

  the expectation in :ref:`test_division` when ``random_second_number`` is ``0`` should be ``'brmph?! I cannot divide by 0. Try again...'``

* I add an :ref:`exception handler<how to use try...except...else>` to the test

  .. code-block:: python
    :caption:
    :lineno-start: 43
    :emphasize-lines: 2-14

      def test_division(self):
          try:
              self.assertEqual(
                  src.calculator.divide(
                      self.random_first_number,
                      self.random_second_number
                  ),
                  self.random_first_number/self.random_second_number
              )
          except ZeroDivisionError:
              self.assertEqual(
                  src.calculator.divide(self.random_first_number, 0),
                  'brmph?! I cannot divide by 0. Try again...'
              )

  the test passes.

* I remove :ref:`the return statement` from ``a_random_number`` to go back to testing with a range of random numbers

  .. code-block:: python
    :caption:
    :linenos:

    import random
    import src.calculator
    import unittest


    def a_random_number():
        return random.triangular(-1000.0, 1000.0)


    class TestCalculator(unittest.TestCase):

  the test is still green.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_calculator.py`` and ``calculator.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``calculator``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

  the terminal_ is my friend, and shows

  .. code-block:: python

    ...\pumping_python

  I am back in the ``pumping_python`` directory_.

----

*********************************************************************************
review
*********************************************************************************

I ran tests to show that

* I can cause any :ref:`Exception<how to test that an Exception is raised>` I want with the :ref:`raise<how to raise an Exception>` keyword
* I can use the `assertRaises method`_ to catch :ref:`Exceptions<how to test that an Exception is raised>` in tests and tested these

  - :ref:`ModuleNotFoundError<what causes ModuleNotFoundError?>`
  - :ref:`NameError<test_catching_name_error>`
  - :ref:`AttributeError<what causes AttributeError?>`
  - :ref:`TypeError<what causes TypeError?>`
  - :ref:`IndexError<test_index_error>`
  - :ref:`KeyError<test_key_error>`
  - :ref:`ZeroDivisionError<test_catching_zero_division_error>`
  - :ref:`The Mother of all Exceptions<how to test that an Exception is raised>`

* I can use assertRaisesRegex_ to catch :ref:`Exceptions<how to test that an Exception is raised>` with messages
* I can use :ref:`try..except...else<how to use try...except...else>` to make programs that can choose what to do when :ref:`Exceptions<how to test that an Exception is raised>` are raised

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<how to handle Exceptions (Errors): tests and solutions>`

----

*************************************************************************************
what is next?
*************************************************************************************

* :ref:`I know how to make a Python Test Driven Development environment manually<how to make a Python Test Driven Development environment manually>`.
* :ref:`I know what an assertion is<what is an assertion?>`.
* :ref:`I know how to make functions<what is a function?>`.
* :ref:`I know what causes AttributeError<what causes AttributeError?>`.
* :ref:`how to pass values from tests to functions<telephone>`
* :ref:`what is None and NOT None<what is None?>`
* :ref:`what is True and False in Python<what are booleans?>`
* :ref:`I know how to write programs that make decisions<truth table>`
* :ref:`how to make a calculator<how to make a calculator>`
* :ref:`how to make a Python Test Driven Development environment automatically<how to make a Python Test Driven Development environment automatically>`
* :ref:`how to test that an Exception is raised with assertRaises<how to test that an Exception is raised>`
* :ref:`how to handle Exceptions in programs with try...except...else<how to handle Exceptions in programs>`

:ref:`Would you like to test TypeError?<what causes TypeError?>`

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
