.. meta::
  :description: Truth Table in Python for absolute beginners using Test Driven Development. Rename the makePythonTdd script from more_magic to truth_table and run it. uv init creates src/truth_table/__init__.py (def main, print Hello from truth-table!); the next chapter deletes that text. The script adds tests/test_truth_table.py and pytest-watcher. The first test fails with AssertionError True is not false from self.assertFalse(True); change True to False and the test passes. The hub links Nullary Operations (logical_true, logical_false — no inputs), Unary Operations (logical_identity returns the input, logical_negation/NOT returns the opposite with not), all 16 Binary Operations (contradiction, AND/logical_conjunction, OR/logical_disjunction, NAND, NOR, XOR/exclusive_disjunction, material implication, project_first/second, negate_first/second, tautology), the blank-file test truth table tests challenge, and projects. Reuses assertTrue and assertFalse; every truth-table operation in these chapters returns only True or False. Later chapters show AttributeError module has no attribute, TypeError takes N positional arguments, and AssertionError None is not true. Part of Jacob Itegboje Pumping Python TDD series.
  :keywords: Jacob Itegboje, Pumping Python, truth table python, python truth table tutorial, uv init truth_table, pytest-watcher, test_failure assertFalse, AssertionError True is not false, AssertionError None is not true, AttributeError module has no attribute logical_true, TypeError takes 0 positional arguments but 1 was given, assertTrue assertFalse booleans chapter, logical_true logical_false nullary operations, logical_identity logical_negation not keyword, logical_conjunction AND, logical_disjunction OR, logical_nand logical_nor XOR exclusive_disjunction, material implication python, 16 binary operations truth table, conditional expressions if statements python, TDD red green refactor truth table, python boolean logic beginners, truth table always returns True or False, test_nullary_unary.py test_binary.py, test truth table tests challenge, beginner programming logic gates

.. include:: ../links.rst

.. _truth_table:

#################################################################################
truth table
#################################################################################

Sometimes I want programs_ to choose what to do based on inputs or :ref:`conditions<if statements>`, and can make this happen with :ref:`if statements<if statements>`. For example

* If a person is younger than ``18``

  - the person cannot get a license.
  - the person cannot vote.

* If a person is ``18`` or older

  - and passes a test, the person can get a license.
  - and is a citizen, the person can vote.

These exercises cover writing :ref:`conditional expressions` in Python_ with the `Truth Table`_ from Mathematics_ and the :ref:`assertFalse<another way to test if something is grouped as False>` and :ref:`assertTrue methods<another way to test if something is grouped as True>`.

The operations in these chapters are fundamental to how the computer works. All operations from the `Truth Table`_ always return :ref:`False (which can be thought of as 0)<test_what_is_false>` or :ref:`True (which can be thought of as 1)<test_what_is_true>`.

----

*********************************************************************************
start the project
*********************************************************************************

* I open a terminal_

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      * I open ``makePythonTdd.sh``

    .. tab-item:: no WSL
      :sync: no_wsl

      * I open ``makePythonTdd.ps1``

* I name this project ``truth_table``

  .. tab-set::
    :sync-group: os

    .. tab-item:: WSL/Linux/Mac
      :sync: unix

      * I change ``more_magic`` to ``truth_table`` in ``makePythonTdd.sh``

        .. literalinclude:: ../code/truth_table/make_tdd/makePythonTddTruthTable.sh
          :caption: makePythonTdd.sh
          :language: python
          :linenos:
          :emphasize-lines: 2-3, 10, 18

      * I run ``makePythonTdd.sh`` in the terminal_ to make the ``truth_table`` project

        .. code-block:: python
          :caption: terminal
          :emphasize-lines: 1

          ./makePythonTdd.sh

    .. tab-item:: no WSL
      :sync: no_wsl

      * I change ``more_magic`` to ``truth_table`` in ``makePythonTdd.ps1``

        .. literalinclude:: ../code/truth_table/make_tdd/makePythonTddTruthTable.ps1
          :caption: makePythonTdd.ps1
          :language: Powershell
          :linenos:
          :emphasize-lines: 1-2, 9, 17

      * I run ``makePythonTdd.ps1`` in the terminal_ to make the ``truth_table`` project

        .. code-block:: python
          :caption: terminal
          :emphasize-lines: 1

          .\makePythonTdd.ps1

  the terminal_ is my friend, and shows :ref:`AssertionError<what causes AssertionError?>`

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 10

    ======================== FAILURES =========================
    ______________ TestTruthTable.test_failure ________________

    self = <tests.test_truth_table.TestTruthTable testMethod=test_failure>

        def test_failure(self):
    >       self.assertFalse(True)
    E       AssertionError: True is not false

    tests/test_truth_table.py:7: AssertionError
    ================ short test summary info ==================
    FAILED tests/test_truth_table.py::TestTruthTable::test_failure - AssertionError: True is not false
    ==================== 1 failed in X.YZs ====================

* I open ``tests/test_truth_table.py`` from the ``tests`` folder_
* I change :ref:`True<test_what_is_true>` to :ref:`False<test_what_is_false>` in ``test_truth_table.py``

  .. code-block:: python
    :caption: truth_table/tests/test_truth_table.py
    :lineno-start: 4
    :emphasize-lines: 4-5

    class TestTruthTable(unittest.TestCase):

        def test_failure(self):
            # self.assertFalse(True)
            self.assertFalse(False)


    # Exceptions seen

  the test passes.

* I close ``test_truth_table.py``

.. tab-set::
  :sync-group: os

  .. tab-item:: WSL/Linux/Mac
    :sync: unix

    * I close ``makePythonTdd.sh``

  .. tab-item:: no WSL
    :sync: no_wsl

    * I close ``makePythonTdd.ps1``

* I open a new terminal_ then `change directory`_ to ``truth_table``

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    cd truth_table

* I add the new files_ and folder_ to git_ for tracking

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git add .

* I add a git_ commit message

  .. code-block:: python
    :caption: terminal
    :emphasize-lines: 1

    git commit -am 'setup project'

* :ref:`Click Here to continue to Nullary and Unary Operations<truth table: Nullary and Unary Operations>`

----

*********************************************************************************
truth table operations
*********************************************************************************

.. toctree::
  :titlesonly:

  Nullary and Unary<nullary_unary_operations>
  Binary Operations<binary_operations/index>
  Test Truth Table Tests<test_truth_table_tests>
  Truth Table Projects<projects/index>

:ref:`Do you want to see all the CODE for the Truth Table?<truth table: tests and solutions>`

----

*************************************************************************************
what is next?
*************************************************************************************

:ref:`Nullary and Unary Operations<truth table: Nullary and Unary Operations>`