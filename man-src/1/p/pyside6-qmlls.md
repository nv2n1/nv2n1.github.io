---
title: "pyside6-qmlls(1)"
name: "pyside6-qmlls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qmlls/"
description: "pyside6-qmlls – qmlls"
---

<p>pyside6-qmlls – qmlls</p> <h2>SYNOPSIS</h2>
<pre><code>qmlls [options]</code></pre><h2>DESCRIPTION</h2>
<p>QML languageserver</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-w</b>, <b>--wait</b> &lt;waitSeconds&gt;</dt> 
<dd>Waits the given number of seconds before startup</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Outputs extra information on the operations being performed</dd> 
<dt><b>-l</b>, <b>--log-file</b> &lt;logFile&gt;</dt> 
<dd>Writes logging to the given file</dd> 
<dt><b>-b</b>, <b>--build-dir</b> &lt;buildDir&gt;</dt> 
<dd>Adds a build dir to look up for qml information</dd> 
<dt><b>-I</b> &lt;importPaths&gt;</dt> 
<dd>Look for QML modules in the specified directory</dd> 
<dt><b>-E</b></dt> 
<dd>Use the QML_IMPORT_PATH environment variable to look for QML Modules</dd> 
<dt><b>--write-defaults</b></dt> 
<dd>Writes defaults settings to .qmlls.ini and exits (Warning: This will overwrite any existing settings and comments!)</dd> 
<dt><b>--ignore-settings</b></dt> 
<dd>Ignores all settings files and only takes command line options into consideration</dd> 
<dt><b>--no-cmake-calls</b></dt> 
<dd>Disables automatic CMake rebuilds and C++ file watching.</dd> 
<dt><b>--cmake-jobs</b>, <b>-j</b> &lt;jobs&gt;</dt> 
<dd>Number of CMake jobs for automatic CMake rebuilds.</dd> 
<dt><b>-d</b>, <b>-p</b>, <b>--doc-dir</b> &lt;path&gt;</dt> 
<dd>Documentation path to use for the documentation hints feature</dd> 
<dt><b>--bare</b></dt> 
<dd>Do not include default import directories. This may be used to run qmlls on a Boot2Qt project.</dd> 
<dt><b>--version</b></dt> 
<dd>Displays version information.</dd>
</dl>
