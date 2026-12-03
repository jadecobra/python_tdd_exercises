.. meta::
  :description: Beginner Python TDD tutorial (Jacob Itegboje, Pumping Python): test person with dictionaries — refactor test_person_object and test_say_hello_function in person/tests/test_person.py using a dict comprehension, .items(), and separate tests for integer vs non-integer year_of_birth. Open the person project and run tests with uv run pytest-watcher . --now. RED: compare people generator to people_dict dict comprehension (AssertionError) and iterate a dict without .items() (TypeError: cannot unpack non-iterable int object). Split test_person_object into test_person_object_when_year_of_birth_is_an_integer (raising Exception temporarily to verify subtests) and test_person_object_when_year_of_birth_is_not_an_integer (with self.assertRaisesRegex(TypeError, 'is not an integer')). Split test_say_hello_function into test_say_hello_function_when_year_of_birth_is_an_integer and test_say_hello_function_when_year_of_birth_is_not_an_integer using TestPerson attributes booleans, not_integers, and integer_years_of_birth. Next: test traffic_light with dictionaries.
  :keywords: Jacob Itegboje, Pumping Python, Python TDD tutorial, test person with dictionaries, dict comprehension Python, dictionary items() for loop, TypeError cannot unpack non-iterable int object, assertRaisesRegex unittest, split tests integer vs non-integer, pytest-watcher, subTest Python unittest, key-value pairs Python
.. include:: ../../links.rst

.. _test person with dictionaries:

#################################################################################
test person with dictionaries
#################################################################################

----

I want to use a :ref:`dictionary<what is a dictionary?>` in the :ref:`person<how to make a person with strings>` project.

----

*********************************************************************************
preview
*********************************************************************************

These are the changes I have by the end of the chapter

.. literalinclude:: ../../code/person/tests/test_person_w_dictionaries.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 7
  :lines: 7-32

.. literalinclude:: ../../code/person/tests/test_person_w_dictionaries.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 34
  :lines: 34-96

.. literalinclude:: ../../code/person/tests/test_person_w_dictionaries.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 98
  :lines: 98-133

.. literalinclude:: ../../code/person/tests/test_person_w_dictionaries.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 135
  :lines: 135-149

.. literalinclude:: ../../code/person/tests/test_person_w_dictionaries.py
  :caption: person/tests/test_person.py
  :language: python
  :lineno-start: 151
  :lines: 151-164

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
test_person_object with dictionaries
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

I add a :ref:`dictionary comprehension<dict comprehensions>` with an :ref:`assertion<what is an assertion?>` to compare with the ``people`` :ref:`generator expression<generator expressions>` in :ref:`test_person_object<extract test_person_object>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 26
  :emphasize-lines: 27-31

      def test_person_object(self):
          self.maxDiff = None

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
                      for (
                          is_citizen, passed_test
                      ) in itertools.product(
                          booleans, repeat=2
                      )
                  ]
              )
              for year_of_birth in self.years_of_birth
          )

          people_dict = {
              year_of_birth: []
              for year_of_birth in self.years_of_birth
          }
          self.assertEqual(people, people_dict)

          for (
              year_of_birth, inputs_outputs
          ) in people:

the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

.. code-block:: python
  :caption: terminal

  AssertionError:
      <generator object TestPerson.test_person_[39 chars]ab01>
      != {XXXX: [], YYYY: [],
          None: [], 2027.0: [][21 chars]: []}

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

* I change the new :ref:`assertion<what is an assertion?>` with the empty :ref:`dictionary<what is a dictionary?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 52
    :emphasize-lines: 5

            people_dict = {
                year_of_birth: []
                for year_of_birth in self.years_of_birth
            }
            self.assertEqual(people_dict, {})

            for (
                year_of_birth, inputs_outputs
            ) in people:

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {
        XXXX: [], YYYY: [],
        None: [], 2027.0: [],
        '2027': [], (2027,): []
    } != {}

