.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): test traffic_light with dictionaries in the traffic_light project. Continues the Traffic Light truth table project (test_traffic_light_control). Open the existing project with cd traffic_light and run uv run pytest-watcher . --now. RED: change the outer tuple in test_traffic_light_control to a dictionary mapping 'cross' and 'parallel' phases to their test cases; terminal shows ValueError: too many values to unpack (expected 2). GREEN: add .items() to iterate key-value pairs and make tests pass. Git commit 'test_traffic_light_control with dictionaries'.
  :keywords: Jacob Itegboje, Pumping Python, test traffic_light with dictionaries, Traffic Light project, test_traffic_light_control, Python dictionary, dict items method, ValueError too many values to unpack, expected 2, uv run pytest-watcher, pytest-watcher, src.traffic_light.control, truth table, red green refactor

.. include:: ../../../links.rst

.. _test traffic_light with dictionaries:

#################################################################################
test traffic_light with dictionaries
#################################################################################

----

I want to use a :ref:`dictionary<what is a dictionary?>` in the :ref:`traffic_light` project.

*********************************************************************************
preview
*********************************************************************************

This is the code in :ref:`test_traffic_light_control` by the end of the chapter

.. literalinclude:: ../../../code/traffic_light/tests/test_traffic_light_w_dictionaries.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 12
  :lines: 12-85

----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I `change directory`_ to the :ref:`traffic_light folder<Traffic Light Control>` in the ``pumping_python`` folder_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd traffic_light

* I open ``test_traffic_light.py`` from the ``tests`` folder_
* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

----

*********************************************************************************
test_traffic_light_control with dictionaries
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I change the tuple_ in :ref:`test_traffic_light_control` to a :ref:`dictionary<what is a dictionary?>`

.. code-block:: python
  :caption: traffic_light/tests/test_traffic_light.py
  :lineno-start: 10
  :emphasize-lines: 4-17
  :emphasize-text: {

  class TestTrafficLight(unittest.TestCase):

      def test_traffic_light_control(self):
          for (red_phase, inputs_and_output) in {
              'cross': (
                  (
                      GREEN, RED, False,
                      (GREEN, RED, WALK)
                  ),
                  (
                      GREEN, RED, True,
                      (YELLOW, RED, NOT_WALK)
                  ),
                  (
                      YELLOW, RED, False,
                      (YELLOW, RED, NOT_WALK)
                  ),

.. code-block:: python
  :caption: traffic_light/tests/test_traffic_light.py
  :lineno-start: 27
  :emphasize-lines: 1-13

                  (
                      YELLOW, RED, True,
                      (RED, RED, NOT_WALK)
                  ),
                  (
                      RED, RED, False,
                      (RED, RED, NOT_WALK)
                  ),
                  (
                      RED, RED, True,
                      (RED, GREEN, NOT_WALK)
                  ),
              ),

.. code-block:: python
  :caption: traffic_light/tests/test_traffic_light.py
  :lineno-start: 40
  :emphasize-lines: 1-13

              'parallel': (
                  (
                      RED, GREEN, False,
                      (RED, GREEN, NOT_WALK)
                  ),
                  (
                      RED, GREEN, True,
                      (RED, YELLOW, NOT_WALK)
                  ),
                  (
                      RED, YELLOW, False,
                      (RED, YELLOW, NOT_WALK)
                  ),

.. code-block:: python
  :caption: traffic_light/tests/test_traffic_light.py
  :lineno-start: 53
  :emphasize-lines: 1-14
  :emphasize-text: }

                  (
                      RED, YELLOW, True,
                      (RED, RED, NOT_WALK)
                  ),
                  (
                      RED, RED, False,
                      (RED, RED, NOT_WALK)
                  ),
                  (
                      RED, RED, True,
                      (GREEN, RED, WALK)
                  ),
              ),
          }:
              for (
                  current_parallel, current_cross,
                  timer_done, expectation,
              ) in inputs_and_output:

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
    :caption: traffic_light/tests/test_traffic_light.py
    :lineno-start: 53
    :emphasize-lines: 14

                    (
                        RED, YELLOW, True,
                        (RED, RED, NOT_WALK)
                    ),
                    (
                        RED, RED, False,
                        (RED, RED, NOT_WALK)
                    ),
                    (
                        RED, RED, True,
                        (GREEN, RED, WALK)
                    ),
                ),
            }.items():
                for (
                    current_parallel, current_cross,
                    timer_done, expectation,
                ) in inputs_and_output:

  the test is green again.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'test_traffic_light_control with dictionaries'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``tests/test_traffic_light.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests
* I `change directory`_ to the parent of :ref:`traffic_light`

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

:ref:`Do you want to see all the CODE I typed in this chapter?<test traffic_light with dictionaries: test>`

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

:ref:`Would you like to test binary operations from the truth_table project with dictionaries?<truth table: test binary operations with dictionaries>`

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
