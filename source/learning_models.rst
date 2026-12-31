.. meta::
  :description: Can we measure learning? Open-ended closing TDD exercise in Jacob Itegboje's Pumping Python series (project learning via makePythonTdd). Starts from the generated AssertionError (True is not false at tests/test_learning.py:7), switches to False to pass, then replaces tests/test_learning.py with three unittest methods using setUp, random.randint, and assertGreater: test_expectations_less_than_reality, test_expectations_equal_reality, and test_expectations_greater_than_reality. Hits AttributeError: module 'src.learning' has no attribute 'model' and leaves the GREEN implementation of src.learning.model(expectations, reality) for the reader before the review questions.
  :keywords: Jacob Itegboje, Pumping Python, learning model, measure learning, open-ended TDD exercise, makePythonTdd, test_learning.py, src.learning.model, TestLearning, unittest.TestCase, setUp, random.randint, assertGreater, expectations, reality, test_expectations_less_than_reality, test_expectations_equal_reality, test_expectations_greater_than_reality, AssertionError, True is not false, AttributeError, module src.learning has no attribute model, red green refactor

.. include:: /links.rst

#################################################################################
can we measure learning?
#################################################################################

What follows is an exercise in measuring learning. It is somewhat philosophical in its meaning and arithmetic_ in its representation. I am curious to know what you think and what solutions you come up with.

*********************************************************************************
An Infinite Learning Model
*********************************************************************************

=================================================================================
:red:`RED`: make it fail
=================================================================================

----

* I open a terminal_ to run :ref:`makePythonTdd` with ``learning`` as the name of the project

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        ./makePythonTdd.sh learning

    .. tab-item:: no WSL
      :sync: no_wsl

      .. code-block:: python
        :caption: terminal
        :emphasize-lines: 1

        .\makePythonTdd.ps1 learning

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 3
    :emphasize-text: test_learning

    E       AssertionError: True is not false

    tests/test_learning.py:7: AssertionError

* I open ``test_learning.py`` from the ``tests`` folder_

* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in the :ref:`assertion<what is an assertion?>`

  .. code-block:: python
    :caption: learning/tests/test_learning.py
    :lineno-start: 7
    :emphasize-lines: 1

            self.assertFalse(False)

  the test passes.

* I change the text in ``test_learning.py`` to

  .. literalinclude:: code/tests/test_learning.py
    :caption: learning/tests/test_learning.py
    :linenos:

* the terminal_ is my friend, and shows :ref:`AttributeError<what causes AttributeError?>`

  .. code-block:: shell
    :caption: terminal

    AttributeError: module 'src.learning'
                    has no attribute 'model'

----

=================================================================================
:green:`GREEN`: make it pass
=================================================================================

----

If you've gone through any of the other exercises in this book, then you have what you need to solve these problems

I would love to see your solutions, please send them to `jacobitegboje@gmail.com <jacobitegboje@gmail.com>`_

----

"And thus concludes, my concerto...". This is the end of the coding part of the book. The rest is :ref:`review<pumping python review>` of everything I showed.

Thank you for taking the time to go through the book and trusting me to be your guide. I hope you had fun.

:ref:`Would you like to see all the questions the book answers?<pumping python review>`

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
