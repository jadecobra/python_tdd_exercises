.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): test functions with None. Open the functions project (test_functions.py after test functions with unittest) and uv run pytest-watcher . --now — 12 passed. In test_making_a_function_w_pass, test_making_a_function_w_return, test_making_a_function_w_return_none, test_what_happens_after_functions_return, and test_identity_function: add assertIsNotNone → AssertionError: unexpectedly None; change it to assertIsNone; remove the commented line, the assert_is_none helper call, and self.assertIs(..., None). Then delete unused assert_is_none. git commit -am 'use assertIsNone'. Review: assertIsNone / assertIsNotNone stand in for assertIs(x, None) / assertIsNot(x, None). What is next: test the person project with conditions.
  :keywords: Jacob Itegboje, Pumping Python, test functions with None, functions_w_none, assertIsNone, assertIsNotNone, assertIs, assertIsNot, unexpectedly None, AssertionError unexpectedly None, assert_is_none, test_making_a_function_w_pass, test_making_a_function_w_return, test_making_a_function_w_return_none, return_leaves_the_function, test_identity_function, identity None, w_pass w_return, unittest TestCase, uv run pytest-watcher . --now, 12 passed, red green refactor, remove the commented lines, git commit -am use assertIsNone, test_functions.py, another way to test if something is None

.. include:: ../links.rst

#################################################################################
test functions with None
#################################################################################

I want to use the :ref:`assertIsNotNone<another way to test if something is NOT None>` and :ref:`assertIsNone methods<another way to test if something is None>` for the :ref:`assertions<what is a function?>` that check if the result of a :ref:`function call<how to call a function>` is :ref:`None<what is None?>`.

----

*********************************************************************************
preview
*********************************************************************************

I have these tests by the end of the chapter

.. literalinclude:: ../code/functions/tests/test_functions_w_none.py
  :caption: functions/tests/test_functions.py
  :language: python
  :linenos:
  :lines: 1-15

.. literalinclude:: ../code/functions/tests/test_functions_w_none.py
  :caption: functions/tests/test_functions.py
  :language: python
  :lineno-start: 17
  :lines: 17-26

.. literalinclude:: ../code/functions/tests/test_functions_w_none.py
  :caption: functions/tests/test_functions.py
  :language: python
  :lineno-start: 28
  :lines: 28-39

----

*********************************************************************************
open the project
*********************************************************************************

* I open a terminal_
* I change directory_ to the project

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd functions

  the terminal_ shows I am in the ``functions`` folder_

  .. code-block:: python
    :caption: terminal

    .../pumping_python/functions

* I open ``test_functions.py`` from the ``tests`` folder_

* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

  the terminal_ shows

  .. code-block:: python

    test_functions.py ............                      [100%]

    =================== 12 passed in J.KLs ===================

----

