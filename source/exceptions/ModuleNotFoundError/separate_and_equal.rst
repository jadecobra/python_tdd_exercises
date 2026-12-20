.. meta::
  :description: Hub page for the "separate and equal" chapters in Jacob Itegboje's Pumping Python TDD series. Move functions out of the test file and into another Python module, then use the import statement to keep tests and solutions separate. Links prerequisites (manual TDD setup, Python modules, automatic test runs, assertions, functions, strings, TypeError, telephone) and the separation chapters (separate and equal functions, separate and equal telephone, separate and equal TypeError).
  :keywords: Jacob Itegboje, Pumping Python, separate and equal, separate tests from solutions, Python module, import statement, ModuleNotFoundError, TDD, unittest, separate and equal functions, separate and equal telephone, separate and equal TypeError

.. include:: ../../links.rst

#################################################################################
separate and equal
#################################################################################

All the :ref:`functions<what is a function?>` I have written so far have been in the same file_ as the tests. Some are in the same :ref:`function<what is a function?>` as the :ref:`assertions<what is an assertion?>`.

In earlier tests I found it better to keep helper :ref:`functions<what is a function?>` outside test :ref:`functions<what is a function?>` so that they could be :ref:`called<how to call a function with input>` from anywhere in the file_.

I can also place them in another :ref:`module<what is a module?>`, then use the `import statement`_ to bring in the :ref:`module<what is a module?>` and use the :ref:`function<what is a function?>`. This helps me keep tests and solutions separate.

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

Would you like to test separating tests from solutions in the other projects?

.. toctree::
  :titlesonly:
  :maxdepth: 1

  ../../functions/functions_w_separation
  ../../how_to/telephone/telephone_w_separation
  ../../exceptions/TypeError/TypeError_w_separation

:ref:`click here to see me separate the tests from the solutions in the functions project<separate and equal functions>`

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
