---
title: "gem2gv(1)"
name: "gem2gv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gem2gv/"
description: "gem2gv – create a dependency graph between gems"
---

<p><b>gem2gv</b> - create a dependency graph between gems</p> <h2>SYNOPSIS</h2>
<pre><code>gem2gv [-Tformat] [-ofile] [-h] [-V] gemname</code></pre><h2>DESCRIPTION</h2>
<p><b>gem2gv</b> is a tool that allows you to create a dependency graph between gems.</p>
<p>See &lt;/usr/share/doc/ruby-graphviz/&gt; for more details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-T</b>, <b>--output-format</b> [<i>format</i>]</dt> 
<dd>Output format (default: png)</dd> 
<dt><b>-o</b>, <b>--output-file</b> [<i>file</i>]</dt> 
<dd>Path to output image file (default: STDOUT)</dd> 
<dt><b>-p</b>, <b>--path</b></dt> 
<dd>Graphviz path</dd> 
<dt><b>-u</b>, <b>--use</b> [<i>PROGRAM</i>]</dt> 
<dd>Program to use (default: dot)</dd> 
<dt><b>-s</b>, <b>--stop</b> <i>LIB</i>[,<i>LIB</i>[, ...]]</dt> 
<dd>Stop on libs</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this usage message</dd>
</dl> <h2>EXAMPLE</h2>
<pre>gem2gv -Tpng -oruby-graphviz.png ruby-graphviz</pre> <h2>AUTHOR</h2>
<p>Copyright 2004-2013 Gregoire Lejeune</p>
<p>This manual page is written by Praveen Arimbrathodiyl <i>praveen@debian.org</i> for Debian GNU System (GNU/Linux, GNU/kFreeBSD, GNU/Hurd).</p>
