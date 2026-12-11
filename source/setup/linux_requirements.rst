.. meta::
  :description: Install Linux and Windows Subsystem for Linux (WSL) requirements for Python Test-Driven Development (TDD) in Jacob Itegboje's Pumping Python. Step-by-step Debian terminal commands using apt to update packages, install python3, python3-venv, curl, uv, tree, and git, and configure git user.email and user.name before setting up your IDE.
  :keywords: Jacob Itegboje, Pumping Python, Linux Python setup, Windows Subsystem for Linux WSL Python setup, Debian apt update, apt full-upgrade, sudo apt install python3 python3-venv, install curl Linux, install uv Python package manager, source $HOME/.local/bin/env, sudo apt install tree, sudo apt install git, git config --global user.email, git config --global user.name, Python TDD setup for beginners

.. include:: ../links.rst

.. _curl: https://curl.se/

#################################################################################
Linux/Windows Subsystem for Linux requirements
#################################################################################

----

.. attention:: Do this only if you are using Linux_ or `Windows Subsystem for Linux`_. :ref:`Users with Windows without Windows Subsystem for Linux go here<Windows without Windows Subsystem for Linux requirements>`, :ref:`Users with MacOS go here<MacOS requirements>`

* Open a terminal_ then type this to update the `Linux package manager`_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt update

  - ``sudo`` means ``superuser do``
  - ``superuser`` is an account on the computer that has higher permissions to do things like change system files
  - apt_ is the `Linux package manager`_, it is used to install Linux_ software packages on Debian_ based systems

* I always do a full upgrade (you do not have to)

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt full-upgrade --yes

* type this in the terminal_ to install Python_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt install python3 python3-venv --yes

* type this in the terminal_ to install curl_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt install curl --yes

* type this to install the `uv Python package manager`_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    curl -LsSf https://astral.sh/uv/install.sh | sh

  after it installs, there is a message about adding it to your path, run this in the terminal_

  .. code-block:: shell
    :caption: terminal
    :emphasize-lines: 1

    source $HOME/.local/bin/env

  uv_ is a program_ that is used to install `Python packages`_

* use apt_ to install tree_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt install tree --yes

  tree_ is a program for showing :ref:`directory structure<BONUS: learn directory relationships>` as a tree

* use apt_ to install git_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt install git --yes

  git_ is a program for keeping track of changes I make in a project, it might already be installed.

* configure git_ so it knows who you are

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git config --global user.email EMAIL_ADDRESS@DOMAIN.com

  where ``EMAIL_ADDRESS@DOMAIN.com`` is your email

* configure name that git_ should use for you

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git config --global user.name USERNAME

  - where ``USERNAME`` is the name you want git_ to use
  - put quotes (``''``) around names with spaces

----

*************************************************************************************
what is next?
*************************************************************************************

:ref:`Click Here to setup your Integrated Development Environment the same way I set mine up<how I set up my Integrated Development Environment (IDE)>`
