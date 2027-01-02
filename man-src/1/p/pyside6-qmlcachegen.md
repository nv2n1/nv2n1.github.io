---
title: "pyside6-qmlcachegen(1)"
name: "pyside6-qmlcachegen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qmlcachegen/"
description: "pyside6-qmlcachegen – qmlcachegen"
---

<p>pyside6-qmlcachegen – qmlcachegen</p> <h2>SYNOPSIS</h2>
<pre><code>qmlcachegen [options] [qml file]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>--bare</b></dt> 
<dd>Do not include default import directories. This may be used to run qmlcachegen on a project using a different Qt version.</dd> 
<dt><b>--filter-resource-file</b></dt> 
<dd>Filter out QML/JS files from a resource file that can be cached ahead of time instead</dd> 
<dt><b>--resource-file-mapping</b> &lt;old-name=new-name&gt;</dt> 
<dd>Path from original resource file to new one</dd> 
<dt><b>--resource</b> &lt;resource-file-name&gt;</dt> 
<dd>Qt resource file that might later contain one of the compiled files</dd> 
<dt><b>--resource-path</b> &lt;resource-path&gt;</dt> 
<dd>Qt resource file path corresponding to the file being compiled</dd> 
<dt><b>--resource-name</b> &lt;compiled-file-list&gt;</dt> 
<dd>Required to generate qmlcache_loader without qrc files. This is the name of the Qt resource the input files belong to.</dd> 
<dt><b>-i</b> &lt;qmldir file&gt;</dt> 
<dd>Import extra qmldir</dd> 
<dt><b>-I</b> &lt;import directory&gt;</dt> 
<dd>Look for QML modules in specified directory</dd> 
<dt><b>--only-bytecode</b></dt> 
<dd>Generate only byte code for bindings and functions, no C++ code</dd> 
<dt><b>--verbose</b></dt> 
<dd>Output compile warnings</dd> 
<dt><b>--warnings-are-errors</b></dt> 
<dd>Treat warnings as errors</dd> 
<dt><b>--validate-basic-blocks</b></dt> 
<dd>Performs checks on the basic blocks of a function compiled ahead of time to validate its structure and coherence</dd> 
<dt><b>--dump-aot-stats</b></dt> 
<dd>Dumps statistics about ahead-of-time compilation of bindings and functions</dd> 
<dt><b>--module-id</b> &lt;id&gt;</dt> 
<dd>Identifies the module of the qml file being compiled for aot stats</dd> 
<dt><b>-o</b> &lt;file name&gt;</dt> 
<dd>Output file name</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>[qml file]</dt> 
<dd>QML source file to generate cache for.</dd>
</dl>
