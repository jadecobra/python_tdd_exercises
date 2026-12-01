.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): test person with generators — refactor nested for loops in test_person_object in person/tests/test_person.py into list comprehensions, a generator expression, and itertools.product. Open the person project and run tests with uv run pytest-watcher . --now. RED: add people_list list comprehension with placeholder () and self.assertEqual(people, people_list), hitting AssertionError: Lists differ. GREEN: fill inner comprehension over booleans (False, True) and year_of_birth == self.not_younger_than_18. REFACTOR: remove self.assertEqual(people, people_list), rename people_list to people, remove the original people loop, convert outer list comprehension to a generator expression (...), and replace nested loops with itertools.product(booleans, repeat=2), hitting NameError: name 'itertools' is not defined. Did you forget to import 'itertools'? before adding import itertools. Key takeaways: list comprehensions, generator expressions, and itertools.product. Next: test traffic_light with generators.
  :keywords: Jacob Itegboje, Pumping Python, test person with generators, python generators TDD, person/tests/test_person.py, uv run pytest-watcher, test_person_object, list comprehension, generator expression, itertools.product, repeat=2, import itertools, NameError name itertools is not defined, AssertionError Lists differ, self.years_of_birth, self.not_younger_than_18, booleans, nested for loops python, beginner python unittest
.. include:: ../../links.rst

.. _test person with generators:

#################################################################################
test person with generators
#################################################################################

----

I used nested :ref:`for loops<what is a for loop?>` in :ref:`test_person_object<extract test_person_object>` to make a :ref:`list<what is a list?>` with :ref:`conditions<if statements>`, which means I can use a :ref:`list comprehension<what is a list comprehension?>` because

.. code-block:: python

  a_list = []
  for item in collection:
      if condition/not condition:
          a_list.append(process(item))

can be done with

.. code-block:: python

  [
      process(item)
      for item in iterable
      if condition/not condition
  ]

----

*********************************************************************************
preview
*********************************************************************************

This is the code in :ref:`test_person_object<extract test_person_object>` at the end of the chapter

.. literalinclude:: ../../code/person/tests/test_person_w_generators.py
  :caption: person/tests/test_person.py
  :language: python
  :linenos:
  :lines: 1-4

.. literalinclude:: ../../code/person/tests/test_person_w_generators.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 26
  :lines: 26-96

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

* I open ``test_person.py`` from the ``tests`` folder_
* I use `pytest-watcher`_ to run the tests automatically

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    uv run pytest-watcher . --now

----

