.. meta::
  :description: Python coding conventions used in Pumping Python by Jacob Itegboje: CapWords class names, snake_case variable and function names, accessing object attributes and methods with self, # comments, paired enclosures (quotes, parentheses, brackets, braces, HTML tags), single/double/triple quotes for str and bytes, tuples () / tuple(), lists [] / list(), sets {element,} / set() for empty set, dictionaries/mappings {key: value} / dict(), and PEP 8.
  :keywords: Jacob Itegboje, Pumping Python, Python conventions, Python naming conventions, CapWords, snake_case, self, object attributes and methods, Python comments, enclosures, single quotes, double quotes, triple single quotes, triple double quotes, str, bytes, tuples, lists, sets, dictionaries, mappings, key-value pairs, mutable, immutable, empty set set(), empty dict dict(), PEP 8 Python, Python style guide

.. include:: /links.rst

#################################################################################
conventions
#################################################################################

Here are a few conventions to know in Python_

----

*********************************************************************************
names
*********************************************************************************

=================================================================================
CapWords
=================================================================================

----

:ref:`object<what is an object?>` names in Python_ are written in the CapWords format, where the first letter of every word in the name is capitalized, for example

.. code-block:: python

  class AnObjectName(object):

I can use any case I want. :ref:`CapWords` keeps things consistent

----

=================================================================================
how to use object methods and attributes
=================================================================================

----

:ref:`object attributes<what is an object attribute?>` and :ref:`methods<what is a method?>` can be used inside an :ref:`object<what is an object?>` with ``self``. For example

.. code-block:: python
  :emphasize-text: self

  class AnObject(object):

      an_attribute = None

      def a_method(self):
          return self.an_attribute

      def another_method(self):
          return self.a_method()

* ``a_method`` can use the ``an_attribute`` :ref:`object attribute<what is an object attribute?>` with ``self.an_attribute`` instead of ``AnObject.an_attribute``
* ``another_method`` can use the ``a_method`` :ref:`method<what is a method?>` with ``self.a_method()`` instead of ``AnObject().a_method()``

.. note:: ``self`` is Python_ convention, I can use any name I want

----

=================================================================================
snake_case
=================================================================================

----

:ref:`variable<what is a variable?>` and :ref:`function/method<what is a function?>` names are in lowercase with underscores in between when it is more than one word, for example

* :ref:`variables<what is a variable?>`

  .. code-block:: python

    variable_name = None

* :ref:`functions<what is a function?>`

  .. code-block:: python

    def function_name(*positional_arguments, **keyword_arguments):

for more details see the :PEP:`Python Style Guide <8>`

----

*********************************************************************************
comments
*********************************************************************************


Comments are made with a hashtag/pound before the thing that is commented, for example

.. code-block:: python

  # This is a comment

comments do not do anything, they are notes. Python_ ignores them

----

*********************************************************************************
enclosures
*********************************************************************************


Enclosures must be closed once opened, which means they happen in pairs, for example

* quotes

  - double quotes

    .. code-block:: python

      ""

  - triple double quotes

    .. code-block:: python

      """"""

  - single quotes

    .. code-block:: python

      ''

  - triple single quotes

    .. code-block:: python

      ''''''

* parentheses

  .. code-block:: python

    ()

* square brackets/braces

  .. code-block:: python

    []

* curly brackets/braces

  .. code-block:: python

    {}

* HTML_ tags

  .. code-block:: html

    <div></div>

  - ``<div>`` opens the :ref:`enclosure<enclosures>`
  - ``</div>`` closes the :ref:`enclosure<enclosures>`

The `Integrated Development Environment (IDE)`_ takes care of this, it automatically closes them when you open one

----

*********************************************************************************
quotes
*********************************************************************************


Quotes are for strings_ and bytes_. They can be

* single quotes

  .. code-block:: python

     'single quotes string'

    b'single quotes bytes'

* double quotes

  .. code-block:: python

     "double quotes string"

    b"double quotes bytes"

* triple single quotes to write one string_/bytes_ on many lines

  .. code-block:: python

    '''string on different lines
    with
    triple single quotes
    '''

    b'''bytes on different lines
    with
    triple single quotes
    '''

* triple double quotes to write one string_/bytes_ on many lines

  .. code-block:: python

    """string on different lines
    with
    triple double quotes
    """

    b"""bytes on different lines
    with
    triple double quotes
    """

----

.. _conventions_tuples:

*********************************************************************************
tuples
*********************************************************************************

A tuple_ is a sequence or container of :ref:`objects<what is an object?>` that cannot be changed later, this means it is immutable. It is represented with parentheses/brackets (``()``), and the things in it are separated by commas, for example

.. code-block:: python

  ()
  (0,)
  (
      1, 2.5,
      "three",
      [4, 'five']
  )

``()`` or ``tuple()`` is used for the empty tuple_.

----

.. _conventions_lists:

*********************************************************************************
lists
*********************************************************************************


A :ref:`list/array<what is a list?>` is a sequence or container of :ref:`objects<what is an object?>` that can be changed after it is defined, it is mutable. It is represented with square brackets/braces (``[]``) and the things in it are separated by commas, for example

.. code-block:: python

  []
  [0]
  [
      1, 2.5, 'three',
      (4, "five")
  ]

``[]`` or ``list()`` is used for the empty :ref:`list<what is a list?>`.

----

*********************************************************************************
sets
*********************************************************************************


A set_ is a container of :ref:`objects<what is an object?>` that has no duplicates, and is represented with curly braces/brackets (``{element,}``), for example

.. code-block:: python

  {
      1, 2.5,
      'three',
      (4, 'five')
  }

``set()`` is used for the empty set_.

----

*********************************************************************************
dictionaries/mappings
*********************************************************************************


:ref:`Dictionaries/Mappings<what is a dictionary?>` are also represented with curly braces/brackets (``{}``) and have :ref:`key-value pairs<test_items_returns_iterable_of_key_value_pairs_of_a_dictionary>`, for example

.. code-block:: python

  {}
  {
      'integer': 1,
      'floating_point': 2.5,
      'string': 'three',
      'tuple': (1, 2.5, "three", [4, 'five']),
      'list': [1, 2.5, 'three', (4, "five")],
      'set': {1, 2.5, 'three', (4, 'five')},
      'dictionary': {
          'integer': 1,
          'floating_point': 2.5,
          'string': 'three',
          'tuple': (1, 2.5, "three", [4, 'five']),
          'list': [1, 2.5, 'three', (4, "five")],
          'set': {1, 2.5, 'three', (4, 'five')},
          'dictionary': ...
      }
  }

``{}`` or ``dict()`` is used for the empty :ref:`dictionary<what is a dictionary?>`.

----

*****************************************************************************************
what is next?
*****************************************************************************************

:ref:`Click Here to see me make a Python Test Driven Development Environment<how to make a Python Test Driven Development environment manually>`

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
