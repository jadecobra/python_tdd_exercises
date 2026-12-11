.. meta::
  :description: Install Windows Subsystem for Linux (WSL) with Debian on Windows 11 for Jacob Itegboje's Pumping Python TDD workflow. Covers enabling Windows features (Hyper-V, Virtual Machine Platform, Windows Hypervisor Platform, Windows Subsystem for Linux), running wsl --update in PowerShell as Administrator, installing Debian from the Microsoft Store, connecting in Visual Studio Code with the WSL extension, updating packages with sudo apt update and sudo apt full-upgrade --yes, enabling BIOS virtualization if needed, and falling back to Windows without WSL requirements.
  :keywords: Jacob Itegboje, Pumping Python, install WSL Windows 11, Windows Subsystem for Linux Debian, Turn on or off Windows Features, Hyper-V, Virtual Machine Platform, Windows Hypervisor Platform, wsl --update, PowerShell Run as Administrator, Microsoft Store Debian, VS Code WSL extension, WSL Connect to WSL, sudo apt update, sudo apt full-upgrade --yes, enable virtualization BIOS, UEFI Firmware Settings, Windows without WSL requirements, Python Test Driven Development for beginners

.. include:: ../links.rst

#################################################################################
how to install Windows Subsystem for Linux on Windows
#################################################################################

This is one way to install `Windows Subsystem for Linux`_ on a Windows computer so you can use Linux_ on your Windows_ computer. It gives you more control, and your programming experience will be the same as mine in this book, plus you only have to do it once.

----

*********************************************************************************
install Windows Subsystem for Linux
*********************************************************************************

.. note::

  `Microsoft stopped supporting Windows 10, Windows 8.1 and Windows 7 <https://www.microsoft.com/en-us/Windows/end-of-support?r=1>`_ on October 14th, 2025.

Make sure your computer runs `Windows 11`_. If you cannot upgrade to `Windows 11`_ try the steps below. If they do not work, skip to :ref:`Windows without Windows Subsystem for Linux requirements`.

* click ``Search`` at the bottom of your screen
* search for ``Turn on Windows features``
* click ``Turn on or off Windows Features`` from the results
* Make sure there are check marks to the left of the features in the dialog box that opens up

  - ``Hyper-V`` (this might not be in the list, you can skip it if it is not)
  - ``Virtual Machine Platform``
  - ``Windows Hypervisor Platform``
  - ``Windows Subsystem for Linux``

  Click ``OK`` to apply the changes if any

* Restart the computer when the installation finishes.
* After the computer restarts, click ``Search`` at the bottom of your screen
* type ``PowerShell``
* select ``Run as Administrator`` and a PowerShell_ terminal_ will open up
* type ``wsl --update`` to make sure you have the latest version of `Windows Subsystem for Linux`_
* Open the `Microsoft Store`_
* Search for Debian_

  .. image:: /_static/microsoft_store_debian.png
    :width: 600
    :align: center
    :alt: Debian in Microsoft Store

  .. tip:: You can use any Linux Distribution you want, `Windows Subsystem for Linux`_ installs Ubuntu_ by default

* Click ``Get`` to install
* Open Debian_ after it installs
* If the installation is successful the computer asks you for a ``USERNAME``, use something that is easy for you to remember later

* Next it asks for a ``PASSWORD``, use something that is easy for you to remember later

  .. attention:: the terminal_ does not show any text while you type your password, use :kbd:`enter/return` on the keyboard when done and it asks you to type the password again to confirm it

* after you install `Windows Subsystem for Linux`_ open `Visual Studio Code`_ and install the `WSL extension <https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl>`_

* Press ``F1`` on the keyboard in `Visual Studio Code`_ and select ``WSL: Connect to WSL`` to open a terminal_ in `Windows Subsystem for Linux`_

* then type this in the terminal_ to update the `Linux package manager`_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt update

* type this to upgrade Linux_

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    sudo apt full-upgrade --yes

you can continue with :ref:`Linux/Windows Subsystem for Linux requirements`.

----

*********************************************************************************
how to enable virtualization from the BIOS
*********************************************************************************

In some cases your `Windows Subsystem for Linux`_ installation might succeed and you will have errors with Debian_, you might have to enable virtualization from your BIOS, here is how to do that

* restart your computer
* as soon as it restarts, press the key to enter setup mode, this changes based on the manufacturer, it will be one of these options

  - Esc
  - F2
  - F10
  - F12
  - Alternately you can hold ``shift`` when your computer is restarting to enter ``Windows Recovery Mode`` then select ``UEFI Firmware Settings``

* In BIOS mode select any variation of ``System Configuration`` and Enable ``Virtualization``

----

*********************************************************************************
what to do if you cannot install Windows Subsystem for Linux
*********************************************************************************

If you cannot install `Windows Subsystem for Linux`_, you can use :ref:`Windows without Windows Subsystem for Linux requirements`, and know that all the sections that say something like "how to do something on Windows without Windows Subsystem for Linux" are for you

----

*************************************************************************************
what is next?
*************************************************************************************

:ref:`Go to the Linux/Windows Subsystem for Linux Requirements <Linux/Windows Subsystem for Linux requirements>`
