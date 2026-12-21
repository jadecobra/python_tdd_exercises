.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): truth table: test binary operations with dictionaries. Continues the truth_table project in tests/test_binary.py using unittest and uv run pytest-watcher . --now. RED: changes the tuple of 16 binary operations in test_binary_operations to a dictionary mapping operation names to expected boolean values; terminal shows ValueError: too many values to unpack (expected 2). GREEN: adds .items() to iterate over key-value pairs and make all subtests pass. Git commit 'test_binary_operations with dictionaries'. Preview test_binary_w_dictionaries.py.
  :keywords: Jacob Itegboje, Pumping Python, truth table test binary operations with dictionaries, test_binary_operations, test_binary.py, test_binary_w_dictionaries.py, Python dictionary, dict items method, ValueError too many values to unpack, expected 2, unittest subTest, itertools.product, __getattribute__, uv run pytest-watcher, pytest-watcher, truth_table, red green refactor

.. include:: ../../links.rst

.. _binary_operations_dictionaries:

#################################################################################
truth table: test binary operations with dictionaries
#################################################################################

I want to use a :ref:`dictionary<what is a dictionary?>` in the :ref:`truth table` project for :ref:`binary operations<truth table: Binary Operations>`

*********************************************************************************
preview
*********************************************************************************

This is the test I have at the end of the chapter

.. literalinclude:: ../../code/truth_table/tests/test_binary_w_dictionaries.py
  :caption: truth_table/tests/test_binary.py
  :language: python
  :linenos:
  :lines: 1-64

----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I `change directory`_ to the :ref:`truth_table folder<truth table>` in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd truth_table

* I open ``test_binary.py`` from the ``tests`` folder_
* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

----

*********************************************************************************
test_binary_operations with dictionaries
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I change tuple_ in :ref:`test_binary_operations` to a :ref:`dictionary<what is a dictionary?>`

.. code-block:: python
  :caption: truth_table/tests/test_binary.py
  :lineno-start: 8
  :emphasize-lines: 5-7, 10-11

      def test_binary_operations(self):
          for first, second in itertools.product(
              (False, True), repeat=2
          ):
              for operation, expectation in {
                  'contradiction': False,
                  'logical_conjunction': (
                      (first, second) == (True, True)
                  ),
                  'project_second': second,
                  'converse_non_implication': (
                      (first, second) == (False, True)
                  ),

.. code-block:: python
  :caption: truth_table/tests/test_binary.py
  :lineno-start: 21
  :emphasize-lines: 1-2, 5-6

                  'negate_first': not first,
                  'logical_nand': (
                      (first, second) != (True, True)
                  ),
                  'tautology': True,
                  'logical_disjunction': (
                      (first, second) != (False, False)
                  ),

.. code-block:: python
  :caption: truth_table/tests/test_binary.py
  :lineno-start: 29
  :emphasize-lines: 1, 4, 7-8

                  'exclusive_disjunction': (
                      first != second
                  ),
                  'material_non_implication': (
                      (first, second) == (True, False)
                  ),
                  'project_first': first,
                  'converse_implication': (
                      (first, second) != (False, True)
                  ),

.. code-block:: python
  :caption: truth_table/tests/test_binary.py
  :lineno-start: 39
  :emphasize-lines: 1-2, 5-6, 9

                  'negate_second': not second,
                  'logical_nor': (
                      (first, second) == (False, False)
                  ),
                  'logical_equality': first == second,
                  'material_implication': (
                      (first, second) != (True, False)
                  ),
              }:
                  with self.subTest(
                      operation,
                      first=first, second=second
                  ):
                      self.assertEqual(
                          src.truth_table.__getattribute__(
                              operation
                          )(first, second),
                          expectation
                      )


  # Exceptions seen

the terminal_ is my friend, and shows ValueError_

.. code-block:: python
  :caption: terminal

  ValueError: too many values to unpack (expected 2)

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I add a :ref:`call<how to call a function with input>` to the :ref:`items method<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>` of the :ref:`dictionary<what is a dictionary?>`

  .. code-block:: python
    :caption: truth_table/tests/test_binary.py
    :lineno-start: 39
    :emphasize-lines: 9

                'negate_second': not second,
                'logical_nor': (
                    (first, second) == (False, False)
                ),
                'logical_equality': first == second,
                'material_implication': (
                    (first, second) != (True, False)
                ),
            }.items():
                with self.subTest(
                    operation,
                    first=first, second=second
                ):

  the test is green again.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'test_binary_operations with dictionaries'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_binary.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests
* I `change directory`_ to the parent of :ref:`truth_table`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd ..

----

*************************************************************************************
review
*************************************************************************************

I can use a :ref:`dictionary<what is a dictionary?>` and its :ref:`items method<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>` to group test cases by :ref:`key<test_keys_of_a_dictionary>`.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<Binary Operations with dictionaries: test>`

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
* :ref:`I know how to test that an Exception is raised<how to test that an Exception is raised>`.
* :ref:`I know how to use Exception handlers in programs<how to handle Exceptions in programs>`.
* :ref:`I know how to make a person with loops<how to make a person with loops>`.
* :ref:`I know how to use lists<what is a list?>`.
* :ref:`I know how to use list comprehensions<what is a list comprehension?>`.
* :ref:`I know how to use dictionaries<what is a dictionary?>`.

:ref:`Would you like to test an Infinite Learning Model?<can we measure learning?>`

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
