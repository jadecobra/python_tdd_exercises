.. meta::
  :description: Install MacOS requirements for Python Test-Driven Development (TDD) in Jacob Itegboje's Pumping Python. Step-by-step terminal commands to install Homebrew (brew), add brew to your PATH, install the uv Python package manager, and install tree before setting up your Integrated Development Environment (IDE).
  :keywords: Jacob Itegboje, Pumping Python, MacOS Python setup, install Homebrew MacOS, brew install uv, brew install tree, uv Python package manager, Homebrew PATH setup, MacOS terminal setup, Python TDD setup for beginners

.. include:: ../links.rst

.. _Xcode Command Line Tools: https://developer.apple.com/xcode/resources/

#################################################################################
MacOS requirements
#################################################################################

.. attention:: Do this only if you are using a MacOS_ computer. Windows_ users do :ref:`Linux/Windows Subsystem for Linux requirements` or :ref:`Windows without Windows Subsystem for Linux requirements`

* copy and paste this in a terminal_ to install brew_ (The Missing Package Manager for MacOS), if you do not have it already

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

  the terminal_ is my friend, and shows instructions about how to add brew_ to your path

* after installation it has instructions, copy and paste the 3 lines it shows in the terminal_ then use :kbd:`return` on the keyboard to run it, the terminal_ will not show anything if the commands run successfully

* Open a terminal_ then type this to install the `uv Python package manager`_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    brew install uv

  uv_ is a program_ that is used to install `Python packages`_

* use brew_ to install tree_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    brew install tree

  tree_ is a program for showing :ref:`directory structure<BONUS: learn directory relationships>` as a tree

----

*************************************************************************************
what is next?
*************************************************************************************

:ref:`Click Here to setup your Integrated Development Environment the same way I set mine up<how I set up my Integrated Development Environment (IDE)>`
