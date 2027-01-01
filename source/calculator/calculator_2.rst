.. meta::
  :description: Learn Test-Driven Development in Python by building a calculator from scratch. This tutorial covers writing tests, handling exceptions, and refactoring.
  :keywords: Jacob Itegboje, python tdd calculator tutorial, test driven development python example, python calculator tutorial for beginners, python tdd workflow, python unit testing tutorial, how to build a calculator 1n python step-by-step, python test driven development with pytest, python programming projects for beginners

.. include:: ../links.rst

#################################################################################
how to make a calculator 2
#################################################################################

I want to use :ref:`assertRaises<another way to test if an Exception is raised>` to make sure :ref:`test_division` from the :ref:`calculator project<how to make a calculator>` raises :ref:`ZeroDivisionError<test_catching_zero_division_error>`

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/calculator/tests/test_calculator_2.py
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

  .. code-block:: shell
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
test catching ZeroDivisionError in test_calculator.py
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a new :ref:`assertion<what is an assertion?>` to show that the ``divide`` :ref:`function<what is a function?>` raises :ref:`ZeroDivisionError<test_catching_zero_division_error>` when I try to divide a number by ``0``

.. code-block:: python
  :caption:
  :lineno-start: 42
  :emphasize-lines: 9

      def test_division(self):
          self.assertEqual(
              src.calculator.divide(
                  self.random_first_number,
                  self.random_second_number
              ),
              self.random_first_number/self.random_second_number
          )
          src.calculator.divide(self.random_first_number, 0)


  # Exceptions seen

the terminal_ is my friend, and shows :ref:`ZeroDivisionError<test_catching_zero_division_error>`

.. code-block:: shell
  :caption: terminal

  ZeroDivisionError: float division by zero

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add :ref:`assertRaises<another way to test if an Exception is raised>`

.. code-block:: python
  :caption:
  :lineno-start: 48
  :emphasize-lines: 3-4

              self.random_first_number/self.random_second_number
          )
          with self.assertRaises(ZeroDivisionError):
              src.calculator.divide(self.random_first_number, 0)


  # Exceptions seen

the test passes.

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_calculator.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``calculator``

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

I can use :ref:`assertRaises<another way to test if an Exception is raised>` to catch :ref:`Exceptions<how to test that an Exception is raised>` in tests and tested these

* :ref:`ModuleNotFoundError<what causes ModuleNotFoundError?>`
* :ref:`NameError<test_catching_name_error>`
* :ref:`AttributeError<what causes AttributeError?>`
* :ref:`TypeError<what causes TypeError?>`
* :ref:`IndexError<test_index_error>`
* :ref:`KeyError<test_key_error>`
* :ref:`ZeroDivisionError<test_catching_zero_division_error>` and
* :ref:`The Mother of all Exceptions<how to test that an Exception is raised>`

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
* :ref:`how to make a Python Test Driven Development environment automatically<how to make a Python Test Driven Development environment automatically>` and
* :ref:`how to test that an Exception is raised with assertRaises<how to test that an Exception is raised>`

:ref:`Would you like to test handling Exceptions in programs?<how to handle Exceptions in programs>`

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
