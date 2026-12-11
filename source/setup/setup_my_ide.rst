.. meta::
  :description: See how Jacob Itegboje sets up Visual Studio Code (VS Code) for Python Test-Driven Development (TDD) in Pumping Python. Covers two screen layouts (references on the left with stacked source code, tests, and terminal on the right; or Explorer on the left, source code and tests side by side, and the terminal at the bottom or right) plus six VS Code extensions: Code Spell Checker, indent-rainbow, Python Extension with Pylance and debugger, Dark Rainbow Theme or Semantic Rainbow Theme, VS Browser, and Remote Development for WSL or Linux. Includes links to the directory relationships bonus chapter and manual TDD environment setup.
  :keywords: Jacob Itegboje, Pumping Python, Visual Studio Code layout Python TDD, VS Code screen layout split editors, Integrated Development Environment IDE setup, VS Code terminal bottom or right, VS Code extensions Python TDD, Code Spell Checker, indent-rainbow, Python Extension Pylance debugger, Dark Rainbow Theme, Semantic Rainbow Theme, VS Browser, Remote Development WSL Linux, learn directory relationships, Python Test Driven Development for beginners

.. include:: ../links.rst

.. _VS Browser: https://marketplace.visualstudio.com/items?itemName=Phu1237.vs-browser

#################################################################################
how I set up my Integrated Development Environment (IDE)
#################################################################################



----

As of this writing I use `Visual Studio Code`_. You can download and install it or any `Integrated Development Environment (IDE)`_ you want.

----

*********************************************************************************
Screen Layout
*********************************************************************************


I split my screen depending on the use case, try different layouts to see what works best.

----

=================================================================================
for references
=================================================================================

----

I put references on the left and the `Integrated Development Environment (IDE)`_ on the right

.. image:: /_static/setup_my_ide/reference_on_left.png
  :width: 600
  :align: center
  :alt: Reference on the left

this helps when I do not have an extra screen. I can stack two editors on top of one another, `source code`_ on top, tests below, and the terminal_ below the tests

----

=================================================================================
for testing
=================================================================================

----

When working with just the `Integrated Development Environment (IDE)`_, I have these windows open

---------------------------------------------------------------------------------
explorer on left
---------------------------------------------------------------------------------

explorer on the left to see files/folder structure at once, and I can drag and drop files directly into the editor

.. image:: /_static/setup_my_ide/explorer_w_editors.png
  :width: 600
  :align: center
  :alt: Explorer with Editors

---------------------------------------------------------------------------------
2 editors
---------------------------------------------------------------------------------

editors side by side - `source code`_ on the left with tests on the right

.. image:: /_static/setup_my_ide/2_editors.png
  :width: 600
  :align: center
  :alt: Editors side by side

---------------------------------------------------------------------------------
the terminal
---------------------------------------------------------------------------------

the terminal_ to show results of the tests

* at the bottom - for most cases

  .. image:: /_static/setup_my_ide/terminal_on_bottom.png
    :width: 600
    :align: center
    :alt: Terminal window at the bottom

* to the right - when the results I am looking at in the terminal_ are too long to see in the bottom, for example when working with documentation, JSON_ or :ref:`dictionaries<what is a dictionary?>`

  .. image:: /_static/setup_my_ide/terminal_on_right.png
    :width: 600
    :align: center
    :alt: Terminal window on the right

This setup helps me answer 2 questions

* what is the same?
* what is different?

----

*********************************************************************************
visual studio code extensions
*********************************************************************************


Here are extensions I use in `Visual Studio Code`_, click on any one you like to install them

* `Code Spell Checker`_ - to catch spelling mistakes
* `indent-rainbow`_ - I like pretty colors and this makes indentation easier to see from a distance
* `Python Extension`_ - Python_ language support with Pylance_ and a Python_ debugger
* `Dark Rainbow Theme`_ or `Semantic Rainbow Theme`_ - did I mention I like pretty colors?
* `VS Browser`_ - a Browser in `Visual Studio Code`_
* `Remote Development`_ - This allows me to work with `Windows Subsystem for Linux`_ or Linux_ on any computer

----

*********************************************************************************
BONUS!!!
*********************************************************************************


I have a :ref:`GIFT<BONUS: learn directory relationships>` for you, since you made it this far. It makes moving around on your computer in the terminal_ and :ref:`the next chapter<how to make a Python Test Driven Development environment manually>` easier. This is how your computer is organized. :ref:`Click HERE for the BONUS!<BONUS: learn directory relationships>`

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
