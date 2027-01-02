---
title: "qtsass(1)"
name: "qtsass"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qtsass/"
description: "qtsass – convert SASS to Qt-CSS"
---

<p>qtsass – convert SASS to Qt-CSS</p> <h2>SYNOPSIS</h2>
<pre><code>qtsass [options] input-file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>qtsass</b> command.</p>
<p><b>qtsass</b> is a program that converts a SASS document to a Qt-CSS file.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the README.md file in /usr/share/doc/python3-qtsass.</p>
<dl> 
<dt><b>-o, --outfile</b></dt> 
<dd>Output file. If omitted, output will be printed to stdout.</dd> 
<dt><b>-w, --watch</b></dt> 
<dd>Use watch mode: stylesheet will be recompiled on each file save.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Set the logging level to DEBUG.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl>
<p>It is also possible to replace both the input and output filenames by directory names, in which case the entire directory is converted.</p>