* I copy the :ref:`dictionary<what is a dictionary?>` from the terminal_ and paste it as the expectation in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 52
    :emphasize-lines: 6-11

            people_dict = {
                year_of_birth: []
                for year_of_birth in self.years_of_birth
            }
            self.assertEqual(
                people_dict,
                {
                    XXXX: [], YYYY: [],
                    None: [], 2027.0: [],
                    '2027': [], (2027,): []
                }
            )

            for (
                year_of_birth, inputs_outputs
            ) in people:

  the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the :ref:`values<test_values_of_a_dictionary>` for the ``year_of_birth`` :ref:`key<test_keys_of_a_dictionary>` to the :ref:`list comprehension<what is a list comprehension?>` from the ``people`` :ref:`generator<generator expressions>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 52
    :emphasize-lines: 2-17

            people_dict = {
                year_of_birth: [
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
                for year_of_birth in self.years_of_birth
            }
            self.assertEqual(
                people_dict,
                {
                    XXXX: [], YYYY: [],
                    None: [], 2027.0: [],
                    '2027': [], (2027,): []
                }
            )

  the terminal_ shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal

    AssertionError: {
        XXXX: [
            (False, False, False, False),
            (False, Tru[693 chars]se)]
    } != {
        XXXX: [], YYYY: [],
        None: [], 2027.0: [],
        '2027'[13 chars]: []
    }

  good.

* I remove the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 63

                    for (
                        is_citizen, passed_test
                    ) in itertools.product(
                        booleans, repeat=2
                    )
                ]
                for year_of_birth in self.years_of_birth
            }

            for (
                year_of_birth, inputs_outputs
            ) in people:

* I change the name of the new :ref:`dictionary<what is a dictionary?>` from ``people_dict`` to ``people``

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 42
    :emphasize-lines: 11

                        for (
                            is_citizen, passed_test
                        ) in itertools.product(
                            booleans, repeat=2
                        )
                    ]
                )
                for year_of_birth in self.years_of_birth
            )

            people = {
                year_of_birth: [

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    TypeError: cannot unpack non-iterable int object

* I change the :ref:`for loop<what is a for loop?>` for the test to use the :ref:`items of the dictionary<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 72
    :emphasize-lines: 3

            for (
                year_of_birth, inputs_outputs
            ) in people.items():
                for (
                    is_citizen, passed_test,
                    can_vote, can_get_license,
                ) in inputs_outputs:

  green again.

