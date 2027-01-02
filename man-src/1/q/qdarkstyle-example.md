---
title: "qdarkstyle.example(1)"
name: "qdarkstyle-example"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qdarkstyle-example/"
description: "qdarkstyle.example – qdarkstyle example gui program"
---

<p>qdarkstyle.example – qdarkstyle example gui program</p> <h2>DESCRIPTION</h2>
<p>usage: qdarkstyle.example [-h] [--palette {dark,light,none}]</p>
<dl> 
<dt>[--qt_from {pyqt5,pyqt6,pyside2,pyside6,qtpy,pyqtgraph}]</dt> 
<dd>[--test] [--screenshots] [--offscreen] [--reset]</dd>
</dl>
<p>Example of qdarkstyle use for Python and Qt applications.</p>
<p>This module a main window with every item that could be created with Qt Design (common ones) in the basic states (enabled/disabled), and (checked/unchecked) for those who has this attribute.</p>
<p>Requirements:</p>
<dl> 
 
<dd>- Python 3 - QtPy - PyQt5 or PyQt6 or PySide2 or PySide6 - PyQtGraph (if chosen)</dd>
</dl>
<p>To run this example using PyQt5, simple do</p>
<p>.. code-block:: python</p>
<dl> 
 
<dd>python example.py</dd>
</dl>
<p>or</p>
<p>.. code-block:: python</p>
<dl> 
<dt>python example.py</dt> 
<dd><b>--qt_from</b>=<i>pyqt5</i></dd>
</dl>
<p>Other options for qt_from are: pyqt5, pyqt6, pyside2, pyside6, qtpy, pyqtgraph. Also, you can run the example without any theme (none), to check for problems.</p>
<p>.. code-block:: python</p>
<dl> 
<dt>python example.py</dt> 
<dd><b>--qt_from</b>=<i>pyqt5</i> <b>--palette</b>=<i>none</i></dd>
</dl> <h3>Note:</h3>
<dl> 
 
<dd>qdarkstyle does not have to be installed to run the example.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--palette</b> {dark,light,none}</dt> 
<dd>Palette to display. Using 'none' there is no style sheet applied, OS like.</dd> 
<dt><b>--qt_from</b> {pyqt5,pyqt6,pyside2,pyside6,qtpy,pyqtgraph}</dt> 
<dd>Choose which binding and/or abstraction is to be used to run the example. Default is 'qtpy'</dd> 
<dt><b>--test</b></dt> 
<dd>Auto close window after 2s.</dd> 
<dt><b>--screenshots</b></dt> 
<dd>Generate screenshots on images folder.</dd> 
<dt><b>--offscreen</b></dt> 
<dd>Do not try to show the screen (running on server).</dd> 
<dt><b>--reset</b></dt> 
<dd>Reset GUI settings (position, size) then opens.</dd>
</dl>
