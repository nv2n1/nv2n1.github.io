---
title: "qtpy-get-dependencies(1)"
name: "qtpy-get-dependencies"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtpy-get-dependencies/"
description: "qtpy-get-dependencies – get Debian package dependencies for qtpy modules"
---

<p>qtpy-get-dependencies – get Debian package dependencies for qtpy modules</p> <h2>SYNOPSIS</h2>
<p>qtpy-get-dependencies [-h] [--pyqt5 | --pyqt6 | --pyside6] [--version] module [module ...]</p><p>List Debian package dependencies for a set of QtPy modules</p><h2>DESCRIPTION</h2>
<p>A qtpy-using package requires a Python Qt library behind it. This script takes a list of QtPy modules (obtained, for example, by searching a package's source files for the string &quot;from qtpy import&quot;), and returns a list of Debian packages required for this package, ready to be included in the binary Depends field of the package's debian/control file.</p>
<p>See the file /usr/share/doc/python3-qtpy/README.Debian for more information on the way that qtpy chooses which backend to use.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--pyqt5</b></dt> 
<dd>Give PyQt5 dependencies (default)</dd> 
<dt><b>--pyqt6</b></dt> 
<dd>Give PyQt6 dependencies</dd> 
<dt><b>--pyside6</b></dt> 
<dd>Give PySide 6 dependencies</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><i>module</i></dt> 
<dd>Name of qtpy module imported (with or without leading 'qtpy.')</dd>
</dl>
