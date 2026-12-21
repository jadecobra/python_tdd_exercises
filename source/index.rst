.. meta::
  :trustpilot-one-time-domain-verification-id: 00471299-b9f2-45a0-a5e5-c5cfc356c9a1
  :description: Pumping Python by Jacob Itegboje: hands-on Test-Driven Development (TDD) exercises in Python for beginners and working developers. Build projects step by step with RED/GREEN/REFACTOR using uv, unittest, and pytest-watcher—starting from computer setup and manual TDD environments through functions, classes and objects, datetime, conditionals, loops, None, booleans, truth tables, lists, list comprehensions, and dictionaries. Includes chapters on AssertionError, AttributeError, ModuleNotFoundError, TypeError, IndexError, KeyError, NameError, and ValueError, plus a catalog of tests, full book code, chapter videos, and small-group live Hatch cohorts.
  :keywords: Jacob Itegboje, Pumping Python, Python Test Driven Development for beginners, Python TDD exercises and solutions, learn Python with TDD, how to solve problems with Python TDD, RED GREEN REFACTOR Python, unittest and pytest-watcher tutorial, uv Python project setup, Python functions objects classes TDD, make a person Python project, Python basic objects None booleans lists dictionaries, list comprehensions TDD, Python truth table projects, Python exceptions tutorial AssertionError AttributeError ModuleNotFoundError TypeError IndexError KeyError NameError ValueError, catalog of Python tests, Pumping Python Hatch course, Kent Beck TDD Martin Fowler Refactoring

.. include:: /links.rst

#################################################################################
pumping python: how I solve problems with test driven development
#################################################################################

----

Welcome to `Pumping Python`_. My name is Jacob Itegboje and these are `Test Driven Development`_ exercises that helped me use the Python_ programming language for more than a decade.

I have tried different ways of learning - from books, courses, videos and exercises to working on personal projects. I find that the most effective way to learn is to build something.

Of all the things I tried, the thing that helped me build and learn most effectively was `Test Driven Development`_, which is a way to write software with a focus on tests. I write tests for ideas to get what I want, and the results tell me if I am closer to what I want or not. I repeat the process until I get what I want, which kind of feels like the scientific method.

I find that sometimes when I am working on a project and have an idea, I remember I have a test for that idea in another project and can go back to run it or write a new test.

I recommend `Test Driven Development by Example`_ by `Kent Beck`_ and Refactoring_ by `Martin Fowler`_. They both influenced the way I write programs_.

*********************************************************************************
table of contents
*********************************************************************************

.. toctree::
  :titlesonly:
  :maxdepth: 2

  self
  hatches/index
  start here<setup/index>
  conventions
  make TDD manually<make_tdd/make_tdd_manually>
  functions/functions
  make a person with strings<how_to/make_person/make_person_w_strings>
  functions/functions_w_input
  make a person with f-strings<how_to/make_person/make_person_w_fstrings>
  make a person with an object<how_to/make_person/make_person_w_class>
  unittest/unittest
  make a person with datetime<how_to/make_person/make_person_w_datetime>
  basic_objects/none/none
  make a person with conditions<how_to/make_person/make_person_w_conditions>
  make TDD with variables<make_tdd/make_tdd_automatically_w_variables>
  make a person with exceptions<how_to/make_person/make_person_w_exceptions>
  make a person with loops<how_to/make_person/make_person_w_loops>
  basic_objects/lists/index
  basic_objects/lists/list_comprehensions
  basic_objects/dictionaries
  learning_models
  questions the book answers<review>
  make TDD manually<make_tdd/make_tdd_manually>

  connect the dots<dot_notation>
  all the projects<projects>
  exceptions/index
  basic_objects/index
  how to<how_to/index>
  catalog of tests<catalog_of_tests>
  all the code in this book<catalog_of_code>
  learning_models
  what do people think of this?<reviews>

----

*********************************************************************************
who is this for?
*********************************************************************************

* If you are interested in Python_, this is for you
* If you just started your journey, CONGRATULATIONS! You picked Python_ from the list of `Programming Languages`_ out there, celebrate it, this is for you.
* If you are new to `Test Driven Development`_ in Python_, this is for you
* If you have been telling yourself, "I will learn Python_ some day", today is some day, this is for you
* If you already use Python_ and do not know any of the :ref:`Exceptions<how to test that an Exception is raised>` below, this is for you

  - :ref:`AssertionError<what is an assertion?>`
  - :ref:`AttributeError<what causes AttributeError?>`
  - :ref:`IndexError<test_index_error>`
  - :ref:`KeyError<test_key_error>`
  - :ref:`ModuleNotFoundError<what is a module?>`
  - :ref:`NameError<test_catching_name_error>`
  - :ref:`TypeError<what causes TypeError?>`
  - :ref:`ValueError<raise ValueError when age is greater than 120 or less than 0>`

*********************************************************************************
how can I use this?
*********************************************************************************

:ref:`Start Here<start here>` to setup your computer for development, each chapter suggests the next chapter to do, or you can choose how you go through the chapters based on what you like.

Here are a few things I would do if I were in your shoes to make the process more fun

* type out the code portions of a chapter without copying and pasting - this increases my typing speed and helps me see the difference between two things faster

  .. tip:: You can take a typing test at https://www.keybr.com/typing-test before and after you go through the book to see how it affects your typing speed

* at the end of a chapter, delete the tests and try to write them from memory or use the solution as a guide - this builds my memory skills
* close the tests at the end of a chapter, delete the solution and try to write one with the terminal_ response as a guide - this helps you build a better relationship with the terminal_ (my best friend when programming)
* try to write solutions using the tests from the :ref:`catalog_of_tests` as a guide - this builds my problem solving skills
* try adding tests for any ideas I get as I go through a chapter, the sooner you start writing tests the better, since it needs a different way of thinking - this builds my testing skills
* I would not quit until I get to the end of a chapter, especially when it gets hard, this is part of the experience when learning to solve problems, things get harder before they get easy because there is a lot of failure. I can always walk away to go do something different for a while, then come back and try again - this helps with being able to do hard things

If you take one small step at a time you eventually get where you want to go


----

*********************************************************************************
join a HATCH with other Python Pumpers
*********************************************************************************

If you would like to work with me, I teach this course from Monday to Friday every week in groups of five. You can :ref:`sign up for the course here<join a HATCH>`

----

`Read what other people think about the book here <https://www.trustpilot.com/review/pumpingpython.com>`_

----
