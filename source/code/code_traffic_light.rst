
#################################################################################
Traffic Light: tests and solutions
#################################################################################

----

*********************************************************************************
makePythonTdd TrafficLight
*********************************************************************************

.. tab-set::
  :sync-group: os

  .. tab-item:: WSL/Linux/Mac
    :sync: unix

    The code in ``makePythonTdd.sh`` from :ref:`Traffic Light<traffic_light>`

      .. literalinclude:: traffic_light/make_tdd/makePythonTddTrafficLight.sh
        :language: python
        :linenos:
        :emphasize-lines: 2-3, 10, 18

  .. tab-item:: no WSL
    :sync: no_wsl

    The code in ``makePythonTdd.ps1`` from :ref:`Traffic Light<traffic_light>`

      .. literalinclude:: traffic_light/make_tdd/makePythonTddTrafficLight.ps1
        :language: Powershell
        :linenos:
        :emphasize-lines: 1-2, 9, 17

----

*********************************************************************************
Traffic Light: tests
*********************************************************************************

The code in ``traffic_light/tests/test_traffic_light.py`` from :ref:`Traffic Light<traffic_light>`

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :linenos:
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 1-30

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 32
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 32-52

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 54
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 54-74

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 76
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 76-96

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 98
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 98-118

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 120
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 120-140

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 142
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 142-160

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 161
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 161-178

.. literalinclude:: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 179
  :caption: traffic_light/tests/test_traffic_light.py
  :lines: 179-

----

*********************************************************************************
Traffic Light: solution
*********************************************************************************

The code in ``traffic_light/src/traffic_light/__init__.py`` from :ref:`Traffic Light<traffic_light>`

.. literalinclude:: traffic_light/src/traffic_light.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :linenos:
  :lines: 1-9

.. literalinclude:: traffic_light/src/traffic_light.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 12
  :lines: 12-22

.. literalinclude:: traffic_light/src/traffic_light.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 25
  :lines: 25-36

.. literalinclude:: traffic_light/src/traffic_light.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 39
  :lines: 39-54

----

*********************************************************************************
test traffic_light with loops: tests and solutions
*********************************************************************************

=================================================================================
test traffic_light with loops: tests
=================================================================================

----

The code in ``traffic_light/tests/test_traffic_light.py`` from :ref:`test traffic_light with loops`

.. literalinclude:: traffic_light/tests/test_traffic_light_w_loops.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :linenos:
  :lines: 1-6

.. literalinclude:: traffic_light/tests/test_traffic_light_w_loops.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 9
  :lines: 9-90

.. literalinclude:: traffic_light/tests/test_traffic_light_w_loops.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 92
  :lines: 92-120

----

=================================================================================
test traffic_light with loops: solution
=================================================================================

----

The code in ``traffic_light/src/traffic_light/__init__.py`` from :ref:`test traffic_light with loops`

.. literalinclude:: traffic_light/src/traffic_light_w_loops.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :linenos:
  :lines: 1-11

.. literalinclude:: traffic_light/src/traffic_light_w_loops.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 14
  :lines: 14-24

.. literalinclude:: traffic_light/src/traffic_light_w_loops.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 27
  :lines: 27-38

.. literalinclude:: traffic_light/src/traffic_light_w_loops.py
  :caption: traffic_light/src/traffic_light/__init__.py
  :language: python
  :lineno-start: 41
  :lines: 41-58

----

*********************************************************************************
test traffic_light with generators: test
*********************************************************************************

The code in :ref:`test_traffic_light_failsafe` after :ref:`test traffic_light with generators`

.. literalinclude:: traffic_light/tests/test_traffic_light_w_generators.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :linenos:
  :lines: 1-7

.. literalinclude:: traffic_light/tests/test_traffic_light_w_generators.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 93
  :lines: 93-

----

*********************************************************************************
test traffic_light with dictionaries: test
*********************************************************************************

The code in :ref:`test_traffic_light_control` after :ref:`test traffic_light with dictionaries`

.. literalinclude:: traffic_light/tests/test_traffic_light_w_dictionaries.py
  :caption: traffic_light/tests/test_traffic_light.py
  :language: python
  :lineno-start: 12
  :lines: 12-85
  