.. meta::
  :description: Dot notation reference in Jacob Itegboje's Pumping Python series: concise end-of-book cheat sheet covering seven Python access patterns across modules, variables, functions, classes, attributes, and methods: module, module.variable, module.function(), module.function(*args, **kwargs), module.AnObject.attribute (class attribute and __init__ instance attribute), module.AnObject.method(), and module.AnObject.method(*args, **kwargs).
  :keywords: Jacob Itegboje, Pumping Python, Python dot notation, module, module.variable, module.function, args kwargs, AnObject, class attribute, instance attribute, __init__, Python method, Python import, end of book reference, connect the dots

.. include:: links.rst

#################################################################################
dot notation
#################################################################################

You have made it to the end of this book. Do you understand these?

* :ref:`module`
* :ref:`module.variable`
* :ref:`module.function()`
* :ref:`module.function(*args, **kwargs)`
* :ref:`module.AnObject.attribute`
* :ref:`module.AnObject.method()`
* :ref:`module.AnObject.method(*args, **kwargs)`

----

*********************************************************************************
module
*********************************************************************************

- a file_ in ``module.py``

- used in a different file_

  .. code-block:: python

    import module

----

*********************************************************************************
module.variable
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    variable = None

- used in a different file_

  .. code-block:: python

    import module

    module.variable

----

*********************************************************************************
module.function()
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    def function():
        return None

- :ref:`called<how to call a function>` in a different file_

  .. code-block:: python

    import module

    module.function()

----

*********************************************************************************
module.function(*args, **kwargs)
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    def function(*args, **kwargs):
        return None

- :ref:`called<how to call a function with input>` in a different file_

  .. code-block:: python

    import module

    module.function(*args, **kwargs)

----

*********************************************************************************
module.AnObject.attribute
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    class AnObject(object):

        attribute = None

  used in a different file_

  .. code-block:: python

    import module

    an_instance = module.AnObject()
    an_instance.attribute

- defined in ``module.py`` with ``__init__()`` :ref:`method<what is a method?>`

  .. code-block:: python

    class AnObject(object):

        def __init__(self, attribute=None):
            self.attribute = attribute

  used in a different file_ and setting the value for ``attribute``

  .. code-block:: python

    import module

    an_instance = module.AnObject(attribute='Attribute')
    an_instance.attribute

----

*********************************************************************************
module.AnObject.method()
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    class AnObject(object):

        def method(self):
            return None

- :ref:`called<how to call a function>` in a different file_

  .. code-block:: python

    import module

    an_instance = module.AnObject()
    an_instance.method()

----

*********************************************************************************
module.AnObject.method(*args, **kwargs)
*********************************************************************************

- defined in ``module.py``

  .. code-block:: python

    class AnObject(object):

        def method(self, *args, **kwargs):
            return None

- :ref:`called<how to call a function with input>` in a different file_

  .. code-block:: python

    import module

    an_instance = module.AnObject()
    an_instance.method(*args, **kwargs)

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
