---
title: "pyside6-rcc(1)"
name: "pyside6-rcc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-rcc/"
description: "pyside6-rcc – rcc"
---

<p>pyside6-rcc – rcc</p> <h2>SYNOPSIS</h2>
<pre><code>rcc [options] inputs</code></pre><h2>DESCRIPTION</h2>
<p>Qt Resource Compiler version 6.11.2</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;file&gt;</dt> 
<dd>Write output to &lt;file&gt; rather than stdout.</dd> 
<dt><b>-t</b>, <b>--temp</b> &lt;file&gt;</dt> 
<dd>Use temporary &lt;file&gt; for big resources.</dd> 
<dt><b>--name</b> &lt;name&gt;</dt> 
<dd>Create an external initialization function with &lt;name&gt;.</dd> 
<dt><b>--root</b> &lt;path&gt;</dt> 
<dd>Prefix resource access path with root path.</dd> 
<dt><b>--compress-algo</b> &lt;algo&gt;</dt> 
<dd>Compress input files using algorithm &lt;algo&gt; ([zstd], zlib, none).</dd> 
<dt><b>--compress</b> &lt;level&gt;</dt> 
<dd>Compress input files by &lt;level&gt;.</dd> 
<dt><b>--no-compress</b></dt> 
<dd>Disable all compression. Same as <b>--compress-algo</b>=<i>none</i>.</dd> 
<dt><b>--no-zstd</b></dt> 
<dd>Disable usage of zstd compression.</dd> 
<dt><b>--threshold</b> &lt;level&gt;</dt> 
<dd>Threshold to consider compressing files.</dd> 
<dt><b>--binary</b></dt> 
<dd>Output a binary file for use as a dynamic resource.</dd> 
<dt><b>-g</b>, <b>--generator</b> &lt;cpp|python|python2&gt;</dt> 
<dd>Select generator.</dd> 
<dt><b>--pass</b> &lt;number&gt;</dt> 
<dd>Pass number for big resources</dd> 
<dt><b>--namespace</b></dt> 
<dd>Turn off namespace macros.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose mode.</dd> 
<dt><b>--list</b></dt> 
<dd>Only list .qrc file entries, do not generate code.</dd> 
<dt><b>--list-mapping</b></dt> 
<dd>Only output a mapping of resource paths to file system paths defined in the .qrc file, do not generate code.</dd> 
<dt><b>-d</b>, <b>--depfile</b> &lt;file&gt;</dt> 
<dd>Write a depfile with the .qrc dependencies to &lt;file&gt;.</dd> 
<dt><b>--project</b></dt> 
<dd>Output a resource file containing all files from the current directory.</dd> 
<dt><b>--format-version</b> &lt;number&gt;</dt> 
<dd>The RCC format version to write</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>inputs</dt> 
<dd>Input files (*.qrc).</dd>
</dl>
