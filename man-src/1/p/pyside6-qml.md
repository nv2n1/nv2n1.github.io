---
title: "pyside6-qml(1)"
name: "pyside6-qml"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qml/"
description: "pyside6-qml – qml"
---

<p>pyside6-qml – qml</p> <h2>DESCRIPTION</h2>
<p>usage: qml.py [-h] [--module-paths MODULE_PATHS [MODULE_PATHS ...]]</p>
<dl> 
 
<dd>[--list-conf] [--apptype {core,gui,widget}] [--config {default,resizeToItem}] [--rhi {vulkan,metal,d3dll,gl}] [--core-profile] [-v] [--gles | <b>--desktop</b> | <b>--software</b> | <b>--disable-context-sharing]</b> file</dd>
</dl>
<p>This tools mimics the capabilities of qml runtime utility by directly invoking QQmlEngine/QQuickView. It enables quick prototyping with qml files.</p> <h3>positional arguments:</h3>
<dl> 
<dt>file</dt> 
<dd>Path to qml file to display</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--module-paths</b>, <b>-I</b> MODULE_PATHS [MODULE_PATHS ...]</dt> 
<dd>Specify space separated folder/file paths where the Qml classes are defined. By default,the parent directory of the qml_path is searched recursively for all .py files and they are imported. Otherwise only the paths give in module paths are searched</dd> 
<dt><b>--list-conf</b></dt> 
<dd>List the built-in configurations.</dd> 
<dt><b>--apptype</b>, <b>-a</b> {core,gui,widget}</dt> 
<dd>Select which application class to use. Default is gui</dd> 
<dt><b>--config</b>, <b>-c</b> {default,resizeToItem}</dt> 
<dd>Select the built-in configurations.</dd> 
<dt><b>--rhi</b>, <b>-r</b> {vulkan,metal,d3dll,gl}</dt> 
<dd>Set the backend for the Qt graphics abstraction (RHI).</dd> 
<dt><b>--core-profile</b></dt> 
<dd>Force use of OpenGL Core Profile.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print information about what qml is doing, like specific file URLs being loaded.</dd> 
<dt><b>--gles</b></dt> 
<dd>Force use of GLES (AA_UseOpenGLES)</dd> 
<dt><b>--desktop</b></dt> 
<dd>Force use of desktop OpenGL (AA_UseDesktopOpenGL)</dd> 
<dt><b>--software</b></dt> 
<dd>Force use of software rendering(AA_UseSoftwareOpenGL)</dd> 
<dt><b>--disable-context-sharing</b></dt> 
<dd>Disable the use of a shared GL context for QtQuick Windows</dd>
</dl>
