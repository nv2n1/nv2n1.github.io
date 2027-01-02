---
title: "qdarkstyle.utils(1)"
name: "qdarkstyle-utils"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qdarkstyle-utils/"
description: "qdarkstyle.utils – Script to process QRC files"
---

<p>qdarkstyle.utils – Script to process QRC files</p> <h2>DESCRIPTION</h2>
<p>usage: qdarkstyle.utils [-h] [--qrc_dir QRC_DIR]</p>
<dl> 
<dt>[--create {pyqt5,pyqt6,pyside2,pyside6,qtpy,pyqtgraph,qt,qt5,all}]</dt> 
<dd>[--watch]</dd>
</dl>
<p>Script to process QRC files (convert .qrc to _rc.py and .rcc).</p>
<p>The script will attempt to compile the qrc file using the following tools:</p>
<dl> 
 
<dd>- pyrcc4 for PyQt4 and PyQtGraph (Python) - pyrcc5 for PyQt5 and QtPy (Python) - pyside-rcc for PySide (Python) - pyside2-rcc for PySide2 (Python) - rcc for Qt4 and Qt5 (C++)</dd>
</dl>
<p>Delete the compiled files that you don't want to use manually after running this script.</p>
<p>Links to understand those tools:</p>
<dl> 
 
<dd>- pyrcc4: http://pyqt.sourceforge.net/Docs/PyQt4/resources.html#pyrcc4 - pyrcc5: http://pyqt.sourceforge.net/Docs/PyQt5/resources.html#pyrcc5 - pyside-rcc: https://www.mankier.com/1/pyside-rcc - pyside2-rcc: https://doc.qt.io/qtforpython/overviews/resources.html (Documentation Incomplete) - rcc on Qt4: http://doc.qt.io/archives/qt-4.8/rcc.html - rcc on Qt5: http://doc.qt.io/qt-5/rcc.html</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--qrc_dir</b> QRC_DIR</dt> 
<dd>QRC file directory, relative to current directory.</dd> 
<dt><b>--create</b> {pyqt,pyqt5,pyside,pyside2,qtpy,pyqtgraph,qt,qt5,all}</dt> 
<dd>Choose which one would be generated.</dd> 
<dt><b>--watch</b>, <b>-w</b></dt> 
<dd>Watch for file changes.</dd>
</dl>
