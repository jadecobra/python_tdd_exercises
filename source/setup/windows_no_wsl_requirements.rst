.. meta::
  :description: Install Windows without Windows Subsystem for Linux (WSL) requirements for Python Test-Driven Development (TDD) in Jacob Itegboje's Pumping Python. Download and install Python and git for Windows, then run the PowerShell command to install the uv Python package manager before setting up your Integrated Development Environment (IDE).
  :keywords: Jacob Itegboje, Pumping Python, Windows Python setup without WSL, install Python on Windows, download and install git Windows, PowerShell install uv, uv Python package manager, ExecutionPolicy ByPass, irm astral.sh uv install.ps1 iex, Windows TDD setup for beginners

.. include:: ../links.rst

.. _download and install Python: https://www.python.org/downloads/

#################################################################################
Windows without Windows Subsystem for Linux requirements
#################################################################################

.. attention:: Do this only if you are using Windows_ and could not install `Windows Subsystem for Linux`_

* `download and install Python`_

* Select ``"Add python.exe to PATH"`` in the Python_ installer

* `download and install git`_, a program_ for keeping track of changes I make in a project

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


* open PowerShell_ then copy and paste the text below to install the `uv Python package manager`_

  .. code-block:: PowerShell
    :emphasize-lines: 1

    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

  uv_ is a program_ that is used to install `Python packages`_

----

*************************************************************************************
what is next?
*************************************************************************************

:ref:`Click Here to setup your Integrated Development Environment the same way I set mine up<how I set up my Integrated Development Environment (IDE)>`