*********************************************************************************
test_person_object with generators
*********************************************************************************

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`list comprehension<what is a list comprehension?>` to compare with the ``people`` :ref:`list<what is a list?>` in :ref:`test_person_object<extract test_person_object>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 25
  :emphasize-lines: 20-28

      def test_person_object(self):
          self.maxDiff = None

          booleans = (False, True)
          people = []
          for year_of_birth in self.years_of_birth:
              row = []
              for is_citizen in booleans:
                  for passed_test in booleans:
                      is_not_younger_than_18 = (
                          year_of_birth == self.not_younger_than_18
                      )
                      row.append((
                          is_citizen, passed_test,
                          is_citizen and is_not_younger_than_18,
                          passed_test and is_not_younger_than_18,
                      ))
              people.append((year_of_birth, row))

          people_list = [
              (
                  year_of_birth, [
                      ()
                  ]
              )
              for year_of_birth in self.years_of_birth
          ]
          self.assertEqual(people, people_list)

          for (
              year_of_birth, inputs_outputs
          ) in people:

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError: Lists differ:
  [
      (
          XXXX,
          [
              (False, False, False, False),
              (False, True[703 chars]e)
          ]
      )
  ] != [
      (2008, [()]),
      (2009, [()]),
      (None, [()]),
      (2027.0,[35 chars]()])
  ]

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add a :ref:`list comprehension<what is a list comprehension?>` to the contents of the :ref:`list<what is a list?>` for each ``year_of_birth``

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 44
  :emphasize-lines: 4-14

          people_list = [
              (
                  year_of_birth, [
                      (
                          is_citizen, passed_test,
                          is_citizen and (
                              year_of_birth == self.not_younger_than_18
                          ),
                          passed_test and (
                              year_of_birth == self.not_younger_than_18
                          ),
                      )
                      for is_citizen in booleans
                      for passed_test in booleans
                  ]
              )
              for year_of_birth in self.years_of_birth
          ]
          self.assertEqual(people, people_list)

          for (
              year_of_birth, inputs_outputs
          ) in people:

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I remove the new :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 58

                    ]
                )
                for year_of_birth in self.years_of_birth
            ]

            for (
                year_of_birth, inputs_outputs
            ) in people:

  the test is still green.

* I change the name of the new :ref:`list<what is a list?>` from ``people_list`` to ``people``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 42
    :emphasize-lines: 3

                people.append((year_of_birth, row))

            people = [
                (
                    year_of_birth, [

  still green.

* I remove the first ``people`` :ref:`list<what is a list?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 25

        def test_person_object(self):
            self.maxDiff = None

            booleans = (False, True)
            people = [
                (
                    year_of_birth, [
                        (
                            is_citizen, passed_test,
                            is_citizen and (
                                year_of_birth == self.not_younger_than_18
                            ),
                            passed_test and (
                                year_of_birth == self.not_younger_than_18
                            ),
                        )
                        for is_citizen in booleans
                        for passed_test in booleans
                    ]
                )
                for year_of_birth in self.years_of_birth
            ]

  green.

* I change the ``people`` :ref:`list comprehension<what is a list comprehension?>` to a :ref:`generator expression<generator expressions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 28
    :emphasize-lines: 2, 19

            booleans = (False, True)
            people = (
                (
                    year_of_birth, [
                        (
                            is_citizen, passed_test,
                            is_citizen and (
                                year_of_birth == self.not_younger_than_18
                            ),
                            passed_test and (
                                year_of_birth == self.not_younger_than_18
                            ),
                        )
                        for is_citizen in booleans
                        for passed_test in booleans
                    ]
                )
                for year_of_birth in self.years_of_birth
            )

            for (
                year_of_birth, inputs_outputs
            ) in people:

  still green.

* I use :ref:`itertools.product<another way to make a generator for nested loops>` for ``is_citizen`` and ``passed_test``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 29
    :emphasize-lines: 13-17

          people = (
              (
                  year_of_birth, [
                      (
                          is_citizen, passed_test,
                          is_citizen and (
                              year_of_birth == self.not_younger_than_18
                          ),
                          passed_test and (
                              year_of_birth == self.not_younger_than_18
                          ),
                      )
                      for (
                          is_citizen, passed_test
                      ) in itertools.product(
                          booleans, repeat=2
                      )
                  ]
              )
              for year_of_birth in self.years_of_birth
          )

  the terminal_ is my friend, and shows :ref:`NameError<test_catching_name_error>`

  .. code-block:: shell
    :caption: terminal

    NameError: name 'itertools' is not defined.
               Did you forget to import 'itertools'?

* I add an `import statement`_ for itertools_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :linenos:
    :emphasize-lines: 2

    import datetime
    import itertools
    import src.person
    import unittest

  the test is green again, and complex.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'test_person_object with generators'

----

*********************************************************************************
close the project
*********************************************************************************

* I close ``test_person.py``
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

* I can use :ref:`list comprehensions<what is a list comprehension?>` to :ref:`make a list with conditions<test_making_a_list_w_conditions>`.
* I can use a :ref:`generator expression<generator expressions>` or `itertools.product`_ for nested :ref:`for loops<what is a for loop?>`.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<test person with generators: test>`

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

:ref:`Would you like to test the traffic_light project with generators?<test traffic_light with generators>`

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