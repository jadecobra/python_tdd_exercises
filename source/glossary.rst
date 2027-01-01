.. meta::
  :description: Starter glossary for Pumping Python by Jacob Itegboje: beginner definitions for TDD, RED/GREEN/REFACTOR, assertRaises, subTest, truthy, falsy, None, KeyError, and TypeError with direct links to chapters and tests.
  :keywords: Pumping Python, starter glossary, Python TDD glossary, TDD, RED GREEN REFACTOR, assertRaises, subTest, truthy, falsy, None, KeyError, TypeError, Python beginner definitions

.. include:: /links.rst

.. _glossary:

#################################################################################
starter glossary
#################################################################################

Plain definitions for key terms and `Python`_ ideas used across this book.

----

.. glossary::

  TDD
    `Test Driven Development`_ is a way to write software with a focus on tests. You write a test for an idea first, and the test result tells you if you are closer to your goal or not. See :ref:`what is Test Driven Development (TDD)?` in :doc:`/make_tdd/index`.

  RED/GREEN/REFACTOR
    The three-step `Test Driven Development`_ cycle: :red:`RED` (write a test that fails to prove the test works), :green:`GREEN` (write the simplest code that makes the test pass), and :yellow:`REFACTOR` (improve the code or test without changing what it does, usually by `removing duplication`_). See :ref:`what is the Test Driven Development cycle?` in :doc:`/make_tdd/index`.

  assertRaises
    A ``unittest.TestCase`` method used with a `with statement`_ (``with self.assertRaises(...):``) to check that the code inside its block raises the expected `Exception`_. See :ref:`another way to test if an Exception is raised` in :doc:`/exceptions/exception_handling/exception_handling_tests`.

  subTest
    A ``unittest.TestCase`` method used inside a `for loop`_ (``with self.subTest(...):``) so each loop item runs as its own subtest and shows which input failed instead of stopping the loop on the first failure. See :ref:`the subTest method` in :doc:`/how_to/make_person/make_person_w_loops`.

  truthy
    An :ref:`object<what is an object?>` that Python_ treats as ``True`` in a condition or when passed to ``bool(...)``, such as non-zero numbers and non-empty strings_, tuples_, :ref:`lists<what is a list?>`, sets_, and :ref:`dictionaries<what is a dictionary?>`. See :ref:`extract assert_is_truthy method` in :doc:`/basic_objects/booleans/booleans` and :doc:`/basic_objects/booleans/booleans_w_loops`.

  falsy
    An :ref:`object<what is an object?>` that Python_ treats as ``False`` in a condition or when passed to ``bool(...)``, such as ``None``, ``0``, ``0.0``, and empty containers (``''``, ``()``, ``[]``, ``set()``, ``{}``). See :ref:`extract assert_is_falsy method` in :doc:`/basic_objects/booleans/booleans` and :doc:`/basic_objects/booleans/booleans_w_loops`.

  None
    Python_'s :ref:`object<what is an object?>` for no value, and the default value a :ref:`function<what is a function?>` returns when it has no ``return`` value. See :ref:`what is None?` in :doc:`/basic_objects/none/none`.

  KeyError
    An `Exception`_ raised when you look up or remove a :ref:`key<test_keys_of_a_dictionary>` that is not in a :ref:`dictionary<what is a dictionary?>`, such as with ``[]`` or ``pop()`` without a default value. See :ref:`test_key_error` in :doc:`/basic_objects/dictionaries` and :ref:`test_catching_key_error` in :doc:`/exceptions/exception_handling/exception_handling_tests`.

  TypeError
    An `Exception`_ raised when an :ref:`object<what is an object?>` is used in a way it does not support, such as calling something that cannot be called or passing the wrong arguments to a :ref:`function<what is a function?>`. See :ref:`what causes TypeError?` in :doc:`/exceptions/TypeError/TypeError` and :ref:`test_catching_type_error` in :doc:`/exceptions/exception_handling/exception_handling_tests`.
