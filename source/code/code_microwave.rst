
#################################################################################
Microwave: tests and solutions
#################################################################################

----

*********************************************************************************
makePythonTdd Microwave
*********************************************************************************

.. tab-set::
  :sync-group: os

  .. tab-item:: WSL/Linux/Mac
    :sync: unix

    The code in ``makePythonTdd.sh`` from :ref:`Microwave`

      .. literalinclude:: microwave/make_tdd/makePythonTddMicrowave.sh
        :language: python
        :linenos:
        :emphasize-lines: 2-3, 10, 18

  .. tab-item:: no WSL
    :sync: no_wsl

    The code in ``makePythonTdd.ps1`` from :ref:`Microwave`

      .. literalinclude:: microwave/make_tdd/makePythonTddMicrowave.ps1
        :language: Powershell
        :linenos:
        :emphasize-lines: 1-2, 9, 17

----

*********************************************************************************
Microwave: tests
*********************************************************************************

The code in ``microwave/tests/test_microwave.py`` from :ref:`Microwave`

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :linenos:
  :lines: 1-23

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 25
  :lines: 25-41

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 43
  :lines: 43-59

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 61
  :lines: 61-77

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 79
  :lines: 79-95

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 97
  :lines: 97-113

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 115
  :lines: 115-131

.. literalinclude:: microwave/tests/test_microwave.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :lineno-start: 133
  :lines: 133-

----

*********************************************************************************
Microwave: solution
*********************************************************************************

The code in ``microwave/src/microwave/__init__.py`` from :ref:`Microwave`

.. literalinclude:: microwave/src/microwave.py
  :caption: microwave/src/microwave/__init__.py
  :language: python
  :linenos:

----

*********************************************************************************
test microwave with loops: test
*********************************************************************************

The code in ``microwave/tests/test_microwave.py`` from :ref:`test microwave with loops`

.. literalinclude:: microwave/tests/test_microwave_w_loops.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :linenos:
  :lines: 1-36

----

*********************************************************************************
test microwave with generators: test
*********************************************************************************

The code in ``microwave/tests/test_microwave.py`` from :ref:`test microwave with generators`

.. literalinclude:: microwave/tests/test_microwave_w_generators.py
  :caption: microwave/tests/test_microwave.py
  :language: python
  :linenos:
  :lines: 1-36