*********************************************************************************
test w_pass with assertIsNone
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNotNone<another way to test if something is NOT None>` in :ref:`test_making_a_function_w_pass`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 18
  :emphasize-lines: 4

      def test_making_a_function_w_pass(self):
          assert_is_none(src.functions.w_pass())
          self.assertIs(src.functions.w_pass(), None)
          self.assertIsNotNone(src.functions.w_pass())

      def test_making_a_function_w_return(self):

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to :ref:`assertIsNone<another way to test if something is None>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 18
  :emphasize-lines: 4-5

      def test_making_a_function_w_pass(self):
          assert_is_none(src.functions.w_pass())
          self.assertIs(src.functions.w_pass(), None)
          # self.assertIsNotNone(src.functions.w_pass())
          self.assertIsNone(src.functions.w_pass())

      def test_making_a_function_w_return(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

I remove the commented line, the :ref:`call<how to call a function with input>` to my :ref:`assert_is_none function<extract assert_is_none function>` and ``self.assertIs(src.functions.w_pass(), None)`` from :ref:`test_making_a_function_w_pass` since they are repetitions

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 18

      def test_making_a_function_w_pass(self):
          self.assertIsNone(src.functions.w_pass())

      def test_making_a_function_w_return(self):

----

*********************************************************************************
test w_return with assertIsNone
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNotNone<another way to test if something is NOT None>` in :ref:`test_making_a_function_w_return`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 21
  :emphasize-lines: 6

      def test_making_a_function_w_return(self):
          assert_is_none(src.functions.w_return())
          self.assertIs(
              src.functions.w_return(), None
          )
          self.assertIsNotNone(src.functions.w_return())

      def test_making_a_function_w_return_none(self):

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to :ref:`assertIsNone<another way to test if something is None>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 21
  :emphasize-lines: 6-7

      def test_making_a_function_w_return(self):
          assert_is_none(src.functions.w_return())
          self.assertIs(
              src.functions.w_return(), None
          )
          # self.assertIsNotNone(src.functions.w_return())
          self.assertIsNone(src.functions.w_return())

      def test_making_a_function_w_return_none(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

I remove the commented line, the :ref:`call<how to call a function with input>` to my :ref:`assert_is_none function<extract assert_is_none function>` and ``self.assertIs(src.functions.w_return(), None)`` from :ref:`test_making_a_function_w_return`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 21

      def test_making_a_function_w_return(self):
          self.assertIsNone(src.functions.w_return())

      def test_making_a_function_w_return_none(self):

----

*********************************************************************************
test w_return_none with assertIsNone
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNotNone<another way to test if something is NOT None>` in :ref:`test_making_a_function_w_return_none`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 24
  :emphasize-lines: 6

      def test_making_a_function_w_return_none(self):
          assert_is_none(src.functions.w_return_none())
          self.assertIs(
              src.functions.w_return_none(), None
          )
          self.assertIsNotNone(src.functions.w_return_none())

      def test_what_happens_after_functions_return(self):

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to :ref:`assertIsNone<another way to test if something is None>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 24
  :emphasize-lines: 6-7

      def test_making_a_function_w_return_none(self):
          assert_is_none(src.functions.w_return_none())
          self.assertIs(
              src.functions.w_return_none(), None
          )
          # self.assertIsNotNone(src.functions.w_return_none())
          self.assertIsNone(src.functions.w_return_none())

      def test_what_happens_after_functions_return(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

I remove the commented line, the :ref:`call<how to call a function with input>` to my :ref:`assert_is_none function<extract assert_is_none function>` and ``self.assertIs(src.functions.w_return_none(), None)`` from :ref:`test_making_a_function_w_return_none`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 24

      def test_making_a_function_w_return_none(self):
          self.assertIsNone(src.functions.w_return_none())

      def test_what_happens_after_functions_return(self):

----

*********************************************************************************
test return_leaves_the_function with assertIsNone
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNotNone<another way to test if something is NOT None>` in :ref:`test_what_happens_after_functions_return`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 27
  :emphasize-lines: 9-11

      def test_what_happens_after_functions_return(self):
          assert_is_none(
              src.functions.return_leaves_the_function()
          )
          self.assertIs(
              src.functions.return_leaves_the_function(),
              None
          )
          self.assertIsNotNone(
              src.functions.return_leaves_the_function()
          )

      def test_constant_function(self):

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to :ref:`assertIsNone<another way to test if something is None>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 27
  :emphasize-lines: 9-10

      def test_what_happens_after_functions_return(self):
          assert_is_none(
              src.functions.return_leaves_the_function()
          )
          self.assertIs(
              src.functions.return_leaves_the_function(),
              None
          )
          # self.assertIsNotNone(
          self.assertIsNone(
              src.functions.return_leaves_the_function()
          )

      def test_constant_function(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

I remove the commented line, the :ref:`call<how to call a function with input>` to my :ref:`assert_is_none function<extract assert_is_none function>` and ``self.assertIs(src.functions.return_leaves_the_function(), None)`` from :ref:`test_what_happens_after_functions_return`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 27

      def test_what_happens_after_functions_return(self):
          self.assertIsNone(
              src.functions.return_leaves_the_function()
          )

      def test_constant_function(self):

----

*********************************************************************************
test identity with assertIsNone
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`call<how to call a function with input>` to :ref:`assertIsNotNone<another way to test if something is NOT None>` in :ref:`test_identity_function`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 32
  :emphasize-lines: 11

      def test_constant_function(self):
          self.assertEqual(
              src.functions.constant(), 'the same thing'
          )

      def test_identity_function(self):
          assert_is_none(src.functions.identity(None))
          self.assertIs(
              src.functions.identity(None), None
          )
          self.assertIsNotNone(src.functions.identity(None))
          self.assertEqual(
              src.functions.identity(object), object
          )

      def test_why_use_a_function(self):

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: unexpectedly None

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I change :ref:`assertIsNotNone<another way to test if something is NOT None>` to :ref:`assertIsNone<another way to test if something is None>`

.. code-block:: python
  :caption: functions/tests/test_functions.py
  :lineno-start: 37
  :emphasize-lines: 6-7

      def test_identity_function(self):
          assert_is_none(src.functions.identity(None))
          self.assertIs(
              src.functions.identity(None), None
          )
          # self.assertIsNotNone(src.functions.identity(None))
          self.assertIsNone(src.functions.identity(None))
          self.assertEqual(
              src.functions.identity(object), object
          )

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the commented line, the :ref:`call<how to call a function with input>` to my :ref:`assert_is_none function<extract assert_is_none function>` and ``self.assertIs(src.functions.identity(None), None)`` from :ref:`test_identity_function`

  .. code-block:: python
    :caption: functions/tests/test_functions.py
    :lineno-start: 37

        def test_identity_function(self):
            self.assertIsNone(src.functions.identity(None))
            self.assertEqual(
                src.functions.identity(object), object
            )

        def test_why_use_a_function(self):

* I remove my :ref:`assert_is_none function<extract assert_is_none function>` since it is no longer used

  .. code-block:: python
    :caption:
    :linenos:

    import src.functions
    import unittest


    class TestFunctions(unittest.TestCase):

* I open a new terminal_ then change directories to ``functions``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd functions

* I add a git_ commit message in the new terminal_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am 'use assertIsNone'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_functions.py``
* I click in the terminal_ where the tests are running
* I use :kbd:`q` on the keyboard to leave the tests. The terminal_ goes back to the command line.

* I `change directory`_ to the parent of ``functions``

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

I can use :ref:`assertIsNone<another way to test if something is None>` and :ref:`assertIsNotNone methods<another way to test if something is NOT None>` for :ref:`assertions<what is an assertion?>` that test if something is :ref:`None<what is None?>` or not - ``assertIs(x, None)`` and ``assertIsNot(x, None)``.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<test functions with None: tests>`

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
* :ref:`I know how to make a person with an object<how to make a person with an object>`.
* :ref:`I know that everything in Python is an object<what is an object?>`.
* :ref:`I know how to use the unittest library<another way to write tests>`.
* :ref:`I know how to use the datetime library<test person with datetime>`.
* :ref:`I know what None is<what is None?>`.

:ref:`Would you like to test the person project with conditions?<how to make a person with conditions>`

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