* I remove the ``people`` :ref:`generator<generator expressions>` since it is no longer used

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 26

        def test_person_object(self):
            self.maxDiff = None

            booleans = (False, True)
            people = {
                year_of_birth: [

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'test_person_object with dictionaries'

----

*********************************************************************************
test_person_object_when_year_of_birth_is_not_an_integer
*********************************************************************************

The problem with :ref:`test_person_object<extract test_person_object>` is that it tests two things

* when ``year_of_birth`` is an integer_
* when ``year_of_birth`` is NOT an integer_

It would be better if I separate the tests into two so I am only testing one thing at a time.

----

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I make an :ref:`object attribute<what is an object attribute?>` for :ref:`booleans<what are booleans?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 7
    :emphasize-lines: 3

    class TestPerson(unittest.TestCase):

        booleans = (False, True)
        this_year = datetime.date.today().year
        not_younger_than_18 = this_year - 18
        younger_than_18 = this_year - 17

* I add back a test for when ``year_of_birth`` is NOT an integer_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 80

                        else:
                            self.assertEqual(
                                an_instance.say_hello(),
                                (
                                    f'Hello, my name is {self.first_name}'
                                    f' {self.last_name} and I am'
                                    f' {self.calculate_age(year_of_birth)}.'
                                )
                            )
                            self.assertEqual(
                                an_instance.can_vote(), can_vote
                            )
                            self.assertEqual(
                                an_instance.can_get_license(),
                                can_get_license
                            )


  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 97
    :emphasize-lines: 1-13

        def test_person_object_when_year_of_birth_is_not_an_integer(self):
            people = {
                year_of_birth: [
                    (is_citizen, passed_test)
                    for (is_citizen, passed_test)
                    in itertools.product(
                        self.booleans, repeat=2
                    )
                ]
                for year_of_birth in (
                    None, 2027.0, '2027', (2027,),
                )
            }

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 111
    :emphasize-lines: 1-18

            for (
                year_of_birth, inputs_outputs
            ) in people.items():
                for (
                    is_citizen, passed_test
                ) in inputs_outputs:
                    with self.subTest((
                        year_of_birth,
                        is_citizen, passed_test,
                    )):
                        src.person.Person(
                            first_name=self.first_name,
                            last_name=self.last_name,
                            sex=self.sex,
                            year_of_birth=year_of_birth,
                            is_citizen=is_citizen,
                            passed_test=passed_test
                        )

        def test_say_hello_function(self):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>` for sixteen sub tests.

  .. code-block:: python
    :caption: terminal

    TypeError: 'ABCD' is not an integer

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I add :ref:`assertRaises<another way to test if an Exception is raised>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 111
  :emphasize-lines: 7-13

          for (
              year_of_birth, inputs_outputs
          ) in people.items():
              for (
                  is_citizen, passed_test
              ) in inputs_outputs:
                  with (
                      self.subTest((
                          year_of_birth,
                          is_citizen, passed_test,
                      )),
                      self.assertRaises(TypeError),
                  ):
                      src.person.Person(
                          first_name=self.first_name,
                          last_name=self.last_name,
                          sex=self.sex,
                          year_of_birth=year_of_birth,
                          is_citizen=is_citizen,
                          passed_test=passed_test,
                      )

      def test_say_hello_function(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change :ref:`assertRaises<another way to test if an Exception is raised>` to :ref:`assertRaisesRegex<how to test the message of an Exception>` to test the message of the :ref:`Exception<how to test that an Exception is raised>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 111
    :emphasize-lines: 12-15

            for (
                year_of_birth, inputs_outputs
            ) in people.items():
                for (
                    is_citizen, passed_test
                ) in inputs_outputs:
                    with (
                        self.subTest((
                            year_of_birth,
                            is_citizen, passed_test,
                        )),
                        self.assertRaisesRegex(
                            TypeError,
                            'BOOM!!!'
                        ),
                    ):
                        src.person.Person(
                            first_name=self.first_name,
                            last_name=self.last_name,
                            sex=self.sex,
                            year_of_birth=year_of_birth,
                            is_citizen=is_citizen,
                            passed_test=passed_test,
                        )

        def test_say_hello_function(self):

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>` for sixteen sub tests

  .. code-block:: python
    :caption: terminal

    AssertionError: "BOOM!!!" does not match
                    "'ABCD' is not an integer"

* I change the message

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 117
    :emphasize-lines: 8

                    with (
                        self.subTest((
                            year_of_birth,
                            is_citizen, passed_test,
                        )),
                        self.assertRaisesRegex(
                            TypeError,
                            'is not an integer'
                        ),
                    ):

  the test passes.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_person_object_when_year_of_birth_is_not_an_integer'

----

*********************************************************************************
test_person_object_when_year_of_birth_is_an_integer
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I use years of birth that are integers_ for the :ref:`loop<what is a for loop?>` in the ``people`` :ref:`dictionary<what is a dictionary?>` in :ref:`test_person_object<extract test_person_object>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27
    :emphasize-lines: 19, 22-25

        def test_person_object(self):
            self.maxDiff = None

            booleans = (False, True)
            people = {
                year_of_birth: [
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
                        self.booleans, repeat=2
                    )
                ]
                for year_of_birth in (
                    self.not_younger_than_18,
                    self.younger_than_18
                )
            }

            for (
                year_of_birth, inputs_outputs
            ) in people.items():

  the test is still green.

* I remove the ``booleans`` :ref:`variable<what is a variable?>` from :ref:`test_person_object<extract test_person_object>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 27

        def test_person_object(self):
            self.maxDiff = None

            people = {

  still green.

* I remove the :ref:`try...except...else<how to handle Exceptions in programs>` because I no longer need it since this test now only uses years of birth that are integers_, then I add an :ref:`Exception<how to raise an Exception>` to make sure the test works

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 53
    :emphasize-lines: 10-12, 15-23
    :emphasize-text: raise Exception

            for (
                year_of_birth, inputs_outputs
            ) in people.items():
                for (
                    is_citizen, passed_test,
                    can_vote, can_get_license,
                ) in inputs_outputs:
                    with self.subTest(
                        a_person=(
                            year_of_birth,
                            is_citizen, passed_test,
                            can_vote, can_get_license,
                        )
                    ):
                        raise Exception
                        an_instance = src.person.Person(
                            first_name=self.first_name,
                            last_name=self.last_name,
                            sex=self.sex,
                            year_of_birth=year_of_birth,
                            is_citizen=is_citizen,
                            passed_test=passed_test,
                        )

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 76
    :emphasize-lines: 1-15

                        self.assertEqual(
                            an_instance.say_hello(),
                            (
                                f'Hello, my name is {self.first_name}'
                                f' {self.last_name} and I am'
                                f' {self.calculate_age(year_of_birth)}.'
                            )
                        )
                        self.assertEqual(
                            an_instance.can_vote(), can_vote
                        )
                        self.assertEqual(
                            an_instance.can_get_license(),
                            can_get_license
                        )

        def test_person_object_when_year_of_birth_is_not_an_integer(self):

  the terminal_ is my friend, and shows :ref:`Exception<how to raise an Exception>`

  .. code-block:: python
    :caption: terminal

    SUBFAILED(a_person=(XXXX, False, False, False, False)) - Exception
    SUBFAILED(a_person=(XXXX, False, True, False, True)) - Exception
    SUBFAILED(a_person=(XXXX, True, False, True, False)) - Exception
    SUBFAILED(a_person=(XXXX, True, True, True, True)) - Exception
    SUBFAILED(a_person=(YYYY, False, False, False, False)) - Exception
    SUBFAILED(a_person=(YYYY, False, True, False, False)) - Exception
    SUBFAILED(a_person=(YYYY, True, False, False, False)) - Exception
    SUBFAILED(a_person=(YYYY, True, True, False, False)) - Exception

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I remove the :ref:`raise statement<how to raise an Exception>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 61

                  with self.subTest(
                      a_person=(
                          year_of_birth,
                          is_citizen, passed_test,
                          can_vote, can_get_license,
                      )
                  ):
                      an_instance = src.person.Person(
                          first_name=self.first_name,
                          last_name=self.last_name,
                          sex=self.sex,
                          year_of_birth=year_of_birth,
                          is_citizen=is_citizen,
                          passed_test=passed_test,
                      )

the test is green again.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the name of the test to :ref:`test_person_object_when_year_of_birth_is_an_integer`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 24
    :emphasize-lines: 4

        def calculate_age(self, year_of_birth):
            return self.this_year - year_of_birth

        def test_person_object_when_year_of_birth_is_an_integer(self):
            self.maxDiff = None

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_person_object_when_year_of_birth_is_an_integer'

----

*********************************************************************************
test_say_hello_function_when_year_of_birth_is_not_an_integer
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I make an :ref:`object attribute<what is an object attribute?>` for years of birth that are not integers_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 7
    :emphasize-lines: 8-10

    class TestPerson(unittest.TestCase):

        booleans = (False, True)
        this_year = datetime.date.today().year
        not_younger_than_18 = this_year - 18
        younger_than_18 = this_year - 17

        not_integers = (
            None, 2027.0, '2027', (2027,),
        )
        years_of_birth = (
            not_younger_than_18,
            younger_than_18,
            None, 2027.0, '2027', (2027,),
        )

* I add a test for the :ref:`say_hello function<test say_hello function>` when ``year_of_birth`` is not an integer_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 150

                    else:
                        self.assertEqual(
                            reality,
                            (
                                f'Hello, my name is {self.first_name}'
                                f' {self.last_name} and I am'
                                f' {self.calculate_age(year_of_birth)}.'
                            )
                        )

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 160
    :emphasize-lines: 1-8

        def test_say_hello_function_when_year_of_birth_is_not_an_integer(self):
            for year_of_birth in self.not_integers:
                with self.subTest(year_of_birth):
                    src.person.say_hello(
                        first_name=self.first_name,
                        last_name=self.last_name,
                        year_of_birth=year_of_birth,
                    )

        def test_person_factory(self):

  the terminal_ is my friend, and shows :ref:`TypeError<what causes TypeError?>`

  .. code-block:: python
    :caption: terminal

    SUBFAILED[None] ...TypeError: 'None' is not an integer
    SUBFAILED[2027.0] ...TypeError: '2027.0' is not an integer
    SUBFAILED[2027] ...TypeError: '2027' is not an integer
    SUBFAILED[(2027,)] ...TypeError: '(2027,)' is not an integer

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I use :ref:`assertRaisesRegex<how to test the message of an Exception>` to :ref:`handle the Exception<how to handle Exceptions in tests>` and its message

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 160
  :emphasize-lines: 3-9

      def test_say_hello_function_when_year_of_birth_is_not_an_integer(self):
          for year_of_birth in self.not_integers:
              with (
                  self.subTest(year_of_birth=year_of_birth),
                  self.assertRaisesRegex(
                      TypeError,
                      'is not an integer'
                  ),
              ):
                  src.person.say_hello(
                      first_name=self.first_name,
                      last_name=self.last_name,
                      year_of_birth=year_of_birth,
                  )

      def test_person_factory(self):

the test passes.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the :ref:`for loop<what is a for loop?>` in the ``people`` :ref:`dictionary<what is a dictionary?>` in :ref:`test_person_object_when_year_of_birth_is_not_an_integer` to use the ``not_integers`` :ref:`object attribute<what is an object attribute?>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 94
    :emphasize-lines: 10

      def test_person_object_when_year_of_birth_is_not_an_integer(self):
          people = {
              year_of_birth: [
                  (is_citizen, passed_test)
                  for (is_citizen, passed_test)
                  in itertools.product(
                      self.booleans, repeat=2
                  )
              ]
              for year_of_birth in self.not_integers
          }

  the test is still green.

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_say_hello_function_when_year_of_birth_is_not_an_integer'

----

*********************************************************************************
test_say_hello_function_when_year_of_birth_is_an_integer
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I add an :ref:`object attribute<what is an object attribute?>` for years of birth that are integers_

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 14
    :emphasize-lines: 4-7

        not_integers = (
            None, 2027.0, '2027', (2027,),
        )
        integer_years_of_birth = (
            not_younger_than_18,
            younger_than_18,
        )
        years_of_birth = (
            not_younger_than_18,
            younger_than_18,
            None, 2027.0, '2027', (2027,),
        )

* I use the new :ref:`object attribute<what is an object attribute?>` in :ref:`test_say_hello_function<extract test_say_hello_function>`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 135
    :emphasize-lines: 2-3

        def test_say_hello_function(self):
            for year_of_birth in self.integer_years_of_birth:
                with self.subTest(year_of_birth):
                    try:

  the test is still green.

* I remove the :ref:`try...except...else<how to handle Exceptions in programs>` because I no longer need it since this test now only uses years of birth that are integers_, then I add an :ref:`Exception<how to raise an Exception>` to make sure the test works

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 135
    :emphasize-text: raise Exception
    :emphasize-lines: 4-16

        def test_say_hello_function(self):
            for year_of_birth in self.integer_years_of_birth:
                with self.subTest(year_of_birth):
                    raise Exception
                    self.assertEqual(
                        src.person.say_hello(
                            first_name=self.first_name,
                            last_name=self.last_name,
                            year_of_birth=year_of_birth,
                        ),
                        (
                            f'Hello, my name is {self.first_name}'
                            f' {self.last_name} and I am'
                            f' {self.calculate_age(year_of_birth)}.'
                        )
                    )

        def test_say_hello_function_when_year_of_birth_is_not_an_integer(self):

  the terminal_ is my friend, and shows :ref:`Exception<how to raise an Exception>`

  .. code-block:: python
    :caption: terminal

    SUBFAILED[XXXX] ... - Exception
    SUBFAILED[YYYY] ... - Exception

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

I remove the :ref:`raise statement<how to raise an Exception>`

.. code-block:: python
  :caption: person/tests/test_person.py
  :lineno-start: 135

      def test_say_hello_function(self):
          for year_of_birth in self.integer_years_of_birth:
              with self.subTest(year_of_birth):
                  self.assertEqual(
                      src.person.say_hello(
                          first_name=self.first_name,
                          last_name=self.last_name,
                          year_of_birth=year_of_birth,
                      ),
                      (
                          f'Hello, my name is {self.first_name}'
                          f' {self.last_name} and I am'
                          f' {self.calculate_age(year_of_birth)}.'
                      )
                  )

      def test_say_hello_function_when_year_of_birth_is_not_an_integer(self):

the test is green again.

----

=================================================================================
:yellow:`REFACTOR`: make it better
=================================================================================

----

* I change the name of the test to :ref:`test_say_hello_function_when_year_of_birth_is_an_integer`

  .. code-block:: python
    :caption: person/tests/test_person.py
    :lineno-start: 126
    :emphasize-lines: 10

                        src.person.Person(
                            first_name=self.first_name,
                            last_name=self.last_name,
                            sex=self.sex,
                            year_of_birth=year_of_birth,
                            is_citizen=is_citizen,
                            passed_test=passed_test,
                        )

        def test_say_hello_function_when_year_of_birth_is_an_integer(self):
            for year_of_birth in self.integer_years_of_birth:
                with self.subTest(year_of_birth):

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1-2

    git commit -am \
    'add test_say_hello_function_when_year_of_birth_is_an_integer'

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

* I can use :ref:`dictionaries<what is a dictionary?>` to represent complex information with :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`.
* I separated the tests into what happens when ``year_of_birth`` is an integer_ or NOT.
* I did not separate :ref:`test_person_factory<extract test_person_factory>` the same way. I know you can do it.
* I still do not have tests for when ``first_name``, ``last_name`` and ``sex`` are not strings. I know you can do it.

----

*************************************************************************************
code from the chapter
*************************************************************************************

:ref:`Do you want to see all the CODE I typed in this chapter?<test person with dictionaries: test>`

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
* :ref:`I know how to use dictionaries<what is a dictionary?>`.

:ref:`Would you like to test the traffic_light project with dictionaries?<test traffic_light with dictionaries>`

